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

from . import budget, config, db, prompts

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
