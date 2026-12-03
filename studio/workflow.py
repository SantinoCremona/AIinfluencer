"""Máquina de estados del pipeline (config/workflow.yaml). Toda transición queda auditada."""
from __future__ import annotations

from . import config, db


class TransitionError(Exception):
    pass


def can_transition(from_s: str, to_s: str) -> bool:
    return to_s in config.workflow()["transitions"].get(from_s, [])


def is_human_only(from_s: str, to_s: str) -> bool:
    return f"{from_s}->{to_s}" in config.workflow().get("human_only", [])


def advance(video_id: str, to_status: str, actor: str = "system", note: str | None = None, force: bool = False) -> str:
    row = db.get_video(video_id)
    if row is None:
        raise TransitionError(f"Video {video_id} no existe en la base (corré `python -m studio sync`).")
    from_s = row["status"]
    if to_status not in config.workflow()["states"]:
        raise TransitionError(f"Estado desconocido: {to_status}")
    if from_s == to_status:
        return from_s
    if not force and not can_transition(from_s, to_status):
        allowed = config.workflow()["transitions"].get(from_s, [])
        raise TransitionError(f"{video_id}: {from_s} → {to_status} no permitido. Permitidos: {allowed}")
    if is_human_only(from_s, to_status) and actor != "human":
        raise TransitionError(f"{from_s} → {to_status} requiere aprobación humana (--by human).")
    ts = db.now()
    with db.connect() as c:
        c.execute("UPDATE videos SET status=?, updated_at=? WHERE id=?", (to_status, ts, video_id))
        c.execute("INSERT INTO status_history (video_id, from_status, to_status, actor, note, at) VALUES (?,?,?,?,?,?)",
                  (video_id, from_s, to_status, actor, note, ts))
    return to_status


def advance_path(video_id: str, targets: list[str], actor: str = "system", note: str | None = None) -> str:
    """Avanza por una secuencia de estados, salteando los que ya se pasaron. Se detiene en el primero no permitido."""
    status = db.get_video(video_id)["status"]
    for t in targets:
        if status == t:
            continue
        if can_transition(status, t) and not is_human_only(status, t):
            status = advance(video_id, t, actor, note)
    return status
