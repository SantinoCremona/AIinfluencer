"""Carga y validación de specs de video (content/videos/*.yaml)."""
from __future__ import annotations

import re
from pathlib import Path

import yaml

from . import config

SHOTS = {"selfie", "rear_handheld", "pov", "tripod", "detail", "over_shoulder", "mirror", "dashcam"}
REQUIRED = ["id", "slug", "title", "pillar", "format", "objective", "idea", "hook", "duration_target",
            "difficulty", "priority", "acting", "voice_direction", "scenes", "caption", "hashtags", "cover", "scores"]
SCENE_REQUIRED = ["id", "duration", "location", "outfit", "shot", "action", "expression"]
DIRECTION_TAG = re.compile(r"\[[^\]]*\]")


def spec_files() -> list[Path]:
    return sorted(config.path("videos_specs").glob("V*.yaml"))


def load(video_id: str) -> tuple[dict, Path]:
    for f in spec_files():
        if f.name.split("_")[0] == video_id:
            return yaml.safe_load(f.read_text(encoding="utf-8")), f
    raise FileNotFoundError(f"No hay spec para {video_id} en {config.path('videos_specs')}")


def load_all() -> list[tuple[dict, Path]]:
    return [(yaml.safe_load(f.read_text(encoding="utf-8")), f) for f in spec_files()]


def clean_vo(text: str | None) -> str:
    """Texto hablado sin marcas de dirección ([pausa], [suspiro], ...)."""
    if not text:
        return ""
    return re.sub(r"\s+", " ", DIRECTION_TAG.sub(" ", text)).strip()


def validate(spec: dict) -> list[str]:
    errs: list[str] = []
    for k in REQUIRED:
        if k not in spec or spec[k] in (None, ""):
            errs.append(f"falta campo '{k}'")
    outfits, locs = config.wardrobe(), config.locations()
    props = spec.get("props") or {}
    ids = set()
    for s in spec.get("scenes", []):
        sid = s.get("id", "?")
        if sid in ids:
            errs.append(f"{sid}: id de escena duplicado")
        ids.add(sid)
        for k in SCENE_REQUIRED:
            if k not in s:
                errs.append(f"{sid}: falta '{k}'")
        if s.get("outfit") not in outfits:
            errs.append(f"{sid}: outfit '{s.get('outfit')}' no existe en wardrobe.yaml")
        if s.get("location") not in locs:
            errs.append(f"{sid}: locación '{s.get('location')}' no existe en locations.yaml")
        if s.get("shot") not in SHOTS:
            errs.append(f"{sid}: shot '{s.get('shot')}' inválido ({sorted(SHOTS)})")
        if s.get("outfit_extra") and s["outfit_extra"] not in props:
            errs.append(f"{sid}: outfit_extra '{s['outfit_extra']}' no definido en props")
        if not (1 <= float(s.get("duration", 0)) <= 10):
            errs.append(f"{sid}: duración fuera de rango 1–10 s")
    total = sum(float(s.get("duration", 0)) for s in spec.get("scenes", []))
    if total > config.settings()["video"]["max_duration_s"]:
        errs.append(f"duración total {total}s supera el máximo")
    cover = spec.get("cover")
    if isinstance(cover, dict) and cover.get("scene") not in ids:
        errs.append(f"cover.scene '{cover.get('scene')}' no existe")
    for s in spec.get("scenes", []):
        vo = clean_vo(s.get("vo")).lower()
        if re.search(r"\b(perro|perrito|guau|ladr|hueso|cucha)\w*", vo):
            errs.append(f"{s['id']}: el guion menciona su especie (regla de personaje)")
    from . import lingo  # identidad rioplatense: tuteo/regionalismos ajenos son error
    errs += lingo.errors(spec)
    return errs
