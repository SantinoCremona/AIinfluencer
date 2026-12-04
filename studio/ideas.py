"""Ideas de contenido: alta (con anti-duplicados y chequeo rioplatense), decisiones humanas, paso a producción.

Estados: pending → approved | rejected (se puede cambiar después; cada cambio queda en idea_decisions).
Una idea aprobada NO arranca producción sola: hace falta `start_production` (botón del dashboard), que deja una
tarea para Claude Code (escribir el spec con escenas). Nunca se genera ni se gasta nada desde acá.
"""
from __future__ import annotations

import json
import math
import re
import unicodedata
from collections import Counter
from functools import lru_cache

import yaml

from . import config, db, lingo

FIELDS = ["title", "description", "category", "concept", "hook", "script", "duration_s", "engagement",
          "theme", "tone", "format", "humor_type"]
STATUSES = ("pending", "approved", "rejected")


class IdeaError(ValueError):
    pass


class DuplicateIdea(IdeaError):
    pass


@lru_cache(maxsize=1)
def cfg() -> dict:
    return yaml.safe_load((config.ROOT / "config/ideas.yaml").read_text(encoding="utf-8"))


def categories() -> dict:
    return cfg()["categories"]


# ───────────── texto ─────────────
def norm(text: str | None) -> str:
    t = unicodedata.normalize("NFKD", (text or "").lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9ñ ]+", " ", t)).strip()


def fingerprint(title: str) -> str:
    return norm(title)


def _grams(text: str) -> Counter:
    t = f"  {norm(text)}  "
    return Counter(t[i:i + 3] for i in range(len(t) - 2))


def similarity(a: str, b: str) -> float:
    """Coseno de trigramas de caracteres (0–1). Barato y suficiente para 'se parece demasiado'."""
    ga, gb = _grams(a), _grams(b)
    if not ga or not gb:
        return 0.0
    dot = sum(v * gb.get(k, 0) for k, v in ga.items())
    return dot / (math.sqrt(sum(v * v for v in ga.values())) * math.sqrt(sum(v * v for v in gb.values())))


def idea_text(i: dict) -> str:
    return " ".join(str(i.get(k) or "") for k in ("title", "concept", "hook"))


# ───────────── lectura ─────────────
def _row(r) -> dict:
    d = dict(r)
    for k in ("lingo_json", "similar_json"):
        d[k.replace("_json", "")] = json.loads(d.pop(k) or "[]")
    d["category_label"] = categories().get(d["category"], d["category"])
    return d


def list_ideas(status: str | None = None) -> list[dict]:
    q, args = "SELECT * FROM ideas", []
    if status:
        q += " WHERE status=?"
        args.append(status)
    q += " ORDER BY COALESCE(decided_at, created_at) DESC, id DESC"
    with db.connect() as c:
        return [_row(r) for r in c.execute(q, args)]


def get(idea_id: str) -> dict:
    with db.connect() as c:
        r = c.execute("SELECT * FROM ideas WHERE id=?", (idea_id,)).fetchone()
    if not r:
        raise IdeaError(f"No existe la idea {idea_id}")
    return _row(r)


def decisions(idea_id: str | None = None) -> list[dict]:
    q = "SELECT * FROM idea_decisions" + (" WHERE idea_id=?" if idea_id else "") + " ORDER BY at DESC, id DESC"
    with db.connect() as c:
        return [dict(r) for r in c.execute(q, (idea_id,) if idea_id else ())]


def _next_id(c) -> str:
    n = c.execute("SELECT COUNT(*) FROM ideas").fetchone()[0] + 1
    while c.execute("SELECT 1 FROM ideas WHERE id=?", (f"I{n:04d}",)).fetchone():
        n += 1
    return f"I{n:04d}"


