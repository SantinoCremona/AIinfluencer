"""Tests del dashboard: ideas, aprendizaje, respaldo, biblioteca, estadísticas y API HTTP.

Todo corre sobre una base temporal (STUDIO_DB) y un analytics/ temporal: no toca datos reales.
Correr: python -m unittest discover -s tests -v
"""
import json
import os
import shutil
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from studio import backup, config, db, ideas, ideation, learning, library, specs, stats


def _idea(title, cat="humor", hook=None, **kw):
    return {"title": title, "category": cat, "hook": hook or f"Che, {title.lower()}", **kw}


def _sync():
    for spec, path in specs.load_all():
        db.upsert_video(spec, str(path.relative_to(config.ROOT)), ideation.score(spec.get("scores", {})))
    ideas.import_specs()


class Env(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.old = {k: os.environ.get(k) for k in ("STUDIO_DB", "STUDIO_ANALYTICS_DIR")}
        os.environ["STUDIO_DB"] = str(self.tmp / "db" / "t.db")
        os.environ["STUDIO_ANALYTICS_DIR"] = str(self.tmp / "analytics")
        (self.tmp / "db").mkdir()
        db.init()

    def tearDown(self):
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)


class TestIdeas(Env):
    def test_create_dedupe_and_states(self):
        a = ideas.create(_idea("El colectivo que nunca llega", "cotidianas"), source="manual")
        self.assertEqual(a["status"], "pending")
        with self.assertRaises(ideas.DuplicateIdea):
            ideas.create(_idea("El colectivo que nunca llega!", "cotidianas"), source="manual")
        with self.assertRaises(ideas.IdeaError):
            ideas.create({"title": "Sin hook", "category": "humor"})
        with self.assertRaises(ideas.IdeaError):
            ideas.create(_idea("Categoría rara", "astrologia"))
        # rechazo con motivo → sale de pendientes, queda en historial y se puede revertir
        ideas.decide(a["id"], "rejected", "poco gracioso")
        self.assertNotIn(a["id"], [i["id"] for i in ideas.list_ideas("pending")])
        self.assertEqual(ideas.get(a["id"])["decision_reason"], "poco gracioso")
        ideas.decide(a["id"], "pending")
        self.assertEqual([d["to_status"] for d in ideas.decisions(a["id"])], ["pending", "rejected"])

    def test_near_rejected_warning(self):
        r = ideas.create(_idea("Rulo arranca la dieta el lunes", "comida", "Arranco la dieta el lunes, posta",
                               concept="Promete comer sano y cae en la milanesa"))
        ideas.decide(r["id"], "rejected", "tema gastado")
        n = ideas.create(_idea("La dieta de Rulo empieza el lunes que viene", "comida",
                               "El lunes arranco la dieta, ahora sí", concept="Promete comer sano y cae en la pizza"))
        self.assertTrue(n["similar"] and n["similar"][0]["id"] == r["id"])

    def test_production_requires_approval(self):
        i = ideas.create(_idea("Primer día en la oficina", "trabajo"))
        with self.assertRaises(ideas.IdeaError):
            ideas.start_production(i["id"])
        ideas.decide(i["id"], "approved")
        t = ideas.start_production(i["id"], "menos de 20 s")
        with self.assertRaises(ideas.IdeaError):  # no duplica tareas abiertas
            ideas.start_production(i["id"])
        ideas.complete_task(t["task_id"], "V99", "spec escrito")
        got = ideas.get(i["id"])
        self.assertEqual((got["video_id"], got["production_status"]), ("V99", "in_production"))

    def test_import_specs_idempotent(self):
        self.assertTrue(ideas.import_specs())
        self.assertEqual(ideas.import_specs(), [])
        self.assertGreater(len(ideas.list_ideas()), 0)


class TestLearning(Env):
    def test_leanings_need_sample(self):
        dep = ["Volví al rugby", "El que pierde paga el pádel", "Fútbol cinco de los martes", "Corrí mi primera 10K"]
        moda = ["Outfit para el casamiento", "Zapatillas carísimas", "La campera vintage", "Gorra nueva del finde"]
        for t in dep:
            ideas.decide(ideas.create(_idea(t, "deportes"))["id"], "approved")
        for t in moda:
            ideas.decide(ideas.create(_idea(t, "moda"))["id"], "rejected", "no me cierra la ropa")
        one = ideas.create(_idea("Una sola de comida", "comida"))
        ideas.decide(one["id"], "rejected")
        p = learning.refresh()
        cats = {x["value"]: x["lean"] for x in p["dimensions"]["category"]["items"]}
        self.assertEqual(cats["deportes"], "te suele gustar")
        self.assertEqual(cats["moda"], "tendés a rechazar")
        self.assertEqual(cats["comida"], "pocos datos")  # 1 rechazo no prohíbe la categoría
        self.assertTrue((Path(os.environ["STUDIO_ANALYTICS_DIR"]) / "PREFERENCES.md").exists())


