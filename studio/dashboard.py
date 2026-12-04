"""Dashboard central de Rulo: servidor HTTP local (stdlib) + API JSON sobre la misma base y el mismo pipeline.

    python -m studio dashboard            → http://127.0.0.1:8787

- Escucha sólo en 127.0.0.1 por defecto (sin login: es una herramienta local).
- Toda escritura (POST) exige el header `X-Studio-Client: dashboard` (bloquea formularios de otros sitios).
- Las acciones de producción NO duplican lógica: corren los mismos comandos `python -m studio …` en segundo plano
  (tabla `jobs`, con log), así se respetan todos los guardas del pipeline (aprobaciones, presupuesto, saldo).
- Gastar créditos exige confirmar el número exacto de créditos del plan cotizado en ese momento.
"""
from __future__ import annotations

import json
import mimetypes
import re
import subprocess
import sys
import threading
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from . import (backup, budget, config, db, editing, idea_gen, ideas, learning, library, review, specs, stats,
               workflow)

STATIC = config.ROOT / "dashboard"
_lock = threading.Lock()
_hf_cache: dict = {"at": 0, "data": None, "running": False}


class ApiError(Exception):
    def __init__(self, msg: str, code: int = 400):
        super().__init__(msg)
        self.code = code


def after_change() -> None:
    """Después de cada cambio: recalcular aprendizaje y respaldar (texto, va a git)."""
    try:
        learning.refresh()
    finally:
        backup.export_all()


# ───────────────────────── jobs (comandos del pipeline en segundo plano) ─────────────────────────
def run_job(kind: str, video_id: str | None, args: list[str]) -> int:
    cmd = [sys.executable, "-m", "studio", *args]
    with db.connect() as c:
        jid = c.execute("INSERT INTO jobs (kind, video_id, command, status, log, started_at) VALUES (?,?,?,?,?,?)",
                        (kind, video_id, " ".join(["python", "-m", "studio", *args]), "running", "", db.now())).lastrowid

    def work():
        try:
            p = subprocess.run(cmd, cwd=config.ROOT, capture_output=True, text=True, timeout=60 * 60)
            log, ok = (p.stdout + ("\n" + p.stderr if p.stderr else "")).strip(), p.returncode == 0
        except Exception as e:  # noqa: BLE001
            log, ok = f"{type(e).__name__}: {e}", False
        with db.connect() as c:
            c.execute("UPDATE jobs SET status=?, log=?, ended_at=? WHERE id=?",
                      ("done" if ok else "failed", log[-20000:], db.now(), jid))
        after_change()

    threading.Thread(target=work, daemon=True).start()
    return jid


def jobs(limit: int = 30) -> list[dict]:
    with db.connect() as c:
        return [dict(r) for r in c.execute("SELECT * FROM jobs ORDER BY id DESC LIMIT ?", (limit,))]


# ───────────────────────── producción ─────────────────────────
STAGES = [("guion", "Guion", ["idea", "selected", "script_pending"]),
          ("listo", "Guion aprobado", ["script_approved", "storyboard", "generation_pending", "needs_regen"]),
          ("generando", "Generación", ["generating", "generated", "qc"]),
          ("edicion", "Edición", ["editing"]),
          ("revision", "Revisión", ["ready_for_review"]),
          ("aprobado", "Aprobado", ["approved", "scheduled"]),
          ("publicado", "Publicado", ["published", "analyzed"]),
          ("archivado", "Archivado", ["archived"])]


def actions_for(status: str) -> list[str]:
    a = {"idea": ["prompts"], "selected": ["prompts"], "script_pending": ["approve_script", "prompts", "plan"],
         "script_approved": ["plan", "voice_plan", "edit"], "storyboard": ["plan", "voice_plan", "edit"],
         "generation_pending": ["plan", "voice_plan", "edit"], "needs_regen": ["plan", "voice_plan", "edit"],
         "generating": [], "generated": ["edit"], "qc": ["edit"], "editing": ["edit"],
         "ready_for_review": ["approve", "changes", "reject"], "approved": ["publish_prep", "published"],
         "scheduled": ["published"]}
    return a.get(status, [])