# ───────────── alta ─────────────
def validate(data: dict) -> dict:
    d = {k: data.get(k) for k in FIELDS}
    for k in ("title", "category", "hook"):
        if not str(d.get(k) or "").strip():
            raise IdeaError(f"Falta '{k}'")
    cat = norm(d["category"]).replace(" ", "_")
    label_map = {norm(v): k for k, v in categories().items()}
    cat = cat if cat in categories() else label_map.get(norm(d["category"]))
    if not cat:
        raise IdeaError(f"Categoría desconocida: {data.get('category')} (válidas: {', '.join(categories())})")
    d["category"] = cat
    if d.get("engagement") and d["engagement"] not in cfg()["engagement"]:
        raise IdeaError(f"engagement debe ser {cfg()['engagement']}")
    if d.get("duration_s") not in (None, ""):
        d["duration_s"] = float(d["duration_s"])
        if not 5 <= d["duration_s"] <= 90:
            raise IdeaError("duración estimada fuera de rango (5–90 s)")
    for k, v in d.items():
        if isinstance(v, str):
            d[k] = v.strip()
    return d


def check_duplicates(d: dict, exclude: str | None = None) -> tuple[list[dict], list[dict]]:
    """→ (duplicados que bloquean, parecidos a rechazadas que se avisan)."""
    th = cfg()["learning"]
    dup, near_rejected = [], []
    with db.connect() as c:
        rows = [dict(r) for r in c.execute("SELECT id, title, concept, hook, status, decision_reason, fingerprint "
                                            "FROM ideas")]
    fp, txt = fingerprint(d["title"]), idea_text(d)
    for r in rows:
        if r["id"] == exclude:
            continue
        s = 1.0 if r["fingerprint"] == fp else similarity(txt, idea_text(r))
        if s >= th["duplicate_threshold"]:
            dup.append({"id": r["id"], "title": r["title"], "score": round(s, 2)})
        elif r["status"] == "rejected" and s >= th["similar_threshold"]:
            near_rejected.append({"id": r["id"], "title": r["title"], "score": round(s, 2),
                                  "reason": r["decision_reason"]})
    return dup, sorted(near_rejected, key=lambda x: -x["score"])[:3]


def lingo_check(d: dict) -> list[dict]:
    out = []
    for where in ("hook", "script"):
        for lvl, msg in lingo.check_text(d.get(where) or "", where):
            out.append({"level": lvl, "msg": msg})
    return out


def create(data: dict, source: str = "claude-code", request_id: int | None = None,
           video_id: str | None = None, status: str = "pending", created_at: str | None = None) -> dict:
    d = validate(data)
    dup, near = check_duplicates(d)
    if dup:
        raise DuplicateIdea(f"Duplicada: «{d['title']}» ≈ {', '.join(x['id'] + ' ' + x['title'] for x in dup)}")
    ts = created_at or db.now()
    with db.connect() as c:
        iid = _next_id(c)
        row = {**d, "id": iid, "fingerprint": fingerprint(d["title"]), "status": status, "source": source,
               "request_id": request_id, "video_id": video_id, "lingo_json": json.dumps(lingo_check(d), ensure_ascii=False),
               "similar_json": json.dumps(near, ensure_ascii=False), "created_at": ts, "updated_at": ts}
        c.execute(f"INSERT INTO ideas ({', '.join(row)}) VALUES ({', '.join('?' * len(row))})", tuple(row.values()))
    return get(iid)


def update(idea_id: str, data: dict) -> dict:
    cur = get(idea_id)
    d = validate({**{k: cur.get(k) for k in FIELDS}, **data})
    dup, near = check_duplicates(d, exclude=idea_id)
    if dup:
        raise DuplicateIdea(f"Quedaría duplicada con {dup[0]['id']} {dup[0]['title']}")
    with db.connect() as c:
        sets = {**d, "fingerprint": fingerprint(d["title"]), "lingo_json": json.dumps(lingo_check(d), ensure_ascii=False),
                "similar_json": json.dumps(near, ensure_ascii=False), "updated_at": db.now()}
        c.execute(f"UPDATE ideas SET {', '.join(k + '=?' for k in sets)} WHERE id=?", (*sets.values(), idea_id))
    return get(idea_id)


