"""Aprendizaje de preferencias a partir de DECISIONES HUMANAS (no sólo de métricas).

Fuentes: idea_decisions (última decisión de cada idea), video_feedback (comentarios sobre videos), y métricas
cuando existan. Reglas para no sacar conclusiones exageradas:
- Tasa de aprobación suavizada (Beta(1,1): (a+1)/(n+2)), comparada con la tasa general.
- Sólo se habla de "tendencia" con al menos `min_sample` decisiones en el grupo y una diferencia ≥ `min_delta`.
- Un rechazo nunca prohíbe una categoría: se reporta como "tendés a rechazar", con n.
- Las ideas que se parecen a rechazadas se marcan para revisar, no se descartan.
Salida persistente (va a git): analytics/preferences.json + analytics/PREFERENCES.md, que Claude lee antes de idear.
"""
from __future__ import annotations

from pathlib import Path

import os

import json
import re
from collections import Counter, defaultdict

from . import config, db, ideas

DIMENSIONS = {"category": "Categoría", "format": "Formato", "humor_type": "Tipo de humor", "tone": "Tono",
              "theme": "Temática", "hook_type": "Tipo de hook", "engagement": "Potencial estimado",
              "duration_bucket": "Duración"}
STOP = set("de la el en y a que los las un una por con para no es lo se me mi muy mas más ya sin al del su "
           "le como o pero esto esta este eso esa demasiado".split())


def hook_type(hook: str | None) -> str | None:
    h = (hook or "").strip().lower()
    if not h:
        return None
    if "¿" in h or h.endswith("?"):
        return "pregunta"
    if re.search(r"\bvs\.?\b| ideal | real\b|expectativa", h):
        return "contraste"
    if re.match(r"(me |mi |mis |yo |compr|llegu|volv|vi |hice|arranco|bueno|ayer|hoy )", h):
        return "primera_persona"
    if re.match(r"(armame|decime|mirá|escuchame|no |nunca |si |pará)", h):
        return "interpelacion"
    return "afirmacion"


def duration_bucket(d) -> str | None:
    if d in (None, ""):
        return None
    d = float(d)
    return "≤15 s" if d <= 15 else "16–25 s" if d <= 25 else "26–40 s" if d <= 40 else ">40 s"


def _decided() -> list[dict]:
    """Estado actual de cada idea decidida + atributos derivados (snapshot de la idea al decidir)."""
    rows = []
    for i in ideas.list_ideas():
        if i["status"] not in ("approved", "rejected"):
            continue
        rows.append({**i, "hook_type": hook_type(i.get("hook")), "duration_bucket": duration_bucket(i.get("duration_s"))})
    return rows


def _lean(a: int, n: int, g: float, lc: dict) -> str:
    rate = (a + 1) / (n + 2)
    if n < lc["min_sample"]:
        return "pocos datos"
    if rate - g >= lc["min_delta"]:
        return "te suele gustar"
    if g - rate >= lc["min_delta"]:
        return "tendés a rechazar"
    return "neutral"


def analyze() -> dict:
    lc = ideas.cfg()["learning"]
    rows = _decided()
    n_all = len(rows)
    a_all = sum(r["status"] == "approved" for r in rows)
    g = (a_all + 1) / (n_all + 2)
    dims = {}
    for dim, label in DIMENSIONS.items():
        groups = defaultdict(lambda: [0, 0])
        for r in rows:
            v = r.get(dim)
            if v in (None, ""):
                continue
            groups[str(v)][1] += 1
            groups[str(v)][0] += r["status"] == "approved"
        items = [{"value": v, "label": ideas.categories().get(v, v) if dim == "category" else v,
                  "approved": a, "rejected": n - a, "n": n, "rate": round((a + 1) / (n + 2), 2),
                  "lean": _lean(a, n, g, lc)} for v, (a, n) in groups.items()]
        dims[dim] = {"label": label, "items": sorted(items, key=lambda x: (-x["n"], -x["rate"]))}

    reasons = [r["decision_reason"] for r in rows if r["status"] == "rejected" and r.get("decision_reason")]
    words = Counter(w for txt in reasons for w in re.findall(r"[a-záéíóúñü]{4,}", txt.lower()) if w not in STOP)

    # Ideas pendientes que se parecen a rechazadas (aviso, no descarte)
    rejected = [r for r in rows if r["status"] == "rejected"]
    flags = []
    for p in ideas.list_ideas("pending"):
        best = max(((ideas.similarity(ideas.idea_text(p), ideas.idea_text(r)), r) for r in rejected),
                   key=lambda x: x[0], default=(0, None))
        if best[1] and best[0] >= lc["similar_threshold"]:
            flags.append({"id": p["id"], "title": p["title"], "similar_to": best[1]["id"],
                          "similar_title": best[1]["title"], "score": round(best[0], 2),
                          "reason": best[1].get("decision_reason")})

    with db.connect() as c:
        fb = [dict(r) for r in c.execute("SELECT * FROM video_feedback ORDER BY at DESC")]
        hist = c.execute("SELECT COUNT(*) FROM idea_decisions WHERE actor='human'").fetchone()[0]
        n_metrics = c.execute("SELECT COUNT(*) FROM metrics").fetchone()[0]
    aspects = defaultdict(lambda: {"pos": 0, "neu": 0, "neg": 0, "comments": []})
    for f in fb:
        a = aspects[f["aspect"]]
        a["pos" if f["sentiment"] > 0 else "neg" if f["sentiment"] < 0 else "neu"] += 1
        if f.get("comment") and len(a["comments"]) < 5:
            a["comments"].append({"video_id": f["video_id"], "sentiment": f["sentiment"], "comment": f["comment"],
                                  "at": f["at"]})
    labels = ideas.cfg()["feedback_aspects"]
    feedback = [{"aspect": k, "label": labels.get(k, k), **v} for k, v in
                sorted(aspects.items(), key=lambda kv: -(kv[1]["pos"] + kv[1]["neg"] + kv[1]["neu"]))]

    return {"updated_at": db.now(), "decided": n_all, "approved": a_all, "rejected": n_all - a_all,
            "approval_rate": round(g, 2), "decision_events": hist, "dimensions": dims,
            "rejection_terms": [{"term": w, "n": n} for w, n in words.most_common(12)],
            "rejection_reasons": reasons[:20], "similar_to_rejected": flags, "video_feedback": feedback,
            "metrics_rows": n_metrics,
            "rules": {"min_sample": lc["min_sample"], "min_delta": lc["min_delta"]}}


