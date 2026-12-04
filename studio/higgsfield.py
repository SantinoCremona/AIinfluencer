"""Higgsfield Integration — sobre el SDK oficial `higgsfield-client` (v0.2.0, Apache-2.0).

API del SDK verificada leyendo el paquete oficial:
  higgsfield_client.subscribe(model_id, arguments={...}) -> dict   (envía y espera)
  higgsfield_client.upload_file(path) -> url                       (sube referencias)
  Auth: env HF_KEY="key:secret"  ó  HF_API_KEY + HF_API_SECRET.   Base: https://api.higgsfield.ai
  Resultado de imagen documentado: result['images'][0]['url']

NO verificado (docs bloqueadas por red en el entorno donde se escribió esto):
  - IDs de modelo de video / lip-sync y nombres de argumentos de cada modelo → config/settings.yaml
  - Estructura exacta del resultado de video → se busca la primera URL de video en la respuesta.

Seguridad de gasto: por defecto TODO es dry-run. Sólo con approve=True se envía, y aun así se bloquea si
supera los topes de config/budget.yaml.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import budget, config, db, prompts, specs

VIDEO_EXT = (".mp4", ".mov", ".webm")
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp")


class GenerationBlocked(Exception):
    pass


def credentials_present() -> bool:
    config.load_dotenv()
    return bool(os.environ.get("HF_KEY") or (os.environ.get("HF_API_KEY") and os.environ.get("HF_API_SECRET")))


def _client():
    try:
        import higgsfield_client  # noqa: PLC0415
    except ImportError as e:
        raise GenerationBlocked("Falta el SDK: pip install higgsfield-client") from e
    if not credentials_present():
        raise GenerationBlocked("Faltan credenciales HF_KEY o HF_API_KEY/HF_API_SECRET en .env")
    return higgsfield_client


def find_urls(obj, exts) -> list[str]:
    found = []
    if isinstance(obj, dict):
        for v in obj.values():
            found += find_urls(v, exts)
    elif isinstance(obj, list):
        for v in obj:
            found += find_urls(v, exts)
    elif isinstance(obj, str) and obj.startswith("http") and obj.split("?")[0].lower().endswith(exts):
        found.append(obj)
    return found


def _download(url: str, out: Path) -> Path:
    import requests  # noqa: PLC0415

    out.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=300) as r:
        r.raise_for_status()
        with open(out, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
    return out


def _next_take(folder: Path, scene_id: str) -> int:
    folder.mkdir(parents=True, exist_ok=True)
    n = [int(p.stem.split("_take")[1]) for p in folder.glob(f"{scene_id}_take*") if "_take" in p.stem
         and p.stem.split("_take")[1].isdigit()]
    return max(n, default=0) + 1


def reference_images() -> list[Path]:
    return [config.ROOT / p for p in config.identity().get("reference_images", [])]


def plan(spec: dict, scene_ids: list[str] | None = None, kinds: tuple[str, ...] = ("image", "video")) -> dict:
    gen = config.settings()["generation"]
    scenes = [s for s in spec["scenes"] if not scene_ids or s["id"] in scene_ids]
    est = budget.estimate_scene_plan(spec, scenes, list(kinds))
    return {
        "video_id": spec["id"], "scenes": [s["id"] for s in scenes], "kinds": list(kinds),
        "tool": "Higgsfield (API oficial, SDK higgsfield-client)",
        "models": {"image": gen["image_model"], "video": gen["video_model"], "lipsync": gen["lipsync_model"]},
        "generations": est["count"], "estimate_usd": est["total_usd"], "known_partial_usd": est["known_partial_usd"],
        "references": [str(p) for p in reference_images()] or "NINGUNA APROBADA (consistencia no garantizada)",
        "expected": f"{len(scenes)} keyframes 9:16 + {len(scenes)} clips de ~5 s, 1 toma por escena",
        "budget_issues": budget.check_limits(spec["id"], est["total_usd"]),
    }


def format_plan(p: dict) -> str:
    est = "desconocido" if p["estimate_usd"] is None else f"{p['estimate_usd']:.2f} USD"
    lines = [
        f"PLAN DE GENERACIÓN — {p['video_id']}",
        f"  Herramienta : {p['tool']}",
        f"  Modelos     : imagen={p['models']['image']} · video={p['models']['video'] or 'SIN DEFINIR'}",
        f"  Escenas     : {', '.join(p['scenes'])}",
        f"  Generaciones: {p['generations']} ({', '.join(p['kinds'])})",
        f"  Costo est.  : {est}",
        f"  Referencias : {p['references']}",
        f"  Se espera   : {p['expected']}",
    ]
    if p["budget_issues"]:
        lines.append("  ⚠ Presupuesto: " + " | ".join(p["budget_issues"]))
    return "\n".join(lines)


def generate(spec: dict, project_dir: Path, scene_ids: list[str] | None = None, approve: bool = False,
             kinds: tuple[str, ...] = ("image", "video")) -> dict:
    p = plan(spec, scene_ids, kinds)
    gen_cfg = config.settings()["generation"]
    if not approve:
        for i, s in enumerate(spec["scenes"]):
            if s["id"] in p["scenes"]:
                pr = prompts.scene_prompts(spec, i)
                db.log_generation(video_id=spec["id"], scene_id=s["id"], kind="image", provider="higgsfield",
                                  model=gen_cfg["image_model"], prompt=pr["image"], status="dry_run")
        return {"plan": p, "executed": False}

    hard = [x for x in p["budget_issues"] if not x.startswith("costo unitario desconocido")]
    if hard:
        raise GenerationBlocked("Bloqueado por presupuesto: " + " | ".join(hard))
    if "video" in kinds and not gen_cfg.get("video_model"):
        raise GenerationBlocked("generation.video_model sin definir en config/settings.yaml (verificar ID en la consola)")
    hf = _client()
    max_tries = config.budget()["limits"]["max_generations_per_scene"]

    ref_urls = [hf.upload_file(str(r)) for r in reference_images() if r.exists()]
    outputs = {}
    for i, s in enumerate(spec["scenes"]):
        if s["id"] not in p["scenes"]:
            continue
        with db.connect() as c:
            tries = c.execute("SELECT COUNT(*) FROM generations WHERE video_id=? AND scene_id=? AND kind='video' "
                              "AND status IN ('submitted','completed')", (spec["id"], s["id"])).fetchone()[0]
        if tries >= max_tries:
            raise GenerationBlocked(f"{s['id']}: {tries} intentos ya hechos (máx {max_tries}). Revisar el prompt antes de seguir.")
        pr = prompts.scene_prompts(spec, i)
        take = _next_take(project_dir / "generated" / "images", s["id"])

        img_args = {"prompt": pr["image"], **gen_cfg.get("image_args", {})}
        if ref_urls and gen_cfg.get("reference_image_arg"):
            img_args[gen_cfg["reference_image_arg"]] = ref_urls if gen_cfg.get("reference_is_list") else ref_urls[0]
        gid = db.log_generation(video_id=spec["id"], scene_id=s["id"], kind="image", provider="higgsfield",
                                model=gen_cfg["image_model"], prompt=pr["image"], arguments_json=img_args,
                                status="submitted", est_cost_usd=budget.unit_cost_usd("image"))
        try:
            res = hf.subscribe(gen_cfg["image_model"], arguments=img_args)
            urls = find_urls(res, IMAGE_EXT) or [res["images"][0]["url"]]
            img_path = _download(urls[0], project_dir / "generated" / "images" / f"{s['id']}_take{take}.png")
            db.update_generation(gid, status="completed", output_url=urls[0], output_path=str(img_path))
        except Exception as e:  # noqa: BLE001
            db.update_generation(gid, status="failed", error=str(e)[:500])
            raise

        if "video" in kinds:
            vid_args = {"prompt": pr["motion"], gen_cfg.get("video_image_arg", "image_url"): urls[0],
                        **gen_cfg.get("video_args", {})}
            gid = db.log_generation(video_id=spec["id"], scene_id=s["id"], kind="video", provider="higgsfield",
                                    model=gen_cfg["video_model"], prompt=pr["motion"], arguments_json=vid_args,
                                    status="submitted", est_cost_usd=budget.unit_cost_usd("video"))
            try:
                res = hf.subscribe(gen_cfg["video_model"], arguments=vid_args)
                vurls = find_urls(res, VIDEO_EXT)
                if not vurls:
                    raise RuntimeError("Respuesta sin URL de video: " + json.dumps(res)[:300])
                vpath = _download(vurls[0], project_dir / "generated" / "video" / f"{s['id']}_take{take}.mp4")
                db.update_generation(gid, status="completed", output_url=vurls[0], output_path=str(vpath))
                outputs[s["id"]] = str(vpath)
            except Exception as e:  # noqa: BLE001
                db.update_generation(gid, status="failed", error=str(e)[:500])
                raise
        else:
            outputs[s["id"]] = str(img_path)
    return {"plan": p, "executed": True, "outputs": outputs}


# ───────────────────────── Backend CLI oficial (2026-12-04) ─────────────────────────
# Flujo por escena: keyframe (imagen con referencias aprobadas de Rulo) → video.
#   - escena con lipsync y voz en audio/voice/<Sx>.wav → modelo "talking" (audio_references = la voz).
#   - escena sin lipsync → modelo "video" (start_image = keyframe).
# Plan = cotizaciones reales con `higgsfield generate cost` (gratis). Ejecutar = approve=True (gasta créditos).

def reference_job_ids() -> list[str]:
    """Job IDs de las referencias APROBADAS (identity.yaml, sólo lectura): frontal + turnaround."""
    hf = config.identity().get("higgsfield", {}) or {}
    ids = [hf.get("master_job_id")] + list((hf.get("turnaround_jobs") or {}).values())
    return [i for i in ids if i]


def element_token() -> str:
    hf = config.identity().get("higgsfield", {}) or {}
    use = config.settings()["generation"].get("cli", {}).get("use_element_token", True)
    return f"<<<{hf['element_id']}>>> " if use and hf.get("element_id") else ""


def voice_file(project_dir: Path, scene_id: str) -> Path | None:
    for ext in (".wav", ".mp3", ".m4a"):
        p = project_dir / "audio" / "voice" / f"{scene_id}{ext}"
        if p.exists():
            return p
    return None


def _audio_seconds(p: Path) -> float:
    import subprocess  # noqa: PLC0415
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def _cfg(kind: str) -> dict:
    return dict(config.settings()["generation"]["cli"][kind])


def voice_line() -> dict:
    """Línea aprobada de voz + lip-sync (character/data/voice_line.yaml)."""
    import yaml  # noqa: PLC0415
    return yaml.safe_load((config.ROOT / "character/data/voice_line.yaml").read_text(encoding="utf-8"))


def lipsync_prompt(spec: dict, s: dict) -> str:
    """Prompt de lip-sync con la plantilla que usó el usuario en V00."""
    ln = voice_line()["lipsync"]
    text = specs.clean_vo(s.get("vo") or "")
    first = (text.split() or [""])[0].strip(",.¡¿").lower()
    hint = f", starting immediately with the word '{text.split()[0].strip(',.')}'" if first in ln["start_hint_words"] else ""
    props = spec.get("props") or {}
    keep_extra = "microphone, " if "lav_mic" in props else ""
    props_sentence = ("The small black lavalier microphone clipped to his t-shirt collar stays visible the whole time. "
                      if "lav_mic" in props else "")
    return " ".join(ln["prompt_template"].format(
        action_sentence=f"The bulldog {s['action'].rstrip('.')}." if s.get("action") else "",
        gestures=s.get("expression") or "small natural head nods",
        start_hint=hint, text=text, props_sentence=props_sentence, keep_extra=keep_extra).split())


def voice_prompt(text: str, goodbye: bool | None = None) -> str:
    v = voice_line()["voice"]
    goodbye = text.rstrip(". ").lower().endswith("chau") if goodbye is None else goodbye
    return " ".join(v["prompt_template"].format(text=text, closing=v["closing_with_goodbye"] if goodbye else "").split())


def voice_step(spec: dict) -> dict:
    """UN paso de voz para el guion completo (como V00): continuidad de tono; después se corta por escena."""
    v = voice_line()["voice"]
    text = ""
    for s in spec["scenes"]:
        t = specs.clean_vo(s.get("vo") or "").strip()
        if t:
            text = f"{text} {t[0].lower() + t[1:] if text.endswith(',') else t}".strip()
    return {"scene": "ALL", "kind": "voice", "model": v["model"],
            "params": {**v["params"], "prompt": voice_prompt(text), "audio_references": [v["timbre_reference"]]}}


def split_voice(master: Path, spec: dict, out_dir: Path, take: int) -> list[Path]:
    """Corta la toma completa por escena: frontera = silencio más cercano a la proporción de palabras."""
    import re as _re  # noqa: PLC0415
    import subprocess  # noqa: PLC0415
    scenes = [s for s in spec["scenes"] if s.get("vo")]
    total = _audio_seconds(master)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(master), "-af", "silencedetect=n=-35dB:d=0.15",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    starts = [float(x) for x in _re.findall(r"silence_start: ([\d.]+)", log)]
    ends = [float(x) for x in _re.findall(r"silence_end: ([\d.]+)", log)]
    mids = [(a + b) / 2 for a, b in zip(starts, ends)]
    words = [len(specs.clean_vo(s["vo"]).split()) for s in scenes]
    cuts, acc = [0.0], 0
    for w in words[:-1]:
        acc += w
        target = total * acc / sum(words)
        cuts.append(min(mids, key=lambda m: abs(m - target)) if mids else target)
    cuts.append(total)
    out_dir.mkdir(parents=True, exist_ok=True)
    outs = []
    for s, a, b in zip(scenes, cuts, cuts[1:]):
        o = out_dir / f"{s['id']}_take{take}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(master), "-ss", f"{a:.3f}", "-to", f"{b:.3f}",
                        str(o)], check=True)
        outs.append(o)
    return outs


def scene_steps(spec: dict, idx: int, project_dir: Path, kinds=("image", "video")) -> list[dict]:
    """Pasos de generación de una escena, con params listos para el CLI (keyframe se resuelve en ejecución)."""
    import math  # noqa: PLC0415
    s = spec["scenes"][idx]
    pr = prompts.scene_prompts(spec, idx)
    refs = reference_job_ids()
    char = "not visible" not in str(s.get("expression", "")).lower()
    steps = []
    reuse = s.get("keyframe") or spec.get("keyframe")     # job id de un keyframe ya aprobado: no se regenera
    if "image" in kinds and not reuse:
        c = _cfg("image")
        steps.append({"scene": s["id"], "kind": "image", "model": c.pop("model"),
                      "params": {**c, "prompt": (element_token() if char else "") + pr["image"],
                                 "image_references": refs[:2] if char else refs[:1]}})
    if "video" in kinds:
        audio = voice_file(project_dir, s["id"]) if s.get("lipsync") else None
        if s.get("lipsync") and "line" in _cfg("talking"):
            ln = voice_line()["lipsync"]
            secs = _audio_seconds(audio) if audio else float(s["duration"])
            dur = max(4, min(15, math.ceil(secs + ln.get("duration_padding_s", 1))))
            steps.append({"scene": s["id"], "kind": "talking", "model": ln["model"], "audio": audio,
                          "params": {**ln["params"], "prompt": lipsync_prompt(spec, s), "duration": dur,
                                     "start_image": reuse or "@keyframe", "image_references": list(ln["image_references"]),
                                     "audio_references": str(audio) if audio else None}})
        elif s.get("lipsync"):
            c = _cfg("talking_budget") if "line" in _cfg("talking") else _cfg("talking")
            dur = math.ceil(_audio_seconds(audio) + 0.3) if audio else int(s["duration"])
            steps.append({"scene": s["id"], "kind": "talking", "model": c.pop("model"), "audio": audio,
                          "params": {**c, "prompt": pr["motion"], "duration": max(2, min(15, dur)),
                                     "start_image": reuse or "@keyframe", "audio_references": str(audio) if audio else None}})
        else:
            c = _cfg("video")
            steps.append({"scene": s["id"], "kind": "video", "model": c.pop("model"),
                          "params": {**c, "prompt": (element_token() if char else "") + pr["motion"],
                                     "duration": max(4, int(s["duration"])), "start_image": reuse or "@keyframe"}})
    return steps


def plan_cli(spec: dict, project_dir: Path, scene_ids=None, kinds=("image", "video")) -> dict:
    from . import hfcli  # noqa: PLC0415
    rate = config.budget()["unit_costs"]["higgsfield_credit_usd"]
    stand_in = (reference_job_ids() or [None])[0]   # para cotizar antes de tener el keyframe real
    rows, missing_voice, total = [], [], 0.0
    if "voice" in kinds:
        st = voice_step(spec)
        try:
            credits = hfcli.cost(st["model"], st["params"])
        except hfcli.CLIError as e:
            credits, st["error"] = None, str(e).splitlines()[0]
        rows.append({**st, "credits": credits})
        total += credits or 0
    for i, s in enumerate(spec["scenes"]):
        if kinds == ("voice",):
            break
        if scene_ids and s["id"] not in scene_ids:
            continue
        for st in scene_steps(spec, i, project_dir, kinds):
            q = {k: (stand_in if v == "@keyframe" else v) for k, v in st["params"].items()}
            if st["kind"] == "talking" and not st.get("audio"):
                missing_voice.append(s["id"])
                q["audio_references"] = None
            try:
                credits = hfcli.cost(st["model"], q)   # wan2_7: mismo precio con o sin audio (verificado)
            except hfcli.CLIError as e:
                credits, st["error"] = None, str(e).splitlines()[0]
            rows.append({**st, "credits": credits})
            total += credits or 0
    usd = round(total * rate, 2)
    st = hfcli.status()
    return {"video_id": spec["id"], "steps": rows, "credits": round(total, 2), "usd": usd,
            "balance": st.get("credits"), "missing_voice": missing_voice,
            "budget_issues": budget.check_limits(spec["id"], usd)}


def format_plan_cli(p: dict) -> str:
    lines = [f"PLAN DE GENERACIÓN (CLI Higgsfield) — {p['video_id']}",
             f"  Referencias : {', '.join(reference_job_ids())} {'+ Element char_rulo' if element_token() else ''}"]
    for r in p["steps"]:
        c = "sin cotizar" if r["credits"] is None else f"{r['credits']:g} cr"
        extra = f" · {r['params'].get('duration')} s" if r["params"].get("duration") else ""
        if r.get("reuse"):
            extra = " · reusa keyframe"
        lines.append(f"  {r['scene']:3} {r['kind']:8} {r['model']:16}{extra:8} {c}" + (f"  ⚠ {r['error']}" if r.get("error") else ""))
    lines.append(f"  TOTAL       : {p['credits']:g} créditos ≈ {p['usd']:.2f} USD · saldo actual: {p['balance']}")
    if p["missing_voice"]:
        lines.append(f"  ⚠ Falta la voz aprobada de {', '.join(p['missing_voice'])} (audio/voice/Sx.wav): sin voz no hay lip-sync")
    if p["balance"] is not None and p["credits"] > float(p["balance"]):
        lines.append("  ⚠ Saldo insuficiente para ejecutar este plan")
    if p["budget_issues"]:
        lines.append("  ⚠ Presupuesto: " + " | ".join(p["budget_issues"]))
    return "\n".join(lines)


def generate_cli(spec: dict, project_dir: Path, scene_ids=None, kinds=("image", "video")) -> dict:
    """GASTA CRÉDITOS. Llamar sólo con OK explícito del usuario (cmd_generate --approve)."""
    from . import hfcli  # noqa: PLC0415
    if "voice" in kinds and len(kinds) > 1:
        raise GenerationBlocked("La voz va sola (--voice-only): primero se escucha y se aprueba, después el video")
    p = plan_cli(spec, project_dir, scene_ids, kinds)
    hard = [x for x in p["budget_issues"] if not x.startswith("costo unitario desconocido")]
    if hard:
        raise GenerationBlocked("Bloqueado por presupuesto: " + " | ".join(hard))
    if p["missing_voice"] and "video" in kinds and "voice" not in kinds:
        raise GenerationBlocked(f"Falta la voz de {', '.join(p['missing_voice'])}: generar/aprobar la voz antes del lip-sync")
    if p["balance"] is not None and p["credits"] > float(p["balance"]):
        raise GenerationBlocked(f"Saldo insuficiente: el plan cuesta {p['credits']:g} créditos y hay {p['balance']}")
    rate = config.budget()["unit_costs"]["higgsfield_credit_usd"]
    max_tries = config.budget()["limits"]["max_generations_per_scene"]
    outputs, keyframes = {}, {}
    for r in p["steps"]:
        sid = r["scene"]
        with db.connect() as c:
            tries = c.execute("SELECT COUNT(*) FROM generations WHERE video_id=? AND scene_id=? AND kind=? "
                              "AND status IN ('submitted','completed')", (spec["id"], sid, r["kind"])).fetchone()[0]
        if tries >= max_tries:
            raise GenerationBlocked(f"{sid}/{r['kind']}: {tries} intentos (máx {max_tries}). Revisar el prompt.")
        params = dict(r["params"])
        if r["kind"] == "voice":
            gid = db.log_generation(video_id=spec["id"], scene_id="ALL", kind="voice", provider="higgsfield-cli",
                                    model=r["model"], prompt=params.get("prompt"), arguments_json=params,
                                    status="submitted", est_cost_usd=round((r["credits"] or 0) * rate, 4))
            try:
                res = hfcli.create(r["model"], params)
                cand = project_dir / "audio" / "voice" / "candidates"
                take = len(list(cand.glob("master_take*.wav"))) + 1 if cand.exists() else 1
                master = hfcli.download(res["result_url"], cand / f"master_take{take}.wav")
                parts = split_voice(master, spec, cand, take)
                db.update_generation(gid, status="completed", output_url=res["result_url"], output_path=str(master),
                                     actual_cost_usd=round((r["credits"] or 0) * rate, 4))
            except Exception as e:  # noqa: BLE001
                db.update_generation(gid, status="failed", error=str(e)[:500])
                raise
            outputs["voice"] = {"job_id": res["id"], "master": str(master), "take": take,
                                "scenes": [str(x) for x in parts],
                                "next": f"escuchar y aprobar: python -m studio approve-voice {spec['id']} --take {take}"}
            continue
        if params.get("start_image") == "@keyframe":
            if sid not in keyframes:
                raise GenerationBlocked(f"{sid}: falta keyframe (generar con kinds image+video)")
            params["start_image"] = keyframes[sid]
        gid = db.log_generation(video_id=spec["id"], scene_id=sid, kind=r["kind"], provider="higgsfield-cli",
                                model=r["model"], prompt=params.get("prompt"), arguments_json=params, status="submitted",
                                est_cost_usd=round((r["credits"] or 0) * rate, 4))
        try:
            res = hfcli.create(r["model"], params)
            if not res["result_url"]:
                raise RuntimeError(f"Job sin resultado: {str(res['raw'])[:300]}")
            folder, ext = ("images", ".png") if r["kind"] == "image" else ("video", ".mp4")
            out = hfcli.download(res["result_url"], project_dir / "generated" / folder /
                                 f"{sid}_take{_next_take(project_dir / 'generated' / folder, sid)}{ext}")
            db.update_generation(gid, status="completed", output_url=res["result_url"], output_path=str(out),
                                 actual_cost_usd=round((r["credits"] or 0) * rate, 4))
        except Exception as e:  # noqa: BLE001
            db.update_generation(gid, status="failed", error=str(e)[:500])
            raise
        if r["kind"] == "image":
            keyframes[sid] = res["id"]
        outputs.setdefault(sid, {})[r["kind"]] = {"job_id": res["id"], "path": str(out)}
    return {"plan": p, "executed": True, "outputs": outputs}