# ───────────── decisiones ─────────────
def decide(idea_id: str, status: str, reason: str | None = None, actor: str = "human", at: str | None = None) -> dict:
    if status not in STATUSES:
        raise IdeaError(f"Estado inválido: {status}")
    cur = get(idea_id)
    if cur["status"] == status and not reason:
        return cur
    ts = at or db.now()
    snapshot = {k: cur.get(k) for k in ["id", *FIELDS, "source", "video_id"]}
    with db.connect() as c:
        c.execute("INSERT INTO idea_decisions (idea_id, from_status, to_status, reason, snapshot_json, actor, at) "
                  "VALUES (?,?,?,?,?,?,?)", (idea_id, cur["status"], status, reason,
                                             json.dumps(snapshot, ensure_ascii=False), actor, ts))
        c.execute("UPDATE ideas SET status=?, decided_at=?, decision_reason=?, updated_at=? WHERE id=?",
                  (status, None if status == "pending" else ts, reason, ts, idea_id))
        vid = cur.get("video_id")
        vrow = c.execute("SELECT status FROM videos WHERE id=?", (vid,)).fetchone() if vid else None
        if vrow and status == "rejected" and vrow[0] in ("idea", "selected", "script_pending"):
            # una idea rechazada no sigue en producción: su spec se archiva (reversible, queda en el historial)
            c.execute("UPDATE videos SET status='archived', updated_at=? WHERE id=?", (ts, vid))
            c.execute("INSERT INTO status_history (video_id, from_status, to_status, actor, note, at) "
                      "VALUES (?,?,?,?,?,?)", (vid, vrow[0], "archived", actor, f"idea {idea_id} rechazada", ts))
        elif vrow and status != "rejected" and vrow[0] == "archived":
            c.execute("UPDATE videos SET status='script_pending', updated_at=? WHERE id=?", (ts, vid))
            c.execute("INSERT INTO status_history (video_id, from_status, to_status, actor, note, at) "
                      "VALUES (?,?,?,?,?,?)", (vid, "archived", "script_pending", actor,
                                               f"idea {idea_id} vuelve a {status}", ts))
        if status != "approved" and cur.get("production_status") == "queued":
            c.execute("UPDATE production_tasks SET status='cancelled', updated_at=?, note=? WHERE idea_id=? "
                      "AND status='queued'", (ts, f"idea pasó a {status}", idea_id))
            c.execute("UPDATE ideas SET production_status=NULL WHERE id=?", (idea_id,))
    return get(idea_id)


# ───────────── producción ─────────────
def start_production(idea_id: str, instructions: str | None = None) -> dict:
    """Sólo ideas APROBADAS. Deja una tarea para Claude Code: escribir spec + escenas (content/videos/Vxx.yaml)."""
    i = get(idea_id)
    if i["status"] != "approved":
        raise IdeaError("Sólo se puede producir una idea aprobada")
    if i["video_id"]:
        raise IdeaError(f"Ya está en producción como {i['video_id']}")
    with db.connect() as c:
        open_task = c.execute("SELECT id FROM production_tasks WHERE idea_id=? AND status IN ('queued','in_progress')",
                              (idea_id,)).fetchone()
        if open_task:
            raise IdeaError(f"Ya hay una tarea abierta (#{open_task[0]})")
        ts = db.now()
        cur = c.execute("INSERT INTO production_tasks (idea_id, kind, status, instructions, created_at, updated_at) "
                        "VALUES (?,?,?,?,?,?)", (idea_id, "write_spec", "queued", instructions, ts, ts))
        c.execute("UPDATE ideas SET production_status='queued', updated_at=? WHERE id=?", (ts, idea_id))
        tid = cur.lastrowid
    return {"task_id": tid, "idea": get(idea_id)}


def tasks(status: str | None = None) -> list[dict]:
    q = ("SELECT t.*, i.title AS idea_title FROM production_tasks t LEFT JOIN ideas i ON i.id=t.idea_id" +
         (" WHERE t.status=?" if status else "") + " ORDER BY t.created_at DESC, t.id DESC")
    with db.connect() as c:
        return [dict(r) for r in c.execute(q, (status,) if status else ())]