def brief(p: dict | None = None) -> str:
    """Resumen corto para el generador de ideas (Claude Code o API)."""
    p = p or analyze()
    lines = [f"Decisiones registradas: {p['decided']} (aprobadas {p['approved']}, rechazadas {p['rejected']})."]
    for dim in ("category", "format", "humor_type", "tone", "hook_type", "duration_bucket"):
        d = p["dimensions"][dim]
        likes = [f"{x['label']} ({x['approved']}/{x['n']})" for x in d["items"] if x["lean"] == "te suele gustar"]
        dislikes = [f"{x['label']} ({x['rejected']}/{x['n']} rechazadas)" for x in d["items"]
                    if x["lean"] == "tendés a rechazar"]
        if likes:
            lines.append(f"- {d['label']}: suele aprobar {', '.join(likes)}")
        if dislikes:
            lines.append(f"- {d['label']}: tiende a rechazar {', '.join(dislikes)} (no prohibido: cambiar el enfoque)")
    if p["rejection_reasons"]:
        lines.append("- Motivos de rechazo recientes: " + " | ".join(p["rejection_reasons"][:6]))
    for f in p["video_feedback"]:
        bits = [f"{c['comment']}" for c in f["comments"][:2]]
        lines.append(f"- Feedback de video · {f['label']}: +{f['pos']} / −{f['neg']}" + (f" — {'; '.join(bits)}" if bits else ""))
    if p["decided"] < 10:
        lines.append("- Todavía hay pocas decisiones: proponer variedad de categorías y formatos.")
    return "\n".join(lines)


def out_dir() -> Path:
    """analytics/ (o STUDIO_ANALYTICS_DIR en pruebas, para no pisar las preferencias reales)."""
    return Path(os.environ.get("STUDIO_ANALYTICS_DIR") or config.ROOT / "analytics")


def refresh() -> dict:
    p = analyze()
    out = out_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "preferences.json").write_text(json.dumps(p, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "PREFERENCES.md").write_text(markdown(p), encoding="utf-8")
    return p


def markdown(p: dict) -> str:
    L = ["# Preferencias aprendidas de tus decisiones", "",
         "> Archivo generado por `studio/learning.py` (se recalcula con cada decisión). Claude lo lee antes de "
         "proponer ideas. Tendencia = al menos "
         f"{p['rules']['min_sample']} decisiones y {int(p['rules']['min_delta'] * 100)} puntos de diferencia "
         "contra tu tasa general. Un rechazo no prohíbe una categoría.", "",
         f"Actualizado: {p['updated_at']} · Ideas decididas: **{p['decided']}** (aprobadas {p['approved']}, "
         f"rechazadas {p['rejected']}) · tasa general suavizada {int(p['approval_rate'] * 100)} %", "",
         "## Resumen para el generador", "", brief(p), ""]
    for dim, d in p["dimensions"].items():
        if not d["items"]:
            continue
        L += [f"## {d['label']}", "", "| Valor | Aprobadas | Rechazadas | n | Lectura |", "|---|---|---|---|---|"]
        L += [f"| {x['label']} | {x['approved']} | {x['rejected']} | {x['n']} | {x['lean']} |" for x in d["items"]]
        L.append("")
    if p["similar_to_rejected"]:
        L += ["## Pendientes parecidas a ideas rechazadas", ""]
        L += [f"- {f['id']} «{f['title']}» ≈ {f['similar_to']} «{f['similar_title']}» ({f['score']})"
              + (f" — motivo: {f['reason']}" if f["reason"] else "") for f in p["similar_to_rejected"]]
        L.append("")
    if p["video_feedback"]:
        L += ["## Feedback sobre videos", ""]
        for f in p["video_feedback"]:
            L.append(f"- **{f['label']}**: 👍 {f['pos']} · 👎 {f['neg']} · = {f['neu']}")
            L += [f"  - {c['video_id']}: {c['comment']}" for c in f["comments"]]
        L.append("")
    L += ["## Métricas de rendimiento", "",
          f"{p['metrics_rows']} filas cargadas." + (" Sin métricas todavía: el aprendizaje usa sólo tus decisiones."
                                                   if not p["metrics_rows"] else " Ver analytics/reports/."), ""]
    return "\n".join(L)
