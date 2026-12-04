"""Revisión humana y preparación de publicación. NADA se publica sin aprobación humana registrada."""
from __future__ import annotations

import json
from pathlib import Path

from . import config, db, workflow


def latest_export(pdir: Path, vid: str) -> Path | None:
    import re  # noqa: PLC0415
    ex = [p for p in (pdir / "exports").glob(f"{vid}_*.mp4") if re.search(r"_v\d+$", p.stem)]
    ex.sort(key=lambda p: (p.stat().st_mtime, int(p.stem.split("_v")[-1])))   # el más reciente (incluye cortes del usuario)
    return ex[-1] if ex else None


def caption_for(spec: dict, platform: str) -> str:
    tags = " ".join(f"#{h}" for h in spec["hashtags"].get(platform, []))
    body = spec["caption"].strip()
    if spec.get("cta"):
        body += f"\n\n{spec['cta']}"
    return f"{body}\n\n{tags}".strip()


def write_review(spec: dict, pdir: Path, export: Path, qc_md: str | None) -> Path:
    rdir = pdir / "review"
    rdir.mkdir(parents=True, exist_ok=True)
    rel = lambda p: p.relative_to(config.ROOT)  # noqa: E731
    cover = export.with_name(export.stem + "_cover.jpg")
    lines = [f"# Revisión — {spec['id']} {spec['title']}", "",
             f"- **Video:** `{rel(export)}`", f"- **Portada:** `{rel(cover)}`" if cover.exists() else "",
             f"- **Pilar / formato:** {spec['pillar']} / {spec['format']}",
             f"- **Plataformas:** Instagram Reels · TikTok · YouTube Shorts (publicación manual asistida)", ""]
    for plat in ("instagram", "tiktok", "youtube"):
        lines += [f"### Caption {plat}", "```", caption_for(spec, plat), "```", ""]
    lines += ["### Decisión", "```bash",
              f"python -m studio approve {spec['id']} --note \"ok\"",
              f"python -m studio reject {spec['id']} --note \"motivo\"",
              f"python -m studio changes {spec['id']} --note \"qué cambiar\"   # vuelve a edición",
              f"python -m studio changes {spec['id']} --regen S3 --note \"rulos deformados\"   # pide regenerar escena",
              "```", ""]
    if qc_md:
        lines += ["---", "", qc_md]
    out = rdir / "REVIEW.md"
    out.write_text("\n".join(x for x in lines if x is not None), encoding="utf-8")
    return out


def decide(video_id: str, decision: str, note: str | None, export: Path | None, regen: list[str] | None = None) -> str:
    with db.connect() as c:
        c.execute("INSERT INTO reviews (video_id, export_path, decision, note, actor, at) VALUES (?,?,?,?,?,?)",
                  (video_id, str(export) if export else None, decision, note, "human", db.now()))
    if decision == "approved":
        return workflow.advance(video_id, "approved", "human", note)
    if decision == "changes_requested":
        target = "needs_regen" if regen else "editing"
        return workflow.advance(video_id, target, "human", (note or "") + (f" | regen: {regen}" if regen else ""))
    return workflow.advance(video_id, "archived", "human", note, force=True)


def prepare_publication(spec: dict, pdir: Path, when: str | None) -> list[Path]:
    row = db.get_video(spec["id"])
    if row["status"] not in ("approved", "scheduled"):
        raise PermissionError(f"{spec['id']} está en '{row['status']}'. Sólo se prepara publicación de videos APROBADOS.")
    export = latest_export(pdir, spec["id"])
    approved = pdir.parent.parent / "approved"
    approved.mkdir(exist_ok=True)
    out = []
    pubdir = pdir / "publish"
    pubdir.mkdir(exist_ok=True)
    for plat, pc in config.platforms()["platforms"].items():
        pkg = {"video_id": spec["id"], "platform": plat, "file": str(export.relative_to(config.ROOT)),
               "cover": str(export.with_name(export.stem + "_cover.jpg").relative_to(config.ROOT)),
               "caption": caption_for(spec, plat), "scheduled_for": when, "method": "manual",
               "platform_status": pc["status"], "ai_label": pc["ai_label"],
               "reminder": "Activar etiqueta de contenido IA. Publicar desde la app oficial. Registrar URL con "
                           f"`python -m studio published {spec['id']} --platform {plat} --url <URL>`"}
        p = pubdir / f"{plat}.json"
        p.write_text(json.dumps(pkg, indent=2, ensure_ascii=False))
        out.append(p)
        with db.connect() as c:
            c.execute("INSERT INTO publications (video_id, platform, scheduled_at, method, status, at) VALUES (?,?,?,?,?,?)",
                      (spec["id"], plat, when, "manual", "prepared", db.now()))
    return out
