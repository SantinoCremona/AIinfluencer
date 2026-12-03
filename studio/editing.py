"""Editing Engine — montaje 100% reproducible con FFmpeg.

Por escena elige la mejor fuente disponible (en este orden):
  1. toma seleccionada en generated/selected.yaml
  2. último clip generado (generated/video/<S>_takeN.mp4)
  3. último keyframe generado (generated/images/<S>_takeN.png) → zoom sutil (Ken Burns)
  4. tarjeta de storyboard (animatic) — permite probar todo el pipeline sin gastar créditos

Luego: voz por escena con duración exacta → pista de voz → música opcional con ducking → loudnorm →
subtítulos ASS quemados → export 1080x1920 versionado (nunca se sobreescribe) + portada + EDL json.
"""
from __future__ import annotations

import json
import subprocess
import textwrap
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

from . import config, prompts, specs, subtitles, voice

LEAD_S = 0.20   # aire antes de que hable
TAIL_S = 0.35   # aire después de la última palabra
PILLAR_COLORS = {"lifestyle": (52, 64, 58), "humor": (70, 52, 40), "deportes": (34, 52, 74), "moda": (64, 48, 60),
                 "opiniones": (74, 58, 34), "experiencias": (40, 66, 66), "gastronomia": (80, 50, 36)}


def run(cmd: list[str]) -> None:
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"FFmpeg falló:\n{' '.join(cmd)}\n{r.stderr[-2500:]}")


def project_dir(spec: dict) -> Path:
    d = config.path("projects") / f"{spec['id']}_{spec['slug']}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _font(size: int, weight: str = "Bold") -> ImageFont.FreeTypeFont:
    base = Path(config.settings()["subtitles"]["fonts_dir"])
    for name in (f"Inter-{weight}.otf", "Inter-Bold.otf"):
        if (base / name).exists():
            return ImageFont.truetype(str(base / name), size)
    return ImageFont.load_default()


def storyboard_card(spec: dict, scene: dict, out: Path) -> Path:
    v = config.settings()["video"]
    W, H = v["width"], v["height"]
    img = Image.new("RGB", (W, H), PILLAR_COLORS.get(spec["pillar"], (50, 50, 50)))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 150], fill=(20, 20, 20))
    d.text((60, 45), "ANIMATIC · sin imagen generada", font=_font(44, "SemiBold"), fill=(242, 193, 78))
    d.text((60, 210), f"{spec['id']} · {scene['id']}", font=_font(120, "Black"), fill=(255, 255, 255))
    d.text((60, 360), f"{prompts.SHOT_LABEL_ES[scene['shot']]} · {scene['duration']}s", font=_font(52, "SemiBold"),
           fill=(230, 230, 230))
    y = 470
    blocks = [("ACCIÓN", scene["action"]), ("EXPRESIÓN", scene["expression"]),
              ("LOCACIÓN", config.locations()[scene["location"]]["name"]),
              ("OUTFIT", scene["outfit"] + (f" + {scene['outfit_extra']}" if scene.get("outfit_extra") else "")),
              ("CÁMARA", scene.get("camera_move", ""))]
    for label, text in blocks:
        d.text((60, y), label, font=_font(34, "SemiBold"), fill=(242, 193, 78))
        y += 48
        for line in textwrap.wrap(str(text), 38)[:5]:
            d.text((60, y), line, font=_font(46, "SemiBold"), fill=(255, 255, 255))
            y += 60
        y += 26
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=92)
    return out


def _latest(folder: Path, scene_id: str, exts: tuple[str, ...]) -> Path | None:
    cands = [p for p in folder.glob(f"{scene_id}_take*") if p.suffix.lower() in exts] if folder.exists() else []
    return max(cands, key=lambda p: p.stat().st_mtime) if cands else None


