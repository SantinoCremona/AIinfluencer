"""Indicadores y series para el Inicio del dashboard. Todo sale de la base y del disco; nada se estima.

Fechas: para lo generado con el pipeline se usa `generations.at`; para archivos traídos de afuera (p. ej. clips
hechos en el chat de Higgsfield) se usa la fecha del archivo, y se avisa en `notes`.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import date, datetime, timedelta

from . import budget, config, db, ideas, library

AI_IMAGE_GROUPS = ("referencias", "candidatas", "generadas")


def _day(iso: str) -> date:
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).date()


def _week(d: date) -> str:
    return (d - timedelta(days=d.weekday())).isoformat()


def _month(d: date) -> str:
    return d.strftime("%Y-%m")


def summary() -> dict:
    vids_files, imgs = library.videos(), library.images()
    with db.connect() as c:
        idea_counts = Counter(r[0] for r in c.execute("SELECT status FROM ideas"))
        vstatus = Counter(r[0] for r in c.execute("SELECT status FROM videos"))
        pub = c.execute("SELECT COUNT(DISTINCT video_id) FROM publications WHERE status='published'").fetchone()[0]
        gen = {(r[0], r[1]): r[2] for r in c.execute("SELECT kind, status, COUNT(*) FROM generations GROUP BY 1,2")}
        credits = c.execute("SELECT COALESCE(SUM(credits),0) FROM generations WHERE status='completed'").fetchone()[0]
        import re as _re  # noqa: PLC0415
        for (desc,) in c.execute("SELECT description FROM costs WHERE source != 'estimate'"):
            m = _re.search(r"(\d+(?:[.,]\d+)?)\s*créditos", desc or "")
            credits += float(m.group(1).replace(",", ".")) if m else 0
        failed = c.execute("SELECT COUNT(*) FROM generations WHERE status='failed'").fetchone()[0]
        dec = [dict(r) for r in c.execute("SELECT to_status, at FROM idea_decisions WHERE actor='human'")]
        idea_rows = [dict(r) for r in c.execute("SELECT id, category, status, created_at, decided_at FROM ideas")]
        metrics = [dict(r) for r in c.execute(
            "SELECT m.video_id, m.platform, m.views, m.likes, m.comments, m.shares, m.saves, m.completion_rate, "
            "m.captured_at FROM metrics m WHERE m.captured_at=(SELECT MAX(captured_at) FROM metrics m2 "
            "WHERE m2.video_id=m.video_id AND m2.platform=m.platform) ORDER BY m.video_id")]

    finished = [v for v in vids_files if v["stage"] not in ("generado", "en_proceso")]
    clips = [v for v in vids_files if v["stage"] == "generado"]
    ai_imgs = [i for i in imgs if i["group"] in AI_IMAGE_GROUPS]
    kpis = {
        "ideas_total": sum(idea_counts.values()), "ideas_pending": idea_counts.get("pending", 0),
        "ideas_approved": idea_counts.get("approved", 0), "ideas_rejected": idea_counts.get("rejected", 0),
        "videos_generated": len(clips), "videos_finished": len({v["video_id"] for v in finished}),
        "videos_finished_files": len(finished),
        "images_generated": len(ai_imgs),
        "videos_pending_review": vstatus.get("ready_for_review", 0),
        "videos_approved": vstatus.get("approved", 0) + vstatus.get("scheduled", 0),
        "videos_published": max(pub, vstatus.get("published", 0) + vstatus.get("analyzed", 0)),
        "videos_in_pipeline": sum(n for s, n in vstatus.items() if s not in ("idea", "archived")),
        "spent_usd": budget.spent(), "credits_logged": round(credits, 2), "generation_errors": failed,
        "pipeline_generations": sum(n for (k, s), n in gen.items() if s == "completed"),
    }

    # Producción por semana / mes (imágenes IA, clips de video, videos terminados)
    series = {"week": defaultdict(Counter), "month": defaultdict(Counter)}
    for kind, items in (("images", ai_imgs), ("clips", clips), ("finished", finished)):
        for it in items:
            d = _day(it["created"])
            series["week"][_week(d)][kind] += 1
            series["month"][_month(d)][kind] += 1
    production = {k: [{"period": p, "images": c["images"], "clips": c["clips"], "finished": c["finished"]}
                      for p, c in sorted(v.items())] for k, v in series.items()}

    # Ideas aprobadas vs rechazadas por categoría (estado actual)
    by_cat = defaultdict(Counter)
    for r in idea_rows:
        by_cat[r["category"]][r["status"]] += 1
    cats = [{"category": k, "label": ideas.categories().get(k, k), "approved": v["approved"],
             "rejected": v["rejected"], "pending": v["pending"]} for k, v in by_cat.items()]
    cats.sort(key=lambda x: -(x["approved"] + x["rejected"] + x["pending"]))

    # Evolución acumulada por día
    events = defaultdict(Counter)
    for r in idea_rows:
        events[_day(r["created_at"])]["ideas"] += 1
        if r["status"] == "approved" and r["decided_at"]:
            events[_day(r["decided_at"])]["approved"] += 1
    for v in finished:
        events[_day(v["created"])]["finished"] += 1
    evo, acc = [], Counter()
    if events:
        d, end = min(events), max(max(events), date.today())
        while d <= end:
            acc.update(events.get(d, Counter()))
            evo.append({"day": d.isoformat(), "ideas": acc["ideas"], "approved": acc["approved"],
                        "finished": acc["finished"]})
            d += timedelta(days=1)

    notes = []
    if any(v["tool_inferred"] for v in clips + ai_imgs):
        notes.append("Fechas de clips/imágenes traídos de afuera del pipeline = fecha del archivo en disco.")
    if not metrics:
        notes.append("Sin métricas de rendimiento cargadas (python -m studio metrics-import <csv>).")
    notes.append("Costos y créditos: sólo lo registrado en el proyecto (pipeline + cargas manuales). Lo generado en "
                 "el chat de Higgsfield con el trial ilimitado no tiene costo registrado.")
    return {"kpis": kpis, "production": production, "decisions_by_category": cats, "evolution": evo,
            "decision_events": len(dec), "metrics": metrics, "notes": notes,
            "budget_limits": config.budget()["limits"]}


def activity(limit: int = 40) -> list[dict]:
    """Historial unificado (estados, decisiones, feedback, trabajos, generaciones)."""
    q = [
        ("SELECT at, 'estado' AS kind, video_id AS ref, from_status || ' → ' || to_status AS what, actor, note "
         "FROM status_history"),
        ("SELECT d.at, 'idea' AS kind, d.idea_id AS ref, COALESCE(d.from_status,'') || ' → ' || d.to_status AS what, "
         "d.actor, d.reason AS note FROM idea_decisions d"),
        ("SELECT at, 'feedback' AS kind, video_id AS ref, aspect || ' ' || CASE sentiment WHEN 1 THEN '👍' "
         "WHEN -1 THEN '👎' ELSE '=' END AS what, actor, comment AS note FROM video_feedback"),
        ("SELECT started_at AS at, 'trabajo' AS kind, COALESCE(video_id,'') AS ref, kind || ' · ' || status AS what, "
         "'dashboard' AS actor, substr(COALESCE(log,''), -300) AS note FROM jobs"),
        ("SELECT at, 'generación' AS kind, video_id AS ref, kind || ' ' || COALESCE(model,'') || ' · ' || status AS what, "
         "provider AS actor, error AS note FROM generations"),
        ("SELECT created_at AS at, 'pedido' AS kind, '#' || id AS ref, 'ideas ×' || count || ' · ' || status AS what, "
         "mode AS actor, COALESCE(error, topic) AS note FROM idea_requests"),
    ]
    with db.connect() as c:
        rows = [dict(r) for r in c.execute(" UNION ALL ".join(q) + " ORDER BY at DESC LIMIT ?", (limit,))]
    return rows
