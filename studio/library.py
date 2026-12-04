"""Biblioteca multimedia: inventario de archivos REALES del proyecto (nada se lista si no existe en disco).

Videos: clips generados, animatics/cortes en proceso, exports terminados (y su estado de revisión/publicación).
Imágenes: referencias del personaje, candidatas, generadas, portadas, storyboard, perfil, recursos de posts.
La herramienta usada sale de la tabla `generations` cuando el archivo se generó con el pipeline; si no, de la
ubicación/nombre del archivo (p. ej. clips con job id de Higgsfield), y se marca como inferida.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from . import config, db

VIDEO_EXT = {".mp4", ".mov", ".webm"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp"}
JOB_RE = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){0,4}")

# (carpeta glob relativa a ROOT, tipo, grupo)
IMAGE_SOURCES = [
    ("assets/profile/*", "perfil"),
    ("assets/character_references/approved/*", "referencias"),
    ("assets/expressions/*", "referencias"), ("assets/outfits/*", "referencias"),
    ("assets/locations/*", "referencias"), ("assets/secondary_characters/*", "referencias"),
    ("assets/character_references/candidates/*", "candidatas"),
    ("production/projects/*/generated/images/*", "generadas"),
    ("production/projects/*/exports/*_cover.jpg", "portadas"),
    ("assets/posts/*", "publicaciones"), ("production/projects/*/publish/*.jpg", "publicaciones"),
    ("production/projects/*/storyboard/*.png", "storyboard"),
]
IMAGE_GROUPS = {"perfil": "Imágenes de perfil", "referencias": "Referencias del personaje",
                "candidatas": "Candidatas (sin aprobar)", "generadas": "Imágenes generadas",
                "portadas": "Miniaturas y portadas", "publicaciones": "Recursos para publicaciones",
                "storyboard": "Storyboard (tarjetas)"}
VIDEO_STAGES = {"generado": "Clip generado", "en_proceso": "En proceso", "terminado": "Terminado",
                "pendiente_revision": "Pendiente de revisión", "aprobado": "Aprobado para publicar",
                "publicado": "Publicado"}

_probe_cache: dict = {}


def cache_dir() -> Path:
    d = db.db_path().parent / "cache"
    d.mkdir(parents=True, exist_ok=True)
    return d


def rel(p: Path) -> str:
    return str(p.resolve().relative_to(config.ROOT))


def probe(p: Path) -> dict:
    key = (str(p), p.stat().st_mtime)
    if key in _probe_cache:
        return _probe_cache[key]
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,"
                          "width,height", "-of", "json", str(p)], capture_output=True, text=True)
    info = {}
    try:
        j = json.loads(out.stdout or "{}")
        v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
        info = {"duration": round(float(j.get("format", {}).get("duration", 0)), 2) or None,
                "width": v.get("width"), "height": v.get("height"), "codec": v.get("codec_name"),
                "audio": any(s.get("codec_type") == "audio" for s in j.get("streams", []))}
    except (ValueError, KeyError):
        pass
    _probe_cache[key] = info
    return info


def image_size(p: Path) -> dict:
    try:
        from PIL import Image  # noqa: PLC0415
        with Image.open(p) as im:
            return {"width": im.width, "height": im.height}
    except Exception:  # noqa: BLE001
        return {}


def _mtime(p: Path) -> str:
    return datetime.fromtimestamp(p.stat().st_mtime, tz=timezone.utc).isoformat(timespec="seconds")


def _video_of(p: Path) -> str | None:
    m = re.search(r"production/projects/(V\d+)_", str(p))
    if m:
        return m.group(1)
    return None


def _lookups() -> tuple[dict, dict, dict]:
    with db.connect() as c:
        gens = {}
        for r in c.execute("SELECT output_path, provider, model, at, status FROM generations WHERE output_path IS NOT NULL"):
            gens[str(Path(r["output_path"]).resolve())] = dict(r)
        vids = {r["id"]: dict(r) for r in c.execute("SELECT id, title, status FROM videos")}
        ideas_by_vid = {r["video_id"]: {"id": r["id"], "title": r["title"]}
                        for r in c.execute("SELECT id, title, video_id FROM ideas WHERE video_id IS NOT NULL")}
    return gens, vids, ideas_by_vid


def _tool(p: Path, gens: dict, kind: str) -> tuple[str, bool]:
    g = gens.get(str(p.resolve()))
    if g:
        return f"{g['provider']} · {g['model']}", False
    name, s = p.name, str(p)
    if "/exports/" in s:
        if "usuario" in name:
            return "Higgsfield (chat) + edición del usuario", True
        return "Pipeline FFmpeg (studio edit)", True
    if "/storyboard/" in s:
        return "Pipeline (tarjetas de storyboard)", True
    if "character_references" in s:
        return "Higgsfield · nano_banana_pro (sesión de referencias)", True
    if JOB_RE.search(name):
        return "Higgsfield (job " + JOB_RE.search(name).group(0)[:8] + ")", True
    return "desconocida", True


def videos() -> list[dict]:
    gens, vids, ideas_by_vid = _lookups()
    out = []
    root = config.ROOT
    for p in sorted(root.glob("production/projects/*/generated/video/*")) + \
            sorted(root.glob("production/projects/*/exports/*")):
        if p.suffix.lower() not in VIDEO_EXT:
            continue
        vid = _video_of(p)
        v = vids.get(vid) or {}
        if "/generated/" in str(p):
            stage = "generado"
        else:
            edl = p.parent.parent / "edit" / f"edl_v{p.stem.split('_v')[-1]}.json"
            animatic = False
            if edl.exists():
                try:
                    animatic = bool(json.loads(edl.read_text()).get("animatic"))
                except ValueError:
                    pass
            st = v.get("status")
            stage = ("en_proceso" if animatic else "publicado" if st in ("published", "analyzed") else
                     "aprobado" if st in ("approved", "scheduled") else "pendiente_revision" if st == "ready_for_review"
                     else "terminado")
        tool, inferred = _tool(p, gens, "video")
        out.append({"type": "video", "path": rel(p), "name": p.name, "video_id": vid, "video_title": v.get("title"),
                    "video_status": v.get("status"), "idea": ideas_by_vid.get(vid), "stage": stage,
                    "stage_label": VIDEO_STAGES[stage], "tool": tool, "tool_inferred": inferred,
                    "created": _mtime(p), "size_mb": round(p.stat().st_size / 1e6, 1), **probe(p),
                    "format": p.suffix.lstrip(".").upper()})
    return sorted(out, key=lambda x: x["created"], reverse=True)


def images() -> list[dict]:
    gens, vids, ideas_by_vid = _lookups()
    out, seen = [], set()
    for pattern, group in IMAGE_SOURCES:
        for p in sorted(config.ROOT.glob(pattern)):
            if p.suffix.lower() not in IMAGE_EXT or p in seen:
                continue
            seen.add(p)
            vid = _video_of(p)
            tool, inferred = _tool(p, gens, "image")
            status = ("aprobada" if group in ("referencias", "perfil") else "sin aprobar" if group == "candidatas"
                      else (vids.get(vid) or {}).get("status"))
            out.append({"type": "image", "path": rel(p), "name": p.name, "group": group,
                        "group_label": IMAGE_GROUPS[group], "video_id": vid, "idea": ideas_by_vid.get(vid),
                        "status": status, "tool": tool, "tool_inferred": inferred, "created": _mtime(p),
                        "size_mb": round(p.stat().st_size / 1e6, 1), **image_size(p),
                        "format": p.suffix.lstrip(".").upper()})
    return sorted(out, key=lambda x: x["created"], reverse=True)


def safe_path(relpath: str) -> Path:
    """Sólo archivos de medios dentro de assets/ o production/ (nada de .env, base, código)."""
    p = (config.ROOT / relpath).resolve()
    allowed = [(config.ROOT / d).resolve() for d in ("assets", "production")]
    if not any(p.is_relative_to(a) for a in allowed) or not p.is_file():
        raise FileNotFoundError(relpath)
    if p.suffix.lower() not in VIDEO_EXT | IMAGE_EXT | {".wav", ".mp3", ".m4a"}:
        raise FileNotFoundError(relpath)
    return p


def thumbnail(relpath: str, width: int = 480) -> Path:
    """Miniatura cacheada (JPG). Para videos, un cuadro a ~1 s."""
    p = safe_path(relpath)
    key = hashlib.sha1(f"{p}:{p.stat().st_mtime}:{width}".encode()).hexdigest()[:16]
    out = cache_dir() / f"{key}.jpg"
    if out.exists():
        return out
    if p.suffix.lower() in VIDEO_EXT:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", str(p), "-frames:v", "1",
                        "-vf", f"scale={width}:-2", "-q:v", "4", str(out)], check=True)
    else:
        from PIL import Image  # noqa: PLC0415
        with Image.open(p) as im:
            im = im.convert("RGB")
            im.thumbnail((width, width * 2))
            im.save(out, "JPEG", quality=82)
    return out
