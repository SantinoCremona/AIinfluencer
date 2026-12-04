"""Tests del pipeline. Correr: python -m unittest discover -s tests -v"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from studio import budget, db, higgsfield, ideation, prompts, specs, subtitles, voice, workflow


class TempDB(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.p = mock.patch.object(db, "db_path", return_value=Path(self.tmp.name) / "t.db")
        self.p.start()
        db.init()

    def tearDown(self):
        self.p.stop()
        self.tmp.cleanup()


class TestSpecs(unittest.TestCase):
    def test_all_specs_valid(self):
        for spec, path in specs.load_all():
            self.assertEqual(specs.validate(spec), [], path.name)

    def test_launch_batch_distribution(self):
        roles = [s["launch_role"] for s, _ in specs.load_all()]
        expected = {"presentacion_indirecta": 3, "lifestyle": 3, "moda": 2, "deportes": 2, "humor": 2,
                    "opinion": 1, "experiencia": 1, "comentarios": 1}
        self.assertEqual({k: roles.count(k) for k in expected}, expected)

    def test_species_rule(self):
        spec, _ = specs.load("V08")
        bad = {**spec, "scenes": [{**spec["scenes"][0], "vo": "Soy un perro, guau"}] + spec["scenes"][1:]}
        self.assertTrue(any("especie" in e for e in specs.validate(bad)))

    def test_clean_vo(self):
        self.assertEqual(specs.clean_vo("Bueno, cuestión... [pausa] hola [suspiro]"), "Bueno, cuestión... hola")


class TestIdeation(unittest.TestCase):
    def test_score_bounds(self):
        self.assertEqual(ideation.score({k: 10 for k in ideation.WEIGHTS}), 100.0)
        self.assertEqual(ideation.score({}), 0.0)
        self.assertEqual(sum(ideation.WEIGHTS.values()), 100)

    def test_week_mix(self):
        week = ideation.plan_week([s for s, _ in specs.load_all()], n=5)
        pillars = [s["pillar"] for s in week]
        self.assertEqual(len(week), 5)
        self.assertGreaterEqual(len(set(pillars)), 3)
        self.assertTrue(all(a != b for a, b in zip(pillars, pillars[1:])))


class TestPrompts(unittest.TestCase):
    def test_identity_block_in_every_visible_scene(self):
        spec, _ = specs.load("V08")
        for i, s in enumerate(spec["scenes"]):
            p = prompts.scene_prompts(spec, i)
            self.assertIn("9:16", p["image"])
            self.assertIn("human hands", p["negative"])
            if "not visible" not in s["expression"]:
                self.assertIn("afro", p["image"])
                self.assertIn("sunglasses", p["image"])

    def test_continuity_previous_scene(self):
        spec, _ = specs.load("V08")
        self.assertIn("same location", prompts.continuity_line(spec, 1))

    def test_package_has_21_points(self):
        spec, _ = specs.load("V08")
        md = prompts.package_markdown(spec)
        for marker in ["1. Nombre", "6. Guion", "12. Prompts Higgsfield", "13. Prompt de audio", "14. Subtítulos",
                       "15. Caption", "17. Hashtags", "18. Portada", "19. Requisitos", "21. Prioridad"]:
            self.assertIn(marker, md)


class TestSubtitles(unittest.TestCase):
    def test_emphasis_multiword_and_accents(self):
        ch = subtitles.chunk_line("La planilla... no la abrí más.", ["no la abri"])
        flat = [(w, h) for c in ch for w, h in c]
        self.assertEqual([w for w, h in flat if h], ["no", "la", "abrí"])

    def test_chunks_max_words(self):
        for c in subtitles.chunk_line("uno dos tres cuatro cinco seis siete ocho nueve", [], max_words=4):
            self.assertLessEqual(len(c), 5)

    def test_ass_color_bgr(self):
        self.assertEqual(subtitles._ass_color("#F2C14E"), "&H004EC1F2")

    def test_events_timing_within_line(self):
        ev = subtitles.build_events([{"start": 1.0, "end": 3.0, "text": "uno dos tres cuatro cinco seis",
                                      "emphasis": [], "scene_start": 0, "scene_end": 4}])
        self.assertTrue(ev[0].startswith("Dialogue: 0,0:00:01.00"))
        self.assertIn("0:00:03.00", ev[-1])


class TestVoice(unittest.TestCase):
    def test_estimate_includes_pauses(self):
        self.assertGreater(voice.estimate_duration("hola che [pausa]"), voice.estimate_duration("hola che"))

    def test_tts_text(self):
        self.assertEqual(voice.to_tts_text("Bueno [pausa] dale [risa nasal]"), "Bueno ... dale")


class TestWorkflowAndBudget(TempDB):
    def test_human_only_transition(self):
        spec, path = specs.load("V08")
        db.upsert_video(spec, str(path), 80)
        workflow.advance("V08", "selected")
        workflow.advance("V08", "script_pending")
        with self.assertRaises(workflow.TransitionError):
            workflow.advance("V08", "script_approved", actor="system")
        self.assertEqual(workflow.advance("V08", "script_approved", actor="human"), "script_approved")

    def test_invalid_transition(self):
        spec, path = specs.load("V08")
        db.upsert_video(spec, str(path), 80)
        with self.assertRaises(workflow.TransitionError):
            workflow.advance("V08", "published", actor="human")

    def test_unknown_costs_flagged(self):
        issues = budget.check_limits("V08", None)
        self.assertTrue(any("desconocido" in i for i in issues))

    def test_over_budget_flagged(self):
        self.assertTrue(any("video" in i for i in budget.check_limits("V08", 10_000)))

    def test_generate_dry_run_never_calls_api(self):
        spec, _ = specs.load("V08")
        with mock.patch.object(higgsfield, "_client", side_effect=AssertionError("no debe llamarse")):
            res = higgsfield.generate(spec, Path(self.tmp.name), approve=False)
        self.assertFalse(res["executed"])

    def test_approved_generation_blocked_without_video_model(self):
        spec, _ = specs.load("V08")
        with self.assertRaises(higgsfield.GenerationBlocked):
            higgsfield.generate(spec, Path(self.tmp.name), approve=True)


class TestHiggsfieldParsing(unittest.TestCase):
    def test_find_urls(self):
        res = {"images": [{"url": "https://x/a.png"}], "video": {"url": "https://x/b.mp4?sig=1"}}
        self.assertEqual(higgsfield.find_urls(res, higgsfield.VIDEO_EXT), ["https://x/b.mp4?sig=1"])
        self.assertEqual(higgsfield.find_urls(res, higgsfield.IMAGE_EXT), ["https://x/a.png"])


if __name__ == "__main__":
    unittest.main()


class TestLingo(unittest.TestCase):
    """Identidad lingüística rioplatense (character/data/voice.yaml)."""

    def setUp(self):
        from studio import lingo
        self.lingo = lingo

    def _levels(self, text):
        return [lvl for lvl, _ in self.lingo.check_text(text, "t")]

    def test_rioplatense_ok(self):
        for t in ["Pará, pará... ¿me estás diciendo en serio?", "Flaco, cobré hace tres días y no tengo un peso.",
                  "Mirá, te voy a ser sincero: no tengo ni idea.", "Abro la app del banco con un ojo cerrado."]:
            self.assertEqual(self._levels(t), [], t)

    def test_foreign_spanish_is_error(self):
        for t in ["Oye, ¿tú qué piensas?", "¿Tienes plata?", "Vosotros sois geniales", "Qué guay el coche",
                  "Está bien chido, güey", "Qué chévere, parce", "Descubre mi rutina"]:
            self.assertIn("error", self._levels(t), t)

    def test_neutral_word_warns(self):
        self.assertEqual(self._levels("No tengo dinero"), ["aviso"])

    def test_marker_overuse_warns(self):
        spec, _ = specs.load("V08")
        s0 = {**spec["scenes"][0], "vo": "Boludo, amigo, te juro, posta, una locura."}
        msgs = [m for _, m in self.lingo.check({**spec, "scenes": [s0] + spec["scenes"][1:]})]
        self.assertTrue(any("marcadores fuertes" in m for m in msgs))
        self.assertTrue(any("vocativos" in m for m in msgs))

    def test_para_para_counts_once(self):
        self.assertEqual(self.lingo.markers_in("Pará, pará. ¿Qué pasó?")["pará"], 1)

    def test_tuteo_blocks_spec_validation(self):
        spec, _ = specs.load("V08")
        bad = {**spec, "scenes": [{**spec["scenes"][0], "vo": "Oye, ¿tú viste esto?"}] + spec["scenes"][1:]}
        self.assertTrue(any("tuteo" in e for e in specs.validate(bad)))

    def test_launch_batch_has_no_lingo_warnings(self):
        all_specs = [s for s, _ in specs.load_all()]
        for s in all_specs:
            self.assertEqual(self.lingo.check(s), [], s["id"])
        self.assertEqual(self.lingo.batch_check(all_specs), [])


class TestHiggsfieldCLI(unittest.TestCase):
    """Backend CLI: sin red ni gasto (hfcli mockeado)."""

    def test_to_flags(self):
        from studio import hfcli
        f = hfcli.to_flags({"aspect_ratio": "9:16", "image_references": ["a", "b"], "character_images": ["c"],
                            "generate_audio": False, "start_image": "k", "skip": None})
        self.assertEqual(f, ["--aspect_ratio", "9:16", "--image-references", "a", "--image-references", "b",
                             "--character_images", '["c"]', "--generate_audio", "false", "--start-image", "k"])

    def test_references_are_approved_ids(self):
        ids = higgsfield.reference_job_ids()
        self.assertEqual(ids[0], "191e3ae6-8765-47c7-87ec-fc234c0eb699")
        self.assertEqual(len(ids), 4)

    def _plan(self, vid, kinds=("image", "video")):
        from studio import hfcli
        spec, _ = specs.load(vid)
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(hfcli, "cost", return_value=5.0) as cost, \
                mock.patch.object(hfcli, "create") as create, \
                mock.patch.object(hfcli, "status", return_value={"credits": 0.0}), \
                mock.patch.object(higgsfield.budget, "check_limits", return_value=[]):
            p = higgsfield.plan_cli(spec, Path(d), kinds=kinds)
            with self.assertRaises(higgsfield.GenerationBlocked):   # sin voz / sin saldo: no crea nada
                higgsfield.generate_cli(spec, Path(d), kinds=kinds)
            self.assertFalse(create.called)
            return spec, p, cost

    def test_plan_cli_quotes_without_spending(self):
        spec, p, cost = self._plan("V13")   # escenas con y sin lip-sync, sin keyframe previo
        lip = [s for s in spec["scenes"] if s.get("lipsync")]
        self.assertEqual(p["missing_voice"], [s["id"] for s in lip])
        img = next(r for r in p["steps"] if r["kind"] == "image")
        self.assertIn("<<<6c99d118", img["params"]["prompt"])
        talking = [r for r in p["steps"] if r["kind"] == "talking"]
        self.assertTrue(talking and all(r["model"] == "seedance_2_5" for r in talking))   # línea aprobada V00
        self.assertTrue(all(r["params"]["generate_audio"] and r["params"]["mode"] == "omni_reference" for r in talking))

    def test_v00_reuses_approved_keyframe(self):
        spec, p, cost = self._plan("V00")
        self.assertFalse([r for r in p["steps"] if r["kind"] == "image"])
        self.assertTrue(all(r["params"]["start_image"] == "885bb1a3-09d5-492f-8c4f-1eb41ccfade0" for r in p["steps"]))

    def test_voice_line(self):
        spec, p, _ = self._plan("V00", kinds=("voice",))
        self.assertEqual([r["kind"] for r in p["steps"]], ["voice"])
        prm = p["steps"][0]["params"]
        self.assertEqual(prm["audio_references"], ["ebb82822-5c88-4d93-b97b-be4aceeb2702"])
        self.assertIn("'chau' corto", prm["prompt"])
        self.assertIn("Así que nada, voy a ir", prm["prompt"])
        lp = higgsfield.lipsync_prompt(spec, spec["scenes"][1])
        self.assertIn("starting immediately with the word 'Porque'", lp)
        self.assertIn("lavalier microphone", lp)
        with self.assertRaises(higgsfield.GenerationBlocked):      # voz y video nunca juntos
            higgsfield.generate_cli(spec, Path("."), kinds=("voice", "video"))
