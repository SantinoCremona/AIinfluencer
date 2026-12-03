"""Analytics + Feedback Engine.

- Carga manual de métricas por CSV (las APIs no están conectadas). Nunca se inventan métricas.
- Reporte por pilar / formato / duración / hook con tamaño de muestra explícito.
- Candidatos a aprendizaje SOLO cuando hay muestra mínima; el humano decide qué pasa a LEARNINGS.md.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from . import config, db

MIN_SAMPLE = 5          # por grupo, para siquiera mencionar una tendencia
CSV_FIELDS = ["video_id", "platform", "captured_at", "hours_since_publish", "views", "reach", "likes", "comments",
              "shares", "saves", "avg_watch_time_s", "completion_rate", "retention_3s", "followers_gained",
              "traffic_source"]


def import_csv(path: Path) -> int:
    n = 0
    with open(path, newline="", encoding="utf-8") as f, db.connect() as c:
        for row in csv.DictReader(f):
            vals = {k: (row.get(k) or None) for k in CSV_FIELDS}
            if not vals["video_id"] or not vals["platform"] or not vals["captured_at"]:
                continue
            cols = ", ".join(vals)
            c.execute(f"INSERT OR REPLACE INTO metrics ({cols}, source) VALUES ({', '.join('?' * len(vals))}, 'manual')",
                      tuple(vals.values()))
            n += 1
    return n


def _latest_rows() -> list[dict]:
    q = """SELECT m.*, v.pillar, v.format, v.duration_target, v.hook FROM metrics m JOIN videos v ON v.id = m.video_id
           WHERE m.captured_at = (SELECT MAX(captured_at) FROM metrics m2 WHERE m2.video_id=m.video_id AND m2.platform=m.platform)"""
    with db.connect() as c:
        return [dict(r) for r in c.execute(q).fetchall()]


def derived(r: dict) -> dict:
    views = float(r["views"] or 0)
    k = views / 1000 if views else None
    inter = sum(float(r[x] or 0) for x in ("likes", "comments", "shares", "saves"))
    base = float(r["reach"] or 0) or views
    return {
        "engagement_rate": inter / base if base else None,
        "shares_per_1k": float(r["shares"] or 0) / k if k else None,
        "follows_per_1k": float(r["followers_gained"] or 0) / k if k else None,
        "comments_per_1k": float(r["comments"] or 0) / k if k else None,
        "saves_per_1k": float(r["saves"] or 0) / k if k else None,
        "completion_rate": float(r["completion_rate"]) if r["completion_rate"] else None,
    }


def _avg(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def group_report(rows: list[dict], key) -> list[dict]:
    groups = defaultdict(list)
    for r in rows:
        groups[key(r)].append({**r, **derived(r)})
    out = []
    for g, items in groups.items():
        out.append({"group": g, "n": len(items), "views": _avg([float(i["views"] or 0) for i in items]),
                    **{m: _avg([i[m] for i in items]) for m in
                       ("engagement_rate", "shares_per_1k", "follows_per_1k", "comments_per_1k", "completion_rate")}})
    return sorted(out, key=lambda x: (x["follows_per_1k"] or 0), reverse=True)


def _fmt(x, pct=False):
    if x is None:
        return "—"
    return f"{x * 100:.1f}%" if pct else f"{x:,.1f}"


def report() -> str:
    rows = _latest_rows()
    if not rows:
        return "# Reporte de performance\n\nSin métricas cargadas. Cargar con `python -m studio metrics-import <csv>` " \
               "(plantilla: analytics/metrics/template.csv).\n"
    lines = ["# Reporte de performance", "",
             f"Publicaciones con datos: **{len(rows)}** · muestra mínima por grupo para sacar conclusiones: {MIN_SAMPLE}", ""]
    dims = {"Pilar": lambda r: r["pillar"], "Formato": lambda r: r["format"], "Plataforma": lambda r: r["platform"],
            "Duración": lambda r: "≤20s" if (r["duration_target"] or 0) <= 20 else ("21–30s" if r["duration_target"] <= 30 else ">30s")}
    candidates = []
    for name, fn in dims.items():
        g = group_report(rows, fn)
        lines += [f"## Por {name.lower()}", "", "| Grupo | n | Views prom. | Engagement | Shares/1k | Seguidores/1k | Comentarios/1k | Finalización |",
                  "|---|---|---|---|---|---|---|---|"]
        for x in g:
            flag = "" if x["n"] >= MIN_SAMPLE else " ⚠️"
            lines.append(f"| {x['group']}{flag} | {x['n']} | {_fmt(x['views'])} | {_fmt(x['engagement_rate'], True)} | "
                         f"{_fmt(x['shares_per_1k'])} | {_fmt(x['follows_per_1k'])} | {_fmt(x['comments_per_1k'])} | "
                         f"{_fmt(x['completion_rate'], True)} |")
        lines.append("")
        solid = [x for x in g if x["n"] >= MIN_SAMPLE and x["follows_per_1k"] is not None]
        if len(solid) >= 2:
            best, worst = solid[0], solid[-1]
            candidates.append(f"{name}: '{best['group']}' convierte {_fmt(best['follows_per_1k'])} seguidores/1k vs "
                              f"'{worst['group']}' {_fmt(worst['follows_per_1k'])} (n={best['n']} vs {worst['n']}).")
    lines += ["## Candidatos a aprendizaje (revisar antes de pasar a LEARNINGS.md)", ""]
    lines += [f"- {c}" for c in candidates] or ["- Muestra insuficiente para cualquier conclusión. Seguir publicando y midiendo."]
    lines += ["", "⚠️ = grupo con muestra menor al mínimo: solo indicativo."]
    return "\n".join(lines) + "\n"


def write_report() -> Path:
    from datetime import date  # noqa: PLC0415
    out = config.ROOT / "analytics" / "reports" / f"report_{date.today().isoformat()}.md"
    out.write_text(report(), encoding="utf-8")
    return out
