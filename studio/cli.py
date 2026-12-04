"""CLI de Creator Studio.  Uso: python -m studio <comando> [...]   (python -m studio -h para ver todo)"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from . import (analytics, budget, config, db, editing, higgsfield, ideation, lingo, prompts, qc, review, specs,
               workflow)


def _spec(vid: str) -> dict:
    return specs.load(vid.upper())[0]


def cmd_sync(_a) -> None:
    db.init()
    bad = 0
    for spec, path in specs.load_all():
        errs = specs.validate(spec)
        if errs:
            bad += 1
            print(f"✗ {spec.get('id')}: " + " | ".join(errs))
        db.upsert_video(spec, str(path.relative_to(config.ROOT)), ideation.score(spec.get("scores", {})))
    print(f"Sincronizados {len(specs.spec_files())} specs ({bad} con errores) → {config.path('db').relative_to(config.ROOT)}")
    from . import backup, ideas  # noqa: PLC0415
    added = ideas.import_specs()
    if added:
        print(f"Ideas nuevas desde specs: {', '.join(added)}")
    backup.export_all()


def cmd_list(a) -> None:
    db.init()
    q = "SELECT * FROM videos" + (" WHERE status=?" if a.status else "") + " ORDER BY score DESC"
    with db.connect() as c:
        rows = c.execute(q, (a.status,) if a.status else ()).fetchall()
    print(f"{'ID':4} {'score':>5}  {'estado':18} {'pilar':12} {'formato':14} título")
    for r in rows:
        print(f"{r['id']:4} {r['score']:5.1f}  {r['status']:18} {r['pillar']:12} {r['format']:14} {r['title']}")


def cmd_plan_week(a) -> None:
    week = ideation.plan_week([s for s, _ in specs.load_all()], n=a.n)
    days = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    for d, s in zip(days, week):
        print(f"{d:10} {s['id']}  {ideation.score(s['scores']):5.1f}  {s['pillar']:12} {s['title']}")


def cmd_variants(_a) -> None:
    for k, p in prompts.variant_prompts().items():
        print(f"\n=== Variante {k} ===\n{p}\n--- negativo ---\n{config.identity()['negative']}")


def cmd_prompts(a) -> None:
    ids = [s["id"] for s, _ in specs.load_all()] if a.video_id == "all" else [a.video_id.upper()]
    db.init()
    for vid in ids:
        spec = _spec(vid)
        errs = specs.validate(spec)
        if errs:
            print(f"✗ {vid}: " + " | ".join(errs))
            continue
        out = prompts.write_package(spec)
        pdir = editing.project_dir(spec)
        (pdir / "storyboard").mkdir(exist_ok=True)
        (pdir / "storyboard" / "storyboard.md").write_text(prompts.storyboard_table(spec) + "\n", encoding="utf-8")
        (pdir / "script.md").write_text(f"# {spec['title']}\n\n" + prompts.full_script(spec), encoding="utf-8")
        _version_spec(spec, pdir)
        if db.get_video(vid):
            workflow.advance_path(vid, ["selected", "script_pending"], note="paquete de prompts generado")
        print(f"✓ {vid} → {out.relative_to(config.ROOT)}")


def _version_spec(spec: dict, pdir: Path) -> None:
    """Guarda copia versionada del spec en el proyecto (nunca sobreescribe versiones anteriores)."""
    src = specs.load(spec["id"])[1].read_text(encoding="utf-8")
    vdir = pdir / "spec_versions"
    vdir.mkdir(exist_ok=True)
    existing = sorted(vdir.glob("spec_v*.yaml"), key=lambda p: int(p.stem.split("_v")[1]))
    if existing and existing[-1].read_text(encoding="utf-8") == src:
        return
    (vdir / f"spec_v{len(existing) + 1}.yaml").write_text(src, encoding="utf-8")


def cmd_approve_script(a) -> None:
    print(workflow.advance(a.video_id.upper(), "script_approved", "human", a.note))


def cmd_generate(a) -> None:
    spec = _spec(a.video_id)
    pdir = editing.project_dir(spec)
    scenes = a.scenes.split(",") if a.scenes else None
    kinds = ("voice",) if a.voice_only else ("image",) if a.images_only else ("image", "video")
    use_cli = (a.backend or config.settings()["generation"].get("backend", "sdk")) == "cli"
    if use_cli:
        p = higgsfield.plan_cli(spec, pdir, scenes, kinds)
        print(higgsfield.format_plan_cli(p))
    else:
        p = higgsfield.plan(spec, scenes, kinds)
        print(higgsfield.format_plan(p))
    if not a.approve:
        if not use_cli:
            higgsfield.generate(spec, pdir, scenes, approve=False, kinds=kinds)
        print("\nDRY-RUN: nada se envió ni se gastó. Para ejecutar: agregar --approve (después de revisar el plan).")
        return
    row = db.get_video(spec["id"])
    if row and row["status"] not in ("script_approved", "storyboard", "generation_pending", "generating", "needs_regen"):
        sys.exit(f"Bloqueado: {spec['id']} está en '{row['status']}'. Aprobá el guion primero (approve-script).")
    workflow.advance_path(spec["id"], ["storyboard", "generation_pending", "generating"])
    try:
        res = (higgsfield.generate_cli(spec, pdir, scenes, kinds) if use_cli
               else higgsfield.generate(spec, pdir, scenes, approve=True, kinds=kinds))
    except higgsfield.GenerationBlocked as e:
        sys.exit(f"BLOQUEADO: {e}")
    workflow.advance_path(spec["id"], ["generated"])
    print(json.dumps(res["outputs"], indent=2))


def cmd_edit(a) -> None:
    spec = _spec(a.video_id)
    res = editing.assemble(spec, voice_provider=a.voice, music=Path(a.music) if a.music else None)
    rel = lambda p: p.relative_to(config.ROOT)  # noqa: E731
    kind = "ANIMATIC (sin material generado)" if res["edl"]["animatic"] else "corte con material generado"
    print(f"✓ Export: {rel(res['export'])}  [{kind}, {res['edl']['duration']:.1f}s]")
    print(f"  Portada: {rel(res['cover'])}\n  Subtítulos: {rel(res['subtitles'])}")
    if res["edl"]["placeholder_audio"]:
        print("  ⚠ Voz placeholder (silencio con timing estimado). Falta la voz real aprobada.")
    if not res["edl"]["animatic"] and db.get_video(spec["id"]):
        workflow.advance_path(spec["id"], ["qc", "editing"])
    if a.qc:
        _run_qc(spec, res["export"], res["edl"])


def _run_qc(spec: dict, export: Path, edl: dict | None) -> bool:
    results = qc.technical(spec, export, edl)
    md = qc.report_md(spec, export, results)
    pdir = editing.project_dir(spec)
    (pdir / "qc").mkdir(exist_ok=True)
    out = pdir / "qc" / f"{export.stem}_qc.md"
    out.write_text(md, encoding="utf-8")
    for r in results:
        print(f"  {'✓' if r['ok'] else ('✗' if r['level'] == 'error' else '!')} {r['check']}: {r['detail']}")
    rv = review.write_review(spec, pdir, export, md)
    print(f"  QC → {out.relative_to(config.ROOT)}\n  Revisión → {rv.relative_to(config.ROOT)}")
    ok = qc.passed(results)
    if ok and edl and not edl.get("animatic") and not edl.get("placeholder_audio") and db.get_video(spec["id"]):
        workflow.advance_path(spec["id"], ["qc", "editing", "ready_for_review"])
    return ok


def cmd_qc(a) -> None:
    spec = _spec(a.video_id)
    pdir = editing.project_dir(spec)
    export = Path(a.file).resolve() if a.file else review.latest_export(pdir, spec["id"])
    if not export:
        sys.exit("No hay exports. Corré `edit` primero.")
    v = export.stem.split("_v")[-1]
    edl_p = pdir / "edit" / f"edl_v{v}.json"
    _run_qc(spec, export, json.loads(edl_p.read_text()) if edl_p.exists() else None)


def _decide(a, decision: str) -> None:
    spec = _spec(a.video_id)
    export = review.latest_export(editing.project_dir(spec), spec["id"])
    regen = a.regen.split(",") if getattr(a, "regen", None) else None
    print(review.decide(spec["id"], decision, a.note, export, regen))


def cmd_publish_prep(a) -> None:
    spec = _spec(a.video_id)
    try:
        for p in review.prepare_publication(spec, editing.project_dir(spec), a.when):
            print(f"✓ {p.relative_to(config.ROOT)}")
    except PermissionError as e:
        sys.exit(str(e))
    print("Paquetes listos para publicación MANUAL. Ninguna API de plataforma está conectada.")


def cmd_published(a) -> None:
    vid = a.video_id.upper()
    with db.connect() as c:
        c.execute("UPDATE publications SET status='published', published_at=?, url=? WHERE video_id=? AND platform=?",
                  (db.now(), a.url, vid, a.platform))
    status = db.get_video(vid)["status"]
    if status == "approved":
        workflow.advance(vid, "scheduled", "human", "publicado manualmente")
        status = "scheduled"
    if status == "scheduled":
        workflow.advance(vid, "published", "human", f"{a.platform}: {a.url}")
    print(f"Registrado {vid} en {a.platform}. Actualizá character/continuity.md con los hechos que quedaron canon.")


def cmd_advance(a) -> None:
    print(workflow.advance(a.video_id.upper(), a.status, a.by, a.note))


def cmd_metrics_import(a) -> None:
    db.init()
    print(f"Importadas {analytics.import_csv(Path(a.csv))} filas.")


def cmd_report(_a) -> None:
    db.init()
    p = analytics.write_report()
    print(p.read_text(encoding="utf-8"))
    print(f"→ {p.relative_to(config.ROOT)}")


def cmd_budget(_a) -> None:
    db.init()
    print(budget.report())


def cmd_continuity_check(a) -> None:
    spec = _spec(a.video_id)
    cont = (config.ROOT / "character/continuity.md").read_text(encoding="utf-8")
    keys = {spec.get("running_joke") or "", *(s["outfit"] for s in spec["scenes"]), *(s["location"] for s in spec["scenes"])}
    hits = [ln for ln in cont.splitlines() if ln.startswith("|") and any(k and k in ln for k in keys)]
    print(f"Hechos/registros relacionados con {spec['id']} ({', '.join(sorted(k for k in keys if k))}):")
    print("\n".join(hits) or "  (ninguno registrado)")


def cmd_rename_check(_a) -> None:
    name = config.character_name()
    pat = re.compile(rf"\b{re.escape(name)}\b|{re.escape(name.lower())}opina")
    for f in sorted([*config.ROOT.glob("content/videos/*.yaml"), *config.ROOT.glob("strategy/*.md"),
                     *config.ROOT.glob("character/*.md")]):
        for i, ln in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if pat.search(ln):
                print(f"{f.relative_to(config.ROOT)}:{i}: {ln.strip()[:110]}")


def cmd_approve_voice(a) -> None:
    """HUMANO: aprueba una toma de voz → audio/voice/Sx.wav (la anterior se guarda, nunca se pisa)."""
    import shutil
    spec = _spec(a.video_id)
    vdir = editing.project_dir(spec) / "audio" / "voice"
    cand = vdir / "candidates"
    parts = sorted(cand.glob(f"S*_take{a.take}.wav"))
    if a.scenes:
        parts = [x for x in parts if x.name.split("_")[0] in a.scenes.split(",")]
    if not parts:
        sys.exit(f"No hay toma {a.take} en {cand.relative_to(config.ROOT)}")
    for src in parts:
        dst = vdir / f"{src.name.split('_')[0]}.wav"
        if dst.exists():
            n = len(list(cand.glob(f"{dst.stem}_replaced*.wav"))) + 1
            shutil.move(dst, cand / f"{dst.stem}_replaced{n}.wav")
        shutil.copy2(src, dst)
        print(f"✓ {dst.relative_to(config.ROOT)} ← {src.name}")
    print("Voz aprobada. Siguiente: python -m studio generate", spec["id"], "(plan de lip-sync)")


def cmd_dashboard(a) -> None:
    from . import dashboard
    dashboard.serve(a.host, a.port)


def _after_change() -> None:
    from . import backup, learning
    learning.refresh()
    backup.export_all()


def cmd_ideas(a) -> None:
    from . import ideas
    db.init()
    for i in ideas.list_ideas(a.status):
        flag = " ⚠parecida a rechazada" if i["similar"] else ""
        print(f"{i['id']} [{i['status']:8}] {i['category_label']:22} {i['title']}"
              + (f"  → {i['video_id']}" if i["video_id"] else "") + flag)


def cmd_idea_requests(a) -> None:
    """Para Claude Code: pedidos de ideas en cola + todo el contexto para resolverlos."""
    from . import idea_gen, ideas
    db.init()
    reqs = ideas.requests_list("queued")
    if not reqs:
        print("No hay pedidos de ideas en cola.")
        return
    for r in reqs:
        ctx = idea_gen.context(r["topic"], r["category"], r["count"])
        print(f"═══ Pedido #{r['id']} · {r['count']} ideas · tema: {r['topic'] or 'libre'} · "
              f"categoría: {r['category'] or 'cualquiera'} · {r['created_at']}")
        if a.full:
            print(ctx["system"])
        print(idea_gen.prompt_text(ctx))
    print("\nFormato: JSON con {\"ideas\": [{title, description, category, concept, hook, script, duration_s, "
          "engagement, theme, tone, format, humor_type}]}\nAlta: python -m studio idea-add ideas.json --request <N>")


def cmd_idea_add(a) -> None:
    from . import idea_gen
    db.init()
    data = json.loads(Path(a.file).read_text(encoding="utf-8"))
    res = idea_gen.fulfill(a.request, data["ideas"] if isinstance(data, dict) else data, a.source)
    print(f"✓ Creadas: {', '.join(res['created']) or '—'}")
    for s in res["skipped"]:
        print(f"  ✗ {s}")
    _after_change()


def cmd_idea_decide(a) -> None:
    from . import ideas
    db.init()
    i = ideas.decide(a.idea_id.upper(), a.status, a.reason, actor=a.by)
    print(f"{i['id']} → {i['status']}")
    _after_change()


def cmd_tasks(a) -> None:
    from . import ideas
    db.init()
    for t in ideas.tasks(a.status):
        print(f"#{t['id']} [{t['status']:9}] {t['kind']} · idea {t['idea_id']} «{t['idea_title']}»"
              + (f" → {t['video_id']}" if t["video_id"] else "") + (f"\n     instrucciones: {t['instructions']}"
                                                                    if t["instructions"] else ""))


def cmd_task_done(a) -> None:
    from . import ideas
    db.init()
    vid = a.video.upper() if a.video else None
    if vid and not db.get_video(vid):
        sys.exit(f"{vid} no está en la base: escribí el spec y corré `python -m studio sync` primero")
    t = ideas.complete_task(a.task_id, vid, a.note)
    if vid and t.get("idea_id"):
        with db.connect() as c:   # el spec recién creado no debe duplicarse como idea nueva
            c.execute("DELETE FROM ideas WHERE video_id=? AND source='spec' AND id != ?", (vid, t["idea_id"]))
    print(f"✓ Tarea #{a.task_id} terminada" + (f" → {vid}" if vid else ""))
    _after_change()


def cmd_learn(a) -> None:
    from . import learning
    db.init()
    p = learning.refresh()
    print(learning.brief(p))
    print("\n→ analytics/PREFERENCES.md · analytics/preferences.json")


def cmd_feedback(a) -> None:
    from . import dashboard
    db.init()
    sent = {"+": 1, "-": -1, "=": 0}[a.sentiment]
    dashboard.add_feedback({"video_id": a.video_id, "aspect": a.aspect, "sentiment": sent, "comment": a.comment})
    print("✓ Feedback registrado")
    _after_change()


def cmd_backup(a) -> None:
    from . import backup
    db.init()
    print(f"✓ Respaldo JSONL → {backup.export_all().relative_to(config.ROOT)}")
    if a.zip:
        out = Path(a.zip)
        out.write_bytes(backup.zip_bytes())
        print(f"✓ Exportación completa → {out}")


def cmd_hf_status(a) -> None:
    from . import hfcli
    st = hfcli.status()
    ok = lambda b: "✓" if b else "✗"  # noqa: E731
    print(f"{ok(st['cli'])} CLI higgsfield instalado")
    print(f"{ok(st['authenticated'])} sesión iniciada" + (f"  ({st['error']})" if st["error"] else ""))
    print(f"  workspace: {st['workspace'] or '—'}")
    print(f"  plan: {st['plan'] or '—'} · créditos: {st['credits'] if st['credits'] is not None else '—'}")
    print(f"  backend configurado: {config.settings()['generation'].get('backend', 'sdk')}")
    print(f"  referencias aprobadas: {', '.join(higgsfield.reference_job_ids())}")
    if not st["authenticated"]:
        print("→ Login: bash scripts/hf_login.sh  (ver docs/higgsfield_cli.md)")


def cmd_voice_check(a) -> None:
    if a.text:
        res = lingo.check_text(a.text, "texto")
        print("\n".join(f"[{l}] {m}" for l, m in res) or "✓ rioplatense, sin problemas")
        print("Marcadores: " + (", ".join(lingo.markers_in(a.text)) or "—"))
        return
    todos = [s for s, _ in specs.load_all()]
    sel = todos if a.video_id in (None, "all") else [_spec(a.video_id)]
    print(lingo.report(sel))


def cmd_status(a) -> None:
    vid = a.video_id.upper()
    row = db.get_video(vid)
    if not row:
        sys.exit("No existe. Corré sync.")
    print(f"{vid} — {row['title']} — estado: {row['status']} ({config.workflow()['states'][row['status']]})")
    with db.connect() as c:
        for h in c.execute("SELECT * FROM status_history WHERE video_id=? ORDER BY id", (vid,)):
            print(f"  {h['at']}  {h['from_status'] or '∅'} → {h['to_status']}  [{h['actor']}] {h['note'] or ''}")
        g = c.execute("SELECT status, COUNT(*) n FROM generations WHERE video_id=? GROUP BY status", (vid,)).fetchall()
    if g:
        print("  generaciones: " + ", ".join(f"{r['status']}={r['n']}" for r in g))


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(prog="studio", description="Creator Studio — pipeline del influencer virtual")
    sp = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, help_):
        p = sp.add_parser(name, help=help_)
        p.set_defaults(fn=fn)
        return p

    add("sync", cmd_sync, "valida specs e importa/actualiza la base")
    add("list", cmd_list, "lista videos por score").add_argument("--status")
    add("plan-week", cmd_plan_week, "propone la semana con reglas de mezcla").add_argument("-n", type=int, default=5)
    add("variants", cmd_variants, "imprime prompts de las 3 variantes visuales")
    add("prompts", cmd_prompts, "genera paquete de producción (prompts, guion, storyboard)").add_argument("video_id")
    p = add("approve-script", cmd_approve_script, "HUMANO: aprueba el guion")
    p.add_argument("video_id"); p.add_argument("--note")
    p = add("generate", cmd_generate, "plan de generación Higgsfield (dry-run por defecto)")
    p.add_argument("video_id"); p.add_argument("--scenes"); p.add_argument("--approve", action="store_true")
    p.add_argument("--images-only", action="store_true")
    p.add_argument("--voice-only", action="store_true", help="sólo la voz (línea aprobada), para escuchar y aprobar")
    p.add_argument("--backend", choices=["cli", "sdk"], help="por defecto: generation.backend en settings.yaml")
    p = add("edit", cmd_edit, "monta el video (animatic si no hay material generado)")
    p.add_argument("video_id"); p.add_argument("--voice", choices=["placeholder", "manual", "elevenlabs"])
    p.add_argument("--music"); p.add_argument("--qc", action="store_true")
    p = add("qc", cmd_qc, "control de calidad + paquete de revisión")
    p.add_argument("video_id"); p.add_argument("--file")
    for name, dec in (("approve", "approved"), ("reject", "rejected"), ("changes", "changes_requested")):
        p = add(name, lambda a, d=dec: _decide(a, d), f"HUMANO: {dec}")
        p.add_argument("video_id"); p.add_argument("--note"); p.add_argument("--regen")
    p = add("publish-prep", cmd_publish_prep, "prepara paquetes de publicación (sólo aprobados)")
    p.add_argument("video_id"); p.add_argument("--when")
    p = add("published", cmd_published, "HUMANO: registra una publicación hecha a mano")
    p.add_argument("video_id"); p.add_argument("--platform", required=True); p.add_argument("--url", required=True)
    p = add("advance", cmd_advance, "mueve de estado manualmente")
    p.add_argument("video_id"); p.add_argument("status"); p.add_argument("--by", default="system"); p.add_argument("--note")
    add("metrics-import", cmd_metrics_import, "importa métricas desde CSV").add_argument("csv")
    add("report", cmd_report, "reporte de performance + candidatos a aprendizaje")
    add("budget", cmd_budget, "gasto vs topes")
    add("status", cmd_status, "historial de un video").add_argument("video_id")
    add("continuity-check", cmd_continuity_check, "lista hechos de continuidad relacionados").add_argument("video_id")
    add("rename-check", cmd_rename_check, "lista textos con el nombre de trabajo")
    p = add("approve-voice", cmd_approve_voice, "HUMANO: aprueba una toma de voz generada (por escena)")
    p.add_argument("video_id"); p.add_argument("--take", type=int, required=True); p.add_argument("--scenes")
    p = add("dashboard", cmd_dashboard, "abre el dashboard central (servidor local)")
    p.add_argument("--host", default="127.0.0.1"); p.add_argument("--port", type=int, default=8787)
    add("ideas", cmd_ideas, "lista ideas del tablero").add_argument("--status", choices=["pending", "approved", "rejected"])
    p = add("idea-requests", cmd_idea_requests, "CLAUDE: pedidos de ideas en cola + contexto para resolverlos")
    p.add_argument("--full", action="store_true", help="incluye la biblia completa del personaje")
    p = add("idea-add", cmd_idea_add, "CLAUDE: da de alta ideas desde un JSON (anti-duplicados)")
    p.add_argument("file"); p.add_argument("--request", type=int); p.add_argument("--source", default="claude-code")
    p = add("idea-decide", cmd_idea_decide, "HUMANO: aprueba / rechaza / vuelve a pendiente una idea")
    p.add_argument("idea_id"); p.add_argument("status", choices=["approved", "rejected", "pending"])
    p.add_argument("--reason"); p.add_argument("--by", default="human")
    add("tasks", cmd_tasks, "tareas de producción para Claude Code").add_argument("--status")
    p = add("task-done", cmd_task_done, "CLAUDE: cierra una tarea (spec escrito → Vxx)")
    p.add_argument("task_id", type=int); p.add_argument("--video"); p.add_argument("--note")
    add("learn", cmd_learn, "recalcula preferencias aprendidas (analytics/PREFERENCES.md)")
    p = add("feedback", cmd_feedback, "HUMANO: feedback sobre un video (voz, lipsync, ritmo…)")
    p.add_argument("video_id"); p.add_argument("--aspect", required=True)
    p.add_argument("--sentiment", choices=["+", "-", "="], required=True); p.add_argument("comment", nargs="?")
    add("backup", cmd_backup, "respaldo JSONL (y zip opcional)").add_argument("--zip")
    add("hf-status", cmd_hf_status, "estado del CLI de Higgsfield: login, workspace, créditos (no gasta)")
    p = add("voice-check", cmd_voice_check, "chequea que guiones/respuestas suenen rioplatenses (voice.yaml)")
    p.add_argument("video_id", nargs="?", default="all"); p.add_argument("--text", help="chequear un texto suelto (ej. respuesta a un comentario)")

    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