def pick_source(spec: dict, scene: dict, pdir: Path) -> tuple[str, Path]:
    sel_file = pdir / "generated" / "selected.yaml"
    if sel_file.exists():
        sel = yaml.safe_load(sel_file.read_text()) or {}
        if scene["id"] in sel and (pdir / sel[scene["id"]]).exists():
            p = pdir / sel[scene["id"]]
            return ("video" if p.suffix.lower() in (".mp4", ".mov", ".webm") else "image"), p
    vid = _latest(pdir / "generated" / "video", scene["id"], (".mp4", ".mov", ".webm"))
    if vid:
        return "video", vid
    img = _latest(pdir / "generated" / "images", scene["id"], (".png", ".jpg", ".jpeg", ".webp"))
    if img:
        return "image", img
    return "card", storyboard_card(spec, scene, pdir / "storyboard" / f"{scene['id']}.png")


def render_segment(kind: str, src: Path, dur: float, out: Path) -> None:
    v = config.settings()["video"]
    W, H, fps = v["width"], v["height"], v["fps"]
    common = ["-c:v", v["vcodec"], "-crf", str(v["crf"]), "-preset", v["preset"], "-pix_fmt", v["pixel_format"],
              "-r", str(fps), "-an", str(out)]
    if kind == "video":
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},setsar=1,"
              f"tpad=stop_mode=clone:stop_duration={dur + 1:.2f}")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-t", f"{dur:.3f}", "-vf", vf, *common])
    else:
        frames = max(1, round(dur * fps))
        zmax = v["ken_burns_zoom"] if kind == "image" else 1.0
        inc = (zmax - 1.0) / frames
        vf = (f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{H * 2},"
              f"zoompan=z='min(zoom+{inc:.6f},{zmax})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={fps},"
              "setsar=1")
        run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(fps), "-i", str(src),
             "-frames:v", str(frames), "-vf", vf, *common])


def _scene_audio(voice_item: dict, dur: float, out: Path) -> None:
    sr = config.settings()["audio"]["sample_rate"]
    if voice_item["path"]:
        af = f"aresample={sr},aformat=channel_layouts=mono,adelay={int(LEAD_S * 1000)},apad,atrim=0:{dur:.3f}"
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(voice_item["path"]), "-af", af, "-ar", str(sr), str(out)])
    else:
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={sr}:cl=mono",
             "-t", f"{dur:.3f}", str(out)])


def _concat(files: list[Path], out: Path, copy: bool = True) -> None:
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{f.resolve()}'\n" for f in files))
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
         *(["-c", "copy"] if copy else []), str(out)])


def next_version(exports: Path, vid: str) -> int:
    exports.mkdir(parents=True, exist_ok=True)
    vs = [int(p.stem.split("_v")[-1]) for p in exports.glob(f"{vid}_v*.mp4") if p.stem.split("_v")[-1].isdigit()]
    return max(vs, default=0) + 1