def pipeline() -> dict:
    states = config.workflow()["states"]
    with db.connect() as c:
        vids = [dict(r) for r in c.execute("SELECT * FROM videos ORDER BY id")]
        idea_by_vid = {r["video_id"]: dict(r) for r in c.execute("SELECT id, title, status, video_id FROM ideas "
                                                                 "WHERE video_id IS NOT NULL")}
        fb = {r[0]: r[1] for r in c.execute("SELECT video_id, COUNT(*) FROM video_feedback GROUP BY 1")}
    for v in vids:
        pdir = config.ROOT / (v.get("project_dir") or "")
        try:
            pdir = editing.project_dir(specs.load(v["id"])[0])
        except Exception:  # noqa: BLE001
            pass
        ex = review.latest_export(pdir, v["id"]) if pdir.exists() else None
        v.update(status_label=states.get(v["status"], v["status"]), actions=actions_for(v["status"]),
                 idea=idea_by_vid.get(v["id"]), feedback_count=fb.get(v["id"], 0),
                 latest_export=library.rel(ex) if ex else None,
                 stage=next((k for k, _, ss in STAGES if v["status"] in ss), "guion"))
    return {"stages": [{"key": k, "label": lab} for k, lab, _ in STAGES], "videos": vids,
            "tasks": ideas.tasks(), "jobs": jobs()}


def video_detail(vid: str) -> dict:
    spec, path = specs.load(vid)
    pdir = editing.project_dir(spec)
    with db.connect() as c:
        q = lambda sql: [dict(r) for r in c.execute(sql, (vid,))]  # noqa: E731
        hist = q("SELECT * FROM status_history WHERE video_id=? ORDER BY at DESC, id DESC")
        gens = q("SELECT id, scene_id, kind, provider, model, status, output_path, est_cost_usd, credits, error, at "
                 "FROM generations WHERE video_id=? ORDER BY at DESC")
        fb = q("SELECT * FROM video_feedback WHERE video_id=? ORDER BY at DESC")
        revs = q("SELECT * FROM reviews WHERE video_id=? ORDER BY at DESC")
        pubs = q("SELECT * FROM publications WHERE video_id=? ORDER BY at DESC")
        row = c.execute("SELECT * FROM videos WHERE id=?", (vid,)).fetchone()
    status = row["status"] if row else "idea"
    return {"id": vid, "title": spec["title"], "status": status,
            "status_label": config.workflow()["states"].get(status, status), "actions": actions_for(status),
            "spec_path": library.rel(path), "hook": spec.get("hook"), "caption": spec.get("caption"),
            "cta": spec.get("cta"), "duration_target": spec.get("duration_target"),
            "scenes": [{"id": s["id"], "duration": s["duration"], "vo": s.get("vo"), "action": s.get("action"),
                        "lipsync": bool(s.get("lipsync"))} for s in spec.get("scenes", [])],
            "history": hist, "generations": gens, "feedback": fb, "reviews": revs, "publications": pubs,
            "files": [x for x in library.videos() + library.images() if x["video_id"] == vid],
            "has_review_md": (pdir / "review" / "REVIEW.md").exists()}


def plan(vid: str, voice: bool = False) -> dict:
    from . import higgsfield  # noqa: PLC0415
    spec = specs.load(vid)[0]
    kinds = ("voice",) if voice else ("image", "video")
    p = higgsfield.plan_cli(spec, editing.project_dir(spec), None, kinds)
    for s in p["steps"]:
        s.pop("audio", None)
        s["params"] = {k: (str(v) if isinstance(v, Path) else v) for k, v in s["params"].items()}
    return p


def video_action(vid: str, body: dict) -> dict:
    act = body.get("action")
    row = db.get_video(vid)
    if not row:
        raise ApiError(f"{vid} no está en la base", 404)
    if act not in actions_for(row["status"]) and act not in ("plan", "voice_plan", "feedback"):
        raise ApiError(f"Acción «{act}» no disponible en estado {row['status']}")
    note = (body.get("note") or "").strip() or None
    if act == "approve_script":
        return {"status": workflow.advance(vid, "script_approved", "human", note or "aprobado desde el dashboard")}
    if act == "prompts":
        return {"job": run_job("prompts", vid, ["prompts", vid])}
    if act in ("plan", "voice_plan"):
        return {"plan": plan(vid, voice=act == "voice_plan")}
    if act in ("generate", "generate_voice"):
        raise ApiError("usar /api/videos/<id>/generate")
    if act == "edit":
        return {"job": run_job("edit", vid, ["edit", vid, "--qc"])}
    if act in ("approve", "changes", "reject"):
        dec = {"approve": "approved", "changes": "changes_requested", "reject": "rejected"}[act]
        spec = specs.load(vid)[0]
        export = review.latest_export(editing.project_dir(spec), vid)
        regen = [x.strip() for x in (body.get("regen") or "").split(",") if x.strip()] or None
        return {"status": review.decide(vid, dec, note, export, regen)}
    if act == "publish_prep":
        return {"job": run_job("publish-prep", vid, ["publish-prep", vid])}
    if act == "published":
        plat, url = body.get("platform"), (body.get("url") or "").strip()
        if plat not in config.platforms()["platforms"] or not re.match(r"https?://", url):
            raise ApiError("Plataforma y URL (https://…) obligatorias")
        return {"job": run_job("published", vid, ["published", vid, "--platform", plat, "--url", url])}
    raise ApiError(f"Acción desconocida: {act}")