class TestBackup(Env):
    def test_export_and_restore(self):
        i = ideas.create(_idea("Idea para respaldar", "salidas"))
        ideas.decide(i["id"], "approved")
        backup.export_all()
        os.remove(os.environ["STUDIO_DB"])
        db.init()  # base vacía → se restaura sola desde el JSONL
        self.assertEqual(ideas.get(i["id"])["status"], "approved")
        self.assertTrue(ideas.decisions(i["id"]))
        self.assertGreater(len(backup.zip_bytes()), 100)


class TestLibraryStats(Env):
    def test_safe_path_blocks_non_media(self):
        for bad in (".env", "../etc/passwd", "studio/db.py", "database/studio.db", "config/settings.yaml"):
            with self.assertRaises(FileNotFoundError):
                library.safe_path(bad)

    def test_summary_shape(self):
        ideas.create(_idea("Idea de estadística", "opiniones"))
        s = stats.summary()
        for k in ("ideas_total", "ideas_pending", "videos_generated", "images_generated", "spent_usd"):
            self.assertIn(k, s["kpis"])
        self.assertGreaterEqual(s["kpis"]["ideas_pending"], 1)
        self.assertIsInstance(stats.activity(5), list)


class TestApi(Env):
    @classmethod
    def setUpClass(cls):
        from studio import dashboard  # noqa: PLC0415
        cls.dashboard = dashboard

    def setUp(self):
        super().setUp()
        from http.server import ThreadingHTTPServer  # noqa: PLC0415
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), self.dashboard.Handler)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.srv.server_address[1]}"

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        super().tearDown()

    def call(self, path, body=None, header=True):
        req = urllib.request.Request(self.base + path, method="POST" if body is not None else "GET")
        if body is not None:
            req.data = json.dumps(body).encode()
            req.add_header("Content-Type", "application/json")
            if header:
                req.add_header("X-Studio-Client", "dashboard")
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def test_gets(self):
        for p in ("/", "/static/app.js", "/api/summary", "/api/ideas", "/api/learning", "/api/library",
                  "/api/pipeline", "/api/history", "/api/meta", "/api/feedback", "/api/jobs"):
            self.assertEqual(self.call(p)[0], 200, p)
        self.assertEqual(self.call("/media/.env")[0], 404)
        self.assertEqual(self.call("/static/../studio/db.py")[0], 404)

    def test_post_guard_and_flow(self):
        self.assertEqual(self.call("/api/ideas", _idea("Sin header", "humor"), header=False)[0], 403)
        code, raw = self.call("/api/ideas", _idea("La previa del sábado", "salidas"))
        self.assertEqual(code, 200)
        iid = json.loads(raw)["id"]
        self.assertEqual(self.call("/api/ideas", _idea("La previa del sábado", "salidas"))[0], 409)
        self.assertEqual(self.call(f"/api/ideas/{iid}/production", {})[0], 400)  # no aprobada
        self.assertEqual(self.call(f"/api/ideas/{iid}/decision", {"status": "approved"})[0], 200)
        code, raw = self.call(f"/api/ideas/{iid}/production", {"instructions": "corto"})
        self.assertEqual(code, 200)
        tid = json.loads(raw)["task_id"]
        self.assertEqual(self.call(f"/api/tasks/{tid}/cancel", {})[0], 200)
        # pedido de ideas: sin API de Claude queda en cola (o se resuelve si la hay)
        code, raw = self.call("/api/ideas/generate", {"topic": "facultad", "count": 2})
        if code == 200 and json.loads(raw).get("queued"):
            self.assertEqual(ideas.requests_list("queued")[0]["topic"], "facultad")

    def test_generate_needs_approved_script_and_confirmation(self):
        _sync()
        vid = next(v["id"] for v in json.loads(self.call("/api/pipeline")[1])["videos"]
                   if v["status"] not in self.dashboard.GEN_OK)
        code, raw = self.call(f"/api/videos/{vid}/generate", {"confirm_credits": 0})
        self.assertEqual(code, 409)
        self.assertIn("Aprobá el guion", json.loads(raw)["error"])
        with db.connect() as c:
            c.execute("UPDATE videos SET status='script_approved' WHERE id=?", (vid,))
        code, raw = self.call(f"/api/videos/{vid}/generate", {})  # sin confirmar créditos
        self.assertIn(code, (400, 500))

    def test_feedback(self):
        _sync()
        code, _ = self.call("/api/feedback", {"video_id": "V00", "aspect": "voz", "sentiment": 1, "comment": "ok"})
        self.assertEqual(code, 200)
        self.assertEqual(self.call("/api/feedback", {"video_id": "V00", "aspect": "nada", "sentiment": 1})[0], 400)
        fb = json.loads(self.call("/api/feedback")[1])["feedback"]
        self.assertEqual(fb[0]["aspect"], "voz")


if __name__ == "__main__":
    unittest.main()
