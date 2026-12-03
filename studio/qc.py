"""Quality Control: chequeos técnicos automáticos + checklist humana (identidad, video, audio, contenido, redes)."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from . import config, specs

HUMAN_CHECKLIST = {
    "Identidad": ["¿Es el mismo bulldog que la referencia maestra?", "¿Conserva los rulos (altura, densidad, color)?",
                  "¿Conserva las gafas (modelo y tamaño)?", "¿Patas de perro, cero manos/dedos humanos?",
                  "¿Se ve realista (no 3D/cartoon)?", "¿La ropa tiene sentido y es continua entre escenas?"],
    "Video": ["¿Sin artefactos ni morphing?", "¿Movimiento natural?", "¿Cámara coherente con el tipo de plano?",
              "¿Continuidad entre escenas (luz, objetos, ropa)?", "¿Sin objetos deformados ni texto ilegible en escena?"],
    "Audio": ["¿Voz consistente con la voz aprobada?", "¿Suena argentina y natural?", "¿Tono medio-grave, canchero?",
              "¿Pausas naturales?", "¿Se entiende todo?", "¿La música no tapa la voz?"],
    "Contenido": ["¿El hook funciona en 1–2 s?", "¿Es entretenido?", "¿Coherente con el personaje?",
                  "¿Suena a persona real (no a IA/copy)?", "¿Sin relleno? ¿Duración justa?"],
    "Redes": ["¿Caption y hashtags revisados?", "¿Portada legible?", "¿Derechos de música/assets en regla?",
              "¿Etiqueta de contenido IA prevista en cada plataforma?"],
}


def probe(p: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def loudness(p: Path) -> float | None:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", r.stderr)
    if not m or m[-1] == "-inf":
        return None
    return float(m[-1])


def technical(spec: dict, video: Path, edl: dict | None = None) -> list[dict]:
    v = config.settings()["video"]
    a = config.settings()["audio"]
    info = probe(video)
    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    num, den = (vs or {}).get("r_frame_rate", "0/1").split("/")
    fps = float(num) / float(den or 1)
    lufs = loudness(video) if au else None
    res = []

    def chk(name, ok, detail, level="error"):
        res.append({"check": name, "ok": bool(ok), "detail": detail, "level": level})

    chk("Resolución 1080x1920 (9:16)", vs and vs["width"] == v["width"] and vs["height"] == v["height"],
        f"{vs and vs['width']}x{vs and vs['height']}")
    chk("Códec H.264 / yuv420p", vs and vs["codec_name"] == "h264" and vs.get("pix_fmt") == "yuv420p",
        f"{vs and vs['codec_name']} {vs and vs.get('pix_fmt')}")
    chk(f"FPS {v['fps']}", abs(fps - v["fps"]) < 0.1, f"{fps:.2f}")
    chk("Duración 10–60 s", 10 <= dur <= v["max_duration_s"], f"{dur:.1f}s", "warning")
    chk("Pista de audio AAC", au and au["codec_name"] == "aac", f"{au and au['codec_name']}")
    if edl and edl.get("placeholder_audio"):
        chk("Voz real", False, "voz PLACEHOLDER (silencio) — falta generar la voz aprobada", "warning")
    else:
        chk(f"Loudness ≈ {a['target_lufs']} LUFS", lufs is not None and abs(lufs - a["target_lufs"]) <= 2,
            f"{lufs} LUFS")
    if edl:
        kinds = [s["source_kind"] for s in edl["scenes"]]
        chk("Escenas con material generado", all(k in ("video", "image") for k in kinds),
            f"{kinds.count('video')} video · {kinds.count('image')} imagen · {kinds.count('card')} animatic", "warning")
    chk("Hook en el primer segmento", bool(spec["scenes"][0].get("vo")) or bool(spec["scenes"][0].get("on_screen_text")),
        spec["hook"], "warning")
    errs = specs.validate(spec)
    chk("Spec válido (reglas de personaje/continuidad)", not errs, "; ".join(errs) or "ok")
    return res


def report_md(spec: dict, video: Path, results: list[dict]) -> str:
    lines = [f"# QC — {spec['id']} {spec['title']}", "", f"Archivo: `{video.relative_to(config.ROOT)}`", "",
             "## Automático", "", "| Chequeo | Resultado | Detalle |", "|---|---|---|"]
    for r in results:
        icon = "✅" if r["ok"] else ("❌" if r["level"] == "error" else "⚠️")
        lines.append(f"| {r['check']} | {icon} | {r['detail']} |")
    lines += ["", "## Humano (marcar antes de pedir aprobación)", ""]
    for section, items in HUMAN_CHECKLIST.items():
        lines.append(f"**{section}**")
        lines += [f"- [ ] {i}" for i in items]
        lines.append("")
    blocking = [r for r in results if not r["ok"] and r["level"] == "error"]
    lines.append(f"**Resultado automático:** {'BLOQUEANTE — corregir antes de revisión' if blocking else 'OK técnico'}")
    return "\n".join(lines) + "\n"


def passed(results: list[dict]) -> bool:
    return all(r["ok"] or r["level"] != "error" for r in results)