GEN_OK = ("script_approved", "storyboard", "generation_pending", "generating", "needs_regen")  # = cmd_generate


def generate(vid: str, body: dict) -> dict:
    """GASTA CRÉDITOS. Sólo con la confirmación explícita del número de créditos del plan vigente."""
    voice = bool(body.get("voice"))
    row = db.get_video(vid)
    if not row or row["status"] not in GEN_OK:
        raise ApiError(f"Bloqueado: {vid} está en «{row['status'] if row else '—'}». Aprobá el guion primero.", 409)
    p = plan(vid, voice=voice)
    try:
        confirmed = float(body.get("confirm_credits"))
    except (TypeError, ValueError):
        raise ApiError("Falta confirmar los créditos del plan") from None
    if abs(confirmed - p["credits"]) > 1e-6:
        raise ApiError(f"El plan cambió: ahora cuesta {p['credits']:g} créditos (confirmaste {confirmed:g}). "
                       "Revisalo y confirmá de nuevo.", 409)
    args = ["generate", vid, "--approve"] + (["--voice-only"] if voice else [])
    return {"job": run_job("generate-voice" if voice else "generate", vid, args), "plan_credits": p["credits"]}


def add_feedback(body: dict) -> dict:
    vid = (body.get("video_id") or "").upper()
    aspect = body.get("aspect")
    if not db.get_video(vid):
        raise ApiError("Video desconocido")
    if aspect not in ideas.cfg()["feedback_aspects"]:
        raise ApiError("Aspecto desconocido")
    sent = int(body.get("sentiment", 0))
    if sent not in (-1, 0, 1):
        raise ApiError("sentiment debe ser -1, 0 o 1")
    comment = (body.get("comment") or "").strip() or None
    with db.connect() as c:
        fid = c.execute("INSERT INTO video_feedback (video_id, export_path, aspect, sentiment, comment, actor, at) "
                        "VALUES (?,?,?,?,?,?,?)", (vid, body.get("export_path"), aspect, sent, comment, "human",
                                                   db.now())).lastrowid
    return {"id": fid}


# ───────────────────────── sistema ─────────────────────────
def _refresh_hf():
    from . import hfcli  # noqa: PLC0415
    try:
        _hf_cache["data"] = hfcli.status()
    except Exception as e:  # noqa: BLE001
        _hf_cache["data"] = {"error": str(e)}
    _hf_cache["at"], _hf_cache["running"] = time.time(), False


