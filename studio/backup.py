"""Respaldo en texto (JSONL) de las tablas con decisiones humanas e historial.

La base SQLite (database/studio.db) no va a git y el contenedor de la nube es efímero: si la base se pierde,
`restore_if_empty()` (lo llama db.init) la reconstruye desde database/backup/*.jsonl, que sí va a git.
Se escribe después de cada cambio hecho desde el dashboard o los comandos de ideas/feedback.
"""
from __future__ import annotations

import io
import json
import shutil
import zipfile
from pathlib import Path

from . import db

# Orden de restauración (respeta claves foráneas: videos antes que status_history)
TABLES = ["videos", "status_history", "ideas", "idea_decisions", "idea_requests", "production_tasks",
          "video_feedback", "reviews", "publications", "generations", "costs", "metrics", "jobs"]


def backup_dir() -> Path:
    return db.db_path().parent / "backup"


def export_all() -> Path:
    d = backup_dir()
    d.mkdir(parents=True, exist_ok=True)
    with db.connect() as c:
        for t in TABLES:
            rows = [dict(r) for r in c.execute(f"SELECT * FROM {t} ORDER BY rowid")]
            tmp = d / f"{t}.jsonl.tmp"
            tmp.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows),
                           encoding="utf-8")
            tmp.replace(d / f"{t}.jsonl")          # escritura atómica: nunca queda un respaldo a medias
    return d


def restore_if_empty() -> dict:
    """Restaura cada tabla vacía desde su JSONL. Nunca pisa datos existentes."""
    d, restored = backup_dir(), {}
    if not d.exists():
        return restored
    with db.connect() as c:
        for t in TABLES:
            f = d / f"{t}.jsonl"
            if not f.exists() or c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]:
                continue
            cols_ok = {r[1] for r in c.execute(f"PRAGMA table_info({t})")}
            n = 0
            for line in f.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                row = {k: v for k, v in json.loads(line).items() if k in cols_ok}
                c.execute(f"INSERT OR IGNORE INTO {t} ({', '.join(row)}) VALUES ({', '.join('?' * len(row))})",
                          tuple(row.values()))
                n += 1
            if n:
                restored[t] = n
    return restored


def zip_bytes() -> bytes:
    """Exportación descargable: JSONL de todas las tablas + copia consistente de la base."""
    export_all()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(backup_dir().glob("*.jsonl")):
            z.write(f, f"backup/{f.name}")
        tmp = backup_dir() / "_snapshot.db"
        import sqlite3  # noqa: PLC0415
        src, dst = sqlite3.connect(db.db_path()), sqlite3.connect(tmp)
        with dst:
            src.backup(dst)
        src.close(), dst.close()
        z.write(tmp, "studio.db")
        tmp.unlink()
        for extra in ("analytics/preferences.json", "analytics/PREFERENCES.md"):
            p = db.config.ROOT / extra
            if p.exists():
                z.write(p, extra)
    return buf.getvalue()


def copy_db(dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(db.db_path(), dest)
    return dest