def make_cover(spec: dict, video: Path, start: float, dur: float, out: Path) -> Path:
    t = start + dur / 2
    frame = out.with_suffix(".frame.png")
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", str(frame)])
    img = Image.open(frame).convert("RGB")
    d = ImageDraw.Draw(img)
    text = spec["cover"]["text"]
    f = _font(96, "Black")
    lines = textwrap.wrap(text, 16)
    y = int(img.height * 0.36) - len(lines) * 60
    for line in lines:
        w = d.textlength(line, font=f)
        x = (img.width - w) / 2
        d.text((x, y), line, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
        y += 120
    img.save(out, quality=92)
    frame.unlink(missing_ok=True)
    return out


def assemble(spec: dict, voice_provider: str | None = None, music: Path | None = None) -> dict:
    pdir = project_dir(spec)
    edit = pdir / "edit"
    seg_dir = edit / "segments"
    seg_dir.mkdir(parents=True, exist_ok=True)

    voices = {v["scene_id"]: v for v in voice.generate(spec, pdir, voice_provider)}
    placeholder_audio = any(v["placeholder"] for v in voices.values())

    timeline, segs, auds, edl = [], [], [], []
    t = 0.0
    for s in spec["scenes"]:
        vi = voices[s["id"]]
        dur = max(float(s["duration"]), vi["duration"] + LEAD_S + TAIL_S if vi["path"] else 0.0)
        kind, src = pick_source(spec, s, pdir)
        seg = seg_dir / f"{s['id']}.mp4"
        render_segment(kind, src, dur, seg)
        aud = seg_dir / f"{s['id']}.wav"
        _scene_audio(vi, dur, aud)
        segs.append(seg)
        auds.append(aud)
        text = specs.clean_vo(s.get("vo"))
        timeline.append({"start": t + LEAD_S, "end": t + LEAD_S + vi["duration"], "text": text,
                         "emphasis": s.get("emphasis") or [], "on_screen_text": s.get("on_screen_text"),
                         "scene_start": t, "scene_end": t + dur})
        edl.append({"scene": s["id"], "start": round(t, 3), "duration": round(dur, 3), "source_kind": kind,
                    "source": str(src.relative_to(config.ROOT)), "voice": str(vi["path"].relative_to(config.ROOT))
                    if vi["path"] else None, "voice_placeholder": vi["placeholder"]})
        t += dur

    video_track = edit / "video_track.mp4"
    _concat(segs, video_track)
    voice_track = edit / "voice_track.wav"
    _concat(auds, voice_track)

    ass = subtitles.write_ass(timeline, pdir / "subtitles" / f"{spec['id']}.ass")
    subtitles.write_srt(timeline, pdir / "subtitles" / f"{spec['id']}.srt")

    a = config.settings()["audio"]
    v = config.settings()["video"]
    exports = pdir / "exports"
    n = next_version(exports, spec["id"])
    final = exports / f"{spec['id']}_v{n}.mp4"

    music = music or (config.ROOT / spec["music"]["file"] if spec.get("music", {}).get("file") else None)
    inputs = ["-i", str(video_track), "-i", str(voice_track)]
    if music and music.exists():
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        duck = (f"[2:a]volume={a['music_gain_db']}dB,atrim=0:{t:.3f}[m];"
                + ("[m][vs]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];" if a["ducking"]
                   else "[m]anull[md];"))
        af = f"[1:a]asplit=2[v1][vs];{duck}[v1][md]amix=inputs=2:normalize=0:duration=first[mix]"
    else:
        af = "[1:a]anull[mix]"
    if not placeholder_audio:
        af += f";[mix]loudnorm=I={a['target_lufs']}:TP={a['true_peak_db']}:LRA=11[aout]"
    else:
        af += ";[mix]anull[aout]"
    fonts = config.settings()["subtitles"]["fonts_dir"]
    vf = f"[0:v]subtitles=filename='{ass}':fontsdir='{fonts}'[vout]"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", f"{vf};{af}",
         "-map", "[vout]", "-map", "[aout]", "-c:v", v["vcodec"], "-crf", str(v["crf"]), "-preset", v["preset"],
         "-pix_fmt", v["pixel_format"], "-r", str(v["fps"]), "-c:a", "aac", "-b:a", "192k", "-ar", str(a["sample_rate"]),
         "-movflags", "+faststart", "-t", f"{t:.3f}", str(final)])

    cov = next(x for x in edl if x["scene"] == spec["cover"]["scene"])
    cover = make_cover(spec, video_track, cov["start"], cov["duration"], exports / f"{spec['id']}_v{n}_cover.jpg")
    edl_doc = {"video_id": spec["id"], "version": n, "duration": round(t, 3), "placeholder_audio": placeholder_audio,
               "music": str(music) if music and music.exists() else None, "scenes": edl,
               "animatic": all(x["source_kind"] == "card" for x in edl)}
    (edit / f"edl_v{n}.json").write_text(json.dumps(edl_doc, indent=2, ensure_ascii=False))
    return {"export": final, "cover": cover, "edl": edl_doc, "subtitles": ass}
