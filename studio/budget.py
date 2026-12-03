"""Control de costos. Nunca inventa precios: si un costo unitario es null, el estimado es 'desconocido'
y la generación exige aprobación explícita igual."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from . import config, db


def unit_cost_usd(kind: str) -> float | None:
    b = config.budget()["unit_costs"]
    credit = b.get("higgsfield_credit_usd")
    credits = b["credits"].get({"image": "image", "video": "video_5s", "lipsync": "lipsync"}[kind])
    if credit is None or credits is None:
        return None
    return round(credit * credits, 4)


def estimate_scene_plan(spec: dict, scenes: list[dict], kinds: list[str]) -> dict:
    takes = config.settings()["generation"]["takes_per_scene"]
    items, total, unknown = [], 0.0, False
    for s in scenes:
        for k in kinds:
            if k == "lipsync" and not s.get("lipsync"):
                continue
            c = unit_cost_usd(k)
            items.append({"scene": s["id"], "kind": k, "takes": takes, "unit_usd": c})
            if c is None:
                unknown = True
            else:
                total += c * takes
    return {"items": items, "total_usd": None if unknown else round(total, 2), "known_partial_usd": round(total, 2),
            "count": sum(i["takes"] for i in items)}


def spent(since: datetime | None = None, video_id: str | None = None) -> float:
    q = "SELECT COALESCE(SUM(COALESCE(actual_cost_usd, est_cost_usd, 0)),0) FROM generations WHERE status IN ('submitted','completed')"
    args: list = []
    if since:
        q += " AND at >= ?"
        args.append(since.isoformat(timespec="seconds"))
    if video_id:
        q += " AND video_id = ?"
        args.append(video_id)
    with db.connect() as c:
        gen = c.execute(q, args).fetchone()[0]
        q2 = "SELECT COALESCE(SUM(amount_usd),0) FROM costs WHERE source != 'estimate'"
        args2: list = []
        if since:
            q2 += " AND at >= ?"
            args2.append(since.isoformat(timespec="seconds"))
        if video_id:
            q2 += " AND video_id = ?"
            args2.append(video_id)
        manual = c.execute(q2, args2).fetchone()[0]
    return round(gen + manual, 2)


def check_limits(video_id: str, new_cost: float | None) -> list[str]:
    """Devuelve violaciones de presupuesto (lista vacía = OK). Con costo desconocido no puede garantizar límites."""
    lim = config.budget()["limits"]
    now = datetime.now(timezone.utc)
    problems = []
    add = new_cost or 0.0
    checks = [("video", spent(video_id=video_id), lim["per_video"]),
              ("semana", spent(since=now - timedelta(days=7)), lim["per_week"]),
              ("mes", spent(since=now - timedelta(days=30)), lim["per_month"])]
    for label, used, cap in checks:
        if used + add > cap:
            problems.append(f"tope por {label}: usado {used:.2f} + nuevo {add:.2f} > {cap:.2f} USD")
    if new_cost is None:
        problems.append("costo unitario desconocido (completar config/budget.yaml): no se puede verificar el tope")
    return problems


def report() -> str:
    now = datetime.now(timezone.utc)
    lim = config.budget()["limits"]
    lines = ["Presupuesto (USD)",
             f"  Últimos 7 días : {spent(since=now - timedelta(days=7)):.2f} / {lim['per_week']:.2f}",
             f"  Últimos 30 días: {spent(since=now - timedelta(days=30)):.2f} / {lim['per_month']:.2f}",
             f"  Tope por video : {lim['per_video']:.2f}"]
    with db.connect() as c:
        rows = c.execute("SELECT video_id, COUNT(*) n, COALESCE(SUM(COALESCE(actual_cost_usd, est_cost_usd,0)),0) usd "
                         "FROM generations WHERE status IN ('submitted','completed') GROUP BY video_id").fetchall()
    for r in rows:
        lines.append(f"  {r['video_id']}: {r['n']} generaciones · {r['usd']:.2f} USD")
    unknown = [k for k, v in config.budget()["unit_costs"]["credits"].items() if v is None]
    if config.budget()["unit_costs"].get("higgsfield_credit_usd") is None or unknown:
        lines.append("  ⚠ Costos unitarios sin cargar: " + ", ".join(["higgsfield_credit_usd", *unknown]))
    return "\n".join(lines)