def complete_task(task_id: int, video_id: str | None, note: str | None = None) -> dict:
    ts = db.now()
    with db.connect() as c:
        t = c.execute("SELECT * FROM production_tasks WHERE id=?", (task_id,)).fetchone()
        if not t:
            raise IdeaError(f"No existe la tarea #{task_id}")
        c.execute("UPDATE production_tasks SET status='done', video_id=?, note=?, updated_at=? WHERE id=?",
                  (video_id, note, ts, task_id))
        if t["idea_id"]:
            c.execute("UPDATE ideas SET video_id=COALESCE(?, video_id), production_status='in_production', "
                      "updated_at=? WHERE id=?", (video_id, ts, t["idea_id"]))
    return dict(t)


# ───────────── pedidos de ideas ─────────────
def request(topic: str | None, count: int, category: str | None, mode: str) -> int:
    mx = cfg()["generation"]["max_count"]
    count = max(1, min(int(count or cfg()["generation"]["default_count"]), mx))
    if category and category not in categories():
        raise IdeaError(f"Categoría desconocida: {category}")
    with db.connect() as c:
        return c.execute("INSERT INTO idea_requests (topic, category, count, status, mode, created_at) "
                         "VALUES (?,?,?,?,?,?)", ((topic or "").strip() or None, category, count, "queued", mode,
                                                  db.now())).lastrowid


def requests_list(status: str | None = None) -> list[dict]:
    q = "SELECT * FROM idea_requests" + (" WHERE status=?" if status else "") + " ORDER BY id DESC"
    with db.connect() as c:
        return [dict(r) for r in c.execute(q, (status,) if status else ())]


def finish_request(req_id: int, status: str, result: str | None = None, error: str | None = None) -> None:
    with db.connect() as c:
        c.execute("UPDATE idea_requests SET status=?, result=?, error=?, done_at=? WHERE id=?",
                  (status, result, error, db.now(), req_id))


# ───────────── importación de specs existentes ─────────────
def import_specs() -> list[str]:
    """Cada spec de content/videos/ es una idea ya desarrollada. Idempotente (por video_id)."""
    from . import specs  # noqa: PLC0415
    ov, pm = cfg()["spec_category_overrides"], cfg()["pillar_to_category"]
    added = []
    with db.connect() as c:
        known = {r[0] for r in c.execute("SELECT video_id FROM ideas WHERE video_id IS NOT NULL")}
        human = {r["video_id"]: dict(r) for r in c.execute(
            "SELECT video_id, to_status, note, at FROM status_history WHERE actor='human' AND to_status IN "
            "('script_approved','approved') ORDER BY at")}
    for spec, _ in specs.load_all():
        vid = spec["id"]
        if vid in known:
            continue
        script = " ".join(specs.clean_vo(s.get("vo") or "") for s in spec.get("scenes", []) if s.get("vo"))
        data = {"title": spec["title"], "description": spec.get("objective"), "concept": spec.get("idea"),
                "category": ov.get(vid) or pm.get(spec.get("pillar"), "cotidianas"), "hook": spec.get("hook"),
                "script": script, "duration_s": spec.get("duration_target"), "format": spec.get("format"),
                "theme": spec.get("running_joke"), "tone": None, "humor_type": None,
                "engagement": _engagement(spec.get("scores") or {})}
        try:
            idea = create(data, source="spec", video_id=vid,
                          created_at=_created(vid))
        except DuplicateIdea:
            continue
        h = human.get(vid)
        if h:   # el usuario ya aprobó este guion/video: queda registrado como decisión real
            decide(idea["id"], "approved", f"importado: {h['note']}", actor="human", at=h["at"])
        with db.connect() as c:
            c.execute("UPDATE ideas SET production_status='in_production' WHERE id=?", (idea["id"],))
        added.append(vid)
    return added


def _engagement(scores: dict) -> str | None:
    vals = [scores.get(k) for k in ("comments", "shares", "hook") if scores.get(k) is not None]
    if not vals:
        return None
    m = sum(vals) / len(vals)
    return "alto" if m >= 8 else "medio" if m >= 6 else "bajo"


def _created(vid: str) -> str:
    with db.connect() as c:
        r = c.execute("SELECT created_at FROM videos WHERE id=?", (vid,)).fetchone()
    return r[0] if r else db.now()