def system(force: bool = False) -> dict:
    if (force or time.time() - _hf_cache["at"] > 300) and not _hf_cache["running"]:
        _hf_cache["running"] = True
        if _hf_cache["data"] is None or force:
            _refresh_hf()
        else:
            threading.Thread(target=_refresh_hf, daemon=True).start()
    bdir = backup.backup_dir()
    files = sorted(bdir.glob("*.jsonl")) if bdir.exists() else []
    return {
        "higgsfield": _hf_cache["data"], "higgsfield_checked_at": _hf_cache["at"],
        "claude_api": idea_gen.api_status(),
        "budget": {"spent_usd": budget.spent(), "limits": config.budget()["limits"],
                   "credit_usd": config.budget()["unit_costs"].get("higgsfield_credit_usd")},
        "generation_backend": config.settings()["generation"].get("backend"),
        "backup": {"dir": str(bdir.relative_to(config.ROOT)) if bdir.is_relative_to(config.ROOT) else str(bdir),
                   "files": len(files), "last": max((f.stat().st_mtime for f in files), default=None)},
        "db": str(db.db_path()),
        "integrations": [
            {"name": "Base de datos (SQLite) + respaldo JSONL", "state": "funcionando"},
            {"name": "Pipeline (sync, prompts, edit, qc, approve, publish-prep)", "state": "funcionando"},
            {"name": "Higgsfield CLI (cotizar / generar)", "state": "funcionando" if (_hf_cache["data"] or {}).get(
                "authenticated") else "requiere login (scripts/hf_login.sh)"},
            {"name": "Generar con créditos desde el dashboard", "state": "implementado · sin saldo para probar"
             if not (_hf_cache["data"] or {}).get("credits") else "disponible"},
            {"name": "Ideas con la API de Claude", "state": "disponible" if idea_gen.api_status()["available"]
             else "no configurada → cola para Claude Code"},
            {"name": "Higgsfield MCP (chat)", "state": "lo usa Claude en la conversación; el dashboard no lo llama"},
            {"name": "Publicación en redes", "state": "manual (no hay APIs de plataformas conectadas)"},
            {"name": "Métricas de redes", "state": "carga manual por CSV (metrics-import)"},
        ]}


