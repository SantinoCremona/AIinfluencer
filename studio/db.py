"""Base SQLite: estado del pipeline, historial, generaciones (con costo), publicaciones y métricas."""
from __future__ import annotations

import os
from pathlib import Path

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone

from . import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS videos (
    id TEXT PRIMARY KEY,
    slug TEXT NOT NULL,
    title TEXT NOT NULL,
    pillar TEXT, format TEXT, hook TEXT,
    duration_target REAL, priority INTEGER, difficulty TEXT,
    score REAL,
    status TEXT NOT NULL DEFAULT 'idea',
    spec_path TEXT,
    project_dir TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS status_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL REFERENCES videos(id),
    from_status TEXT, to_status TEXT NOT NULL,
    actor TEXT NOT NULL, note TEXT, at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS generations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL, scene_id TEXT, kind TEXT NOT NULL,   -- image | video | lipsync | voice
    provider TEXT NOT NULL, model TEXT, request_id TEXT,
    prompt TEXT, arguments_json TEXT,
    status TEXT NOT NULL,                                        -- planned | submitted | completed | failed | dry_run
    output_path TEXT, output_url TEXT,
    est_cost_usd REAL, actual_cost_usd REAL, credits REAL,
    qc_result TEXT,                                              -- pass | fail | null
    error TEXT, at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS costs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT, category TEXT NOT NULL, description TEXT,
    amount_usd REAL NOT NULL, source TEXT NOT NULL,              -- estimate | manual | invoice
    at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL, export_path TEXT, decision TEXT NOT NULL,  -- approved | rejected | changes_requested
    note TEXT, actor TEXT NOT NULL, at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS publications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL, platform TEXT NOT NULL,
    scheduled_at TEXT, published_at TEXT, url TEXT,
    method TEXT NOT NULL,                                        -- manual | api
    status TEXT NOT NULL,                                        -- prepared | scheduled | published
    at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL, platform TEXT NOT NULL, captured_at TEXT NOT NULL,
    hours_since_publish REAL,
    views INTEGER, reach INTEGER, likes INTEGER, comments INTEGER, shares INTEGER, saves INTEGER,
    avg_watch_time_s REAL, completion_rate REAL, retention_3s REAL, followers_gained INTEGER,
    traffic_source TEXT, source TEXT NOT NULL DEFAULT 'manual',
    UNIQUE(video_id, platform, captured_at)
);
CREATE TABLE IF NOT EXISTS ideas (
    id TEXT PRIMARY KEY,                                         -- I0001…
    fingerprint TEXT NOT NULL UNIQUE,                            -- título normalizado (anti-duplicados)
    title TEXT NOT NULL, description TEXT, category TEXT NOT NULL,
    concept TEXT, hook TEXT, script TEXT,
    duration_s REAL, engagement TEXT,                            -- bajo | medio | alto (estimado, no métrica)
    theme TEXT, tone TEXT, format TEXT, humor_type TEXT,
    status TEXT NOT NULL DEFAULT 'pending',                      -- pending | approved | rejected
    source TEXT NOT NULL,                                        -- claude-code | claude-api | spec | manual
    request_id INTEGER, video_id TEXT, lingo_json TEXT, similar_json TEXT,
    production_status TEXT,                                      -- null | queued | in_production
    created_at TEXT NOT NULL, decided_at TEXT, decision_reason TEXT, updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS idea_decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    idea_id TEXT NOT NULL, from_status TEXT, to_status TEXT NOT NULL,
    reason TEXT, snapshot_json TEXT NOT NULL, actor TEXT NOT NULL, at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS idea_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    topic TEXT, category TEXT, count INTEGER NOT NULL,
    status TEXT NOT NULL,                                        -- queued | done | failed
    mode TEXT NOT NULL,                                          -- claude-code | claude-api
    result TEXT, error TEXT, created_at TEXT NOT NULL, done_at TEXT
);
CREATE TABLE IF NOT EXISTS production_tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    idea_id TEXT, video_id TEXT, kind TEXT NOT NULL,             -- write_spec | revise
    status TEXT NOT NULL,                                        -- queued | in_progress | done | cancelled
    instructions TEXT, note TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS video_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id TEXT NOT NULL, export_path TEXT, aspect TEXT NOT NULL,
    sentiment INTEGER NOT NULL,                                  -- 1 me gusta | 0 neutro | -1 no me gusta
    comment TEXT, actor TEXT NOT NULL DEFAULT 'human', at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kind TEXT NOT NULL, video_id TEXT, command TEXT NOT NULL,
    status TEXT NOT NULL,                                        -- running | done | failed
    log TEXT, started_at TEXT NOT NULL, ended_at TEXT
);
CREATE TABLE IF NOT EXISTS experiments (
    id TEXT PRIMARY KEY, hypothesis TEXT NOT NULL, variable TEXT NOT NULL,
    variant_a TEXT, variant_b TEXT, videos_a TEXT, videos_b TEXT,
    metric TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'planned', result TEXT, at TEXT NOT NULL
);
"""


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def db_path():
    # STUDIO_DB permite correr tests/pruebas end-to-end sobre una copia sin tocar la base real.
    return Path(os.environ["STUDIO_DB"]) if os.environ.get("STUDIO_DB") else config.path("db")


@contextmanager
def connect():
    p = db_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(p)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init() -> None:
    with connect() as c:
        c.executescript(SCHEMA)
    from . import backup  # noqa: PLC0415  (restaura decisiones humanas si la base es nueva)
    backup.restore_if_empty()


def get_video(video_id: str):
    with connect() as c:
        return c.execute("SELECT * FROM videos WHERE id=?", (video_id,)).fetchone()


def upsert_video(spec: dict, spec_path: str, score: float) -> None:
    ts = now()
    with connect() as c:
        row = c.execute("SELECT id FROM videos WHERE id=?", (spec["id"],)).fetchone()
        fields = dict(slug=spec["slug"], title=spec["title"], pillar=spec.get("pillar"), format=spec.get("format"),
                      hook=spec.get("hook"), duration_target=spec.get("duration_target"),
                      priority=spec.get("priority"), difficulty=spec.get("difficulty"), score=score,
                      spec_path=spec_path)
        if row:
            sets = ", ".join(f"{k}=?" for k in fields) + ", updated_at=?"
            c.execute(f"UPDATE videos SET {sets} WHERE id=?", (*fields.values(), ts, spec["id"]))
        else:
            cols = ", ".join(["id", *fields, "status", "created_at", "updated_at"])
            qs = ", ".join("?" * (len(fields) + 4))
            c.execute(f"INSERT INTO videos ({cols}) VALUES ({qs})", (spec["id"], *fields.values(), "idea", ts, ts))
            c.execute("INSERT INTO status_history (video_id, from_status, to_status, actor, note, at) VALUES (?,?,?,?,?,?)",
                      (spec["id"], None, "idea", "system", "importado desde spec", ts))


def log_generation(**kw) -> int:
    kw.setdefault("at", now())
    if "arguments_json" in kw and not isinstance(kw["arguments_json"], str):
        kw["arguments_json"] = json.dumps(kw["arguments_json"], ensure_ascii=False)
    cols = ", ".join(kw)
    with connect() as c:
        cur = c.execute(f"INSERT INTO generations ({cols}) VALUES ({', '.join('?' * len(kw))})", tuple(kw.values()))
        return cur.lastrowid


def update_generation(gen_id: int, **kw) -> None:
    sets = ", ".join(f"{k}=?" for k in kw)
    with connect() as c:
        c.execute(f"UPDATE generations SET {sets} WHERE id=?", (*kw.values(), gen_id))