# ───────────────────────── HTTP ─────────────────────────
class Handler(BaseHTTPRequestHandler):
    server_version = "RuloStudio/1.0"

    def log_message(self, fmt, *args):  # silencioso salvo errores
        if args and str(args[1]).startswith(("4", "5")):
            sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    # helpers
    def _json(self, data, code=200):
        body = json.dumps(data, ensure_ascii=False, default=str).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        if n > 1_000_000:
            raise ApiError("Pedido demasiado grande", 413)
        return json.loads(self.rfile.read(n) or b"{}") if n else {}

    def _file(self, p: Path, ctype: str | None = None, cache: bool = False):
        ctype = ctype or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        size = p.stat().st_size
        rng = self.headers.get("Range")
        start, end = 0, size - 1
        if rng and (m := re.match(r"bytes=(\d*)-(\d*)", rng)):
            if m.group(1):
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
            elif m.group(2):
                start = max(0, size - int(m.group(2)))
            end = min(end, size - 1)
            if start > end:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{size}")
                self.end_headers()
                return
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "max-age=3600" if cache else "no-cache")
        self.end_headers()
        with open(p, "rb") as f:
            f.seek(start)
            left = end - start + 1
            while left > 0:
                chunk = f.read(min(1 << 20, left))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    return
                left -= len(chunk)

    def _guard(self):
        if self.headers.get("X-Studio-Client") != "dashboard":
            raise ApiError("Falta el header X-Studio-Client", 403)

    def do_GET(self):  # noqa: N802
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        path = unquote(u.path)
        try:
            if path in ("/", "/index.html"):
                return self._file(STATIC / "index.html", "text/html; charset=utf-8")
            if path.startswith("/static/"):
                p = (STATIC / path[len("/static/"):]).resolve()
                if not p.is_relative_to(STATIC.resolve()) or not p.is_file():
                    raise ApiError("No encontrado", 404)
                return self._file(p)
            if path.startswith("/media/"):
                return self._file(library.safe_path(path[len("/media/"):]))
            if path.startswith("/thumb/"):
                return self._file(library.thumbnail(path[len("/thumb/"):]), "image/jpeg", cache=True)
            if path == "/api/export":
                data = backup.zip_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "application/zip")
                self.send_header("Content-Disposition", f'attachment; filename="rulo_studio_{db.now()[:10]}.zip"')
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            return self._json(self.api_get(path, q))
        except FileNotFoundError:
            return self._json({"error": "No encontrado"}, 404)
        except ApiError as e:
            return self._json({"error": str(e)}, e.code)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            return self._json({"error": f"{type(e).__name__}: {e}"}, 500)

    def api_get(self, path: str, q: dict):
        if path == "/api/summary":
            return {**stats.summary(), "activity": stats.activity(15)}
        if path == "/api/ideas":
            items = ideas.list_ideas(q.get("status"))
            counts = {s: 0 for s in ideas.STATUSES}
            for i in ideas.list_ideas():
                counts[i["status"]] += 1
            return {"ideas": items, "counts": counts, "categories": ideas.categories(),
                    "requests": ideas.requests_list()[:15], "api": idea_gen.api_status(),
                    "engagement": ideas.cfg()["engagement"]}
        if m := re.fullmatch(r"/api/ideas/(I\d+)", path):
            return {**ideas.get(m.group(1)), "decisions": ideas.decisions(m.group(1))}
        if path == "/api/learning":
            p = learning.out_dir() / "preferences.json"
            return json.loads(p.read_text(encoding="utf-8")) if p.exists() else learning.refresh()
        if path == "/api/library":
            return {"videos": library.videos(), "images": library.images(), "image_groups": library.IMAGE_GROUPS,
                    "video_stages": library.VIDEO_STAGES}
        if path == "/api/pipeline":
            return pipeline()
        if m := re.fullmatch(r"/api/videos/(V\d+)", path):
            return video_detail(m.group(1))
        if path == "/api/jobs":
            return {"jobs": jobs()}
        if m := re.fullmatch(r"/api/jobs/(\d+)", path):
            with db.connect() as c:
                r = c.execute("SELECT * FROM jobs WHERE id=?", (int(m.group(1)),)).fetchone()
            if not r:
                raise ApiError("No existe", 404)
            return dict(r)
        if path == "/api/feedback":
            with db.connect() as c:
                return {"feedback": [dict(r) for r in c.execute("SELECT * FROM video_feedback ORDER BY at DESC, id DESC")]}
        if path == "/api/history":
            return {"activity": stats.activity(int(q.get("limit", 120)))}
        if path == "/api/system":
            return system(force=q.get("refresh") == "1")
        if path == "/api/meta":
            return {"categories": ideas.categories(), "feedback_aspects": ideas.cfg()["feedback_aspects"],
                    "platforms": list(config.platforms()["platforms"]), "character": config.character_name()}
        raise ApiError("No encontrado", 404)

    def do_POST(self):  # noqa: N802
        path = unquote(urlparse(self.path).path)
        try:
            self._guard()
            body = self._body()
            with _lock:
                res = self.api_post(path, body)
            after_change()
            return self._json(res)
        except ideas.DuplicateIdea as e:
            return self._json({"error": str(e)}, 409)
        except (ApiError, ideas.IdeaError, workflow.TransitionError, PermissionError) as e:
            return self._json({"error": str(e)}, getattr(e, "code", 400))
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            return self._json({"error": f"{type(e).__name__}: {e}"}, 500)

    def api_post(self, path: str, body: dict):
        if path == "/api/ideas/generate":
            return idea_gen.request_ideas(body.get("topic"), body.get("count") or 5, body.get("category") or None)
        if path == "/api/ideas":
            return ideas.create(body, source="manual")
        if m := re.fullmatch(r"/api/ideas/(I\d+)/decision", path):
            return ideas.decide(m.group(1), body.get("status"), (body.get("reason") or "").strip() or None)
        if m := re.fullmatch(r"/api/ideas/(I\d+)/production", path):
            return ideas.start_production(m.group(1), (body.get("instructions") or "").strip() or None)
        if m := re.fullmatch(r"/api/ideas/(I\d+)", path):
            return ideas.update(m.group(1), body)
        if m := re.fullmatch(r"/api/videos/(V\d+)/action", path):
            return video_action(m.group(1), body)
        if m := re.fullmatch(r"/api/videos/(V\d+)/generate", path):
            return generate(m.group(1), body)
        if path == "/api/feedback":
            return add_feedback(body)
        if path == "/api/learning/refresh":
            return learning.refresh()
        if path == "/api/backup":
            return {"dir": str(backup.export_all())}
        if m := re.fullmatch(r"/api/tasks/(\d+)/cancel", path):
            with db.connect() as c:
                t = c.execute("SELECT idea_id FROM production_tasks WHERE id=? AND status='queued'",
                              (int(m.group(1)),)).fetchone()
                if not t:
                    raise ApiError("Sólo se cancelan tareas en cola")
                c.execute("UPDATE production_tasks SET status='cancelled', updated_at=? WHERE id=?",
                          (db.now(), int(m.group(1))))
                c.execute("UPDATE ideas SET production_status=NULL WHERE id=?", (t[0],))
            return {"ok": True}
        raise ApiError("No encontrado", 404)


def serve(host: str = "127.0.0.1", port: int = 8787) -> None:
    db.init()
    ideas.import_specs()
    after_change()
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"Dashboard de {config.character_name()} → http://{host}:{port}  (Ctrl+C para cortar)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
