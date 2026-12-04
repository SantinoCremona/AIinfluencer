"""Prompt Engine + Script/Storyboard Engine.

Convierte un spec de video en:
- prompts de producción por escena (imagen keyframe + movimiento image-to-video + negativo)
- guion completo, storyboard, prompt de audio, preview de subtítulos
- un paquete Markdown con los 21 puntos de entrega

El bloque de identidad del personaje se inyecta SIEMPRE desde character/data/identity.yaml: nunca se escribe a mano.
"""
from __future__ import annotations

from pathlib import Path

from . import config, ideation, specs, subtitles

SHOT_TEMPLATES = {
    "selfie": "vertical 9:16 front-facing smartphone selfie at arm's length, wide front-camera look with slight edge distortion, eye level; the phone itself is not visible and his paw holding it is out of frame",
    "rear_handheld": "vertical 9:16 smartphone rear-camera footage handheld by a friend, 26mm equivalent, natural micro-shake",
    "pov": "vertical 9:16 first-person point of view from his eye level, smartphone rear camera, 26mm equivalent",
    "tripod": "vertical 9:16 smartphone on a small tripod, locked-off static framing, 26mm equivalent",
    "detail": "vertical 9:16 close-up detail shot, smartphone 2x telephoto around 52mm equivalent, shallow depth of field",
    "over_shoulder": "vertical 9:16 over-the-shoulder shot from just behind his shoulder, smartphone, shallow depth of field",
    "mirror": "vertical 9:16 mirror selfie: a smartphone held against his chest is visible in the reflection, full body visible in a tall floor mirror",
    "dashcam": "vertical 9:16 smartphone mounted on the car dashboard facing the driver seat, static",
}

SHOT_LABEL_ES = {
    "selfie": "Selfie (cámara frontal)", "rear_handheld": "Cámara trasera en mano", "pov": "POV",
    "tripod": "Fijo (trípode)", "detail": "Plano detalle", "over_shoulder": "Sobre el hombro",
    "mirror": "Espejo", "dashcam": "Tablero del auto",
}


def _variant() -> dict:
    ident = config.identity()
    key = ident.get("approved_variant") or ident.get("working_variant", "A")
    return {"key": key, **ident["variants"][key]}


def character_block(variant: dict | None = None) -> str:
    ident = config.identity()
    v = variant or _variant()
    curls = v.get("curls_override") or ident["curls"]
    curls = curls[0].upper() + curls[1:]
    return f"{ident['core']}, {v['fur']}. {curls}. He wears {v['glasses']}"


def _prev_scene(spec: dict, idx: int) -> dict | None:
    return spec["scenes"][idx - 1] if idx > 0 else None


def continuity_line(spec: dict, idx: int) -> str:
    scene, prev = spec["scenes"][idx], _prev_scene(spec, idx)
    parts = ["identical character design to the reference image: same face, same curls, same sunglasses"]
    if prev:
        if prev["outfit"] == scene["outfit"] and prev.get("outfit_extra") == scene.get("outfit_extra"):
            parts.append("exactly the same outfit as the previous shot")
        if prev["location"] == scene["location"]:
            parts.append("same location and same lighting as the previous shot")
    return "; ".join(parts)


def scene_prompts(spec: dict, idx: int) -> dict:
    scene = spec["scenes"][idx]
    ident = config.identity()
    loc = config.locations()[scene["location"]]
    outfit = config.wardrobe()[scene["outfit"]]["description"]
    extra = ""
    if scene.get("outfit_extra"):
        extra = f", and {spec['props'][scene['outfit_extra']]}"
    lt = scene.get("lighting")   # texto libre o un modo de la locación ("night" → light_night)
    light = loc.get(f"light_{lt}", lt) if lt else loc["light_default"]
    char_visible = "not visible" not in str(scene.get("expression", "")).lower()

    subject = (f"{character_block()}. He is wearing {outfit}{extra}." if char_visible else
               f"Only part of the character is in frame: {ident['core'].split(',')[0]} with {_variant()['fur']} (consistent with the reference).")
    image_prompt = " ".join([
        f"{SHOT_TEMPLATES[scene['shot']]}.",
        subject,
        f"Action: {scene['action']}.",
        f"Expression: {scene['expression']}." if char_visible else "",
        f"Location: {loc['description']}.",
        f"Lighting: {light}.",
        f"{ident['humanized']}." if char_visible else "",
        f"Continuity: {continuity_line(spec, idx)}.",
        f"Style: {ident['style']}.",
    ]).replace("  ", " ").strip()

    mouth = ("he speaks naturally, mouth and jowls moving in sync with speech" if scene.get("lipsync")
             else "his mouth stays relaxed and closed, he is not talking")
    motion_prompt = (
        f"{scene.get('camera_move', 'subtle natural handheld motion')}. {scene['action']}. "
        f"{'Expression: ' + scene['expression'] + '. ' if char_visible else ''}"
        f"{mouth if char_visible else ''}. Realistic weight and bulldog anatomy, natural subtle motion, "
        f"keep the face, curls, sunglasses and outfit identical to the first frame, no morphing, no new objects appearing, "
        f"no text. Duration about {scene['duration']} seconds."
    ).replace(" . ", " ").replace("..", ".")
    return {"image": image_prompt, "motion": motion_prompt, "negative": ident["negative"]}


def voice_script(spec: dict) -> str:
    lines = []
    for s in spec["scenes"]:
        if s.get("vo") and specs.clean_vo(s["vo"]):
            lines.append(f"[{s['id']}] {s['vo']}")
        else:
            lines.append(f"[{s['id']}] (sin voz)")
    return "\n".join(lines)


def audio_prompt(spec: dict) -> str:
    base = (config.ROOT / "character/voice.md").read_text(encoding="utf-8")
    start = base.find("```\n") + 4
    voice_base = base[start: base.find("```", start)].strip()
    return (f"VOICE BASE (constante):\n{voice_base}\n\nDIRECCIÓN DE ESTE VIDEO: {spec['voice_direction']}\n\n"
            f"LÍNEAS:\n{voice_script(spec)}")


def full_script(spec: dict) -> str:
    out = []
    t = 0.0
    for s in spec["scenes"]:
        out.append(f"**{s['id']} · {t:0.0f}–{t + s['duration']:0.0f}s** — _{s['action']}_  ")
        out.append(f"> {s['vo'] if s.get('vo') else '(sin voz)'}  ")
        if s.get("on_screen_text"):
            out.append(f"> Texto en pantalla: **{s['on_screen_text']}**  ")
        out.append("")
        t += s["duration"]
    return "\n".join(out)


def storyboard_table(spec: dict) -> str:
    rows = ["| Escena | Dur | Plano | Movimiento | Locación | Outfit | Acción | Expresión | Lip-sync | SFX |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for s in spec["scenes"]:
        outfit = s["outfit"] + (f" + {s['outfit_extra']}" if s.get("outfit_extra") else "")
        rows.append(f"| {s['id']} | {s['duration']}s | {SHOT_LABEL_ES[s['shot']]} | {s.get('camera_move', '')} | "
                    f"{config.locations()[s['location']]['name']} | {outfit} | {s['action']} | {s['expression']} | "
                    f"{'sí' if s.get('lipsync') else 'no'} | {s.get('sfx') or '—'} |")
    return "\n".join(rows)


def package_markdown(spec: dict) -> str:
    sc = ideation.score(spec.get("scores", {}))
    name = config.character_name()
    tags = spec["hashtags"]
    cover = spec["cover"]
    gen = config.settings()["generation"]
    md = [
        f"# {spec['id']} — {spec['title']}",
        "",
        f"> Generado por `python -m studio prompts {spec['id']}` desde `{specs.load(spec['id'])[1].relative_to(config.ROOT)}`. "
        f"No editar a mano: editar el spec y regenerar. Personaje: **{name}** (nombre de trabajo). "
        f"Variante visual en uso: **{_variant()['key']}** ({config.identity().get('status')}).",
        "",
        "| Campo | Valor |", "|---|---|",
        f"| 1. Nombre | {spec['title']} |",
        f"| 2. Pilar | {spec['pillar']}{' / ' + spec['secondary_pillar'] if spec.get('secondary_pillar') else ''} · formato `{spec['format']}` |",
        f"| 3. Objetivo | {spec['objective'].strip()} |",
        f"| 4. Idea | {spec['idea'].strip()} |",
        f"| 5. Hook | **{spec['hook']}** |",
        f"| 7. Duración | {sum(s['duration'] for s in spec['scenes'])} s ({len(spec['scenes'])} escenas) |",
        f"| 8. Actuación | {spec['acting'].strip()} |",
        f"| 9. Voz | {spec['voice_direction'].strip()} |",
        f"| 16. CTA | {spec.get('cta') or 'sin CTA (a propósito)'} |",
        f"| 20. Dificultad | {spec['difficulty']} |",
        f"| 21. Prioridad | {spec['priority']} · score {sc}/100 |",
        f"| Running joke | {spec.get('running_joke') or '—'} |",
        "",
        "## 6. Guion completo", "", full_script(spec),
        "## 10–11. Escenas y storyboard", "", storyboard_table(spec), "",
        "## 12. Prompts Higgsfield por escena",
        "",
        f"Flujo por escena: **(a)** keyframe con `{gen['image_model']}` + imagen de referencia maestra (cuando esté aprobada) → "
        f"**(b)** image-to-video con `{gen['video_model'] or 'MODELO DE VIDEO A DEFINIR'}` usando el prompt de movimiento. "
        "IDs de modelo sin verificar: ver `docs/integrations.md`.",
        "",
    ]
    for i, s in enumerate(spec["scenes"]):
        p = scene_prompts(spec, i)
        md += [f"### {s['id']} ({s['duration']}s · {SHOT_LABEL_ES[s['shot']]})", "",
               "**Imagen (keyframe):**", "```", p["image"], "```",
               "**Movimiento (image-to-video):**", "```", p["motion"], "```",
               "**Negativo:**", "```", p["negative"], "```", ""]
    md += ["## 13. Prompt de audio", "", "```", audio_prompt(spec), "```", "",
           "## 14. Subtítulos (preview de chunks; timing final sale de la voz real)", ""]
    for s in spec["scenes"]:
        chunks = subtitles.chunk_line(specs.clean_vo(s.get("vo")), s.get("emphasis") or [])
        if chunks:
            md.append(f"- **{s['id']}:** " + " / ".join(
                " ".join(f"**{w}**" if hl else w for w, hl in ch) for ch in chunks))
    md += ["", "## 15. Caption", "", spec["caption"].strip() + (f"\n\n{spec['cta']}" if spec.get("cta") else ""), "",
           "## 17. Hashtags", ""]
    for plat, hs in tags.items():
        md.append(f"- **{plat}:** " + " ".join(f"#{h}" for h in hs))
    md += ["", "## 18. Portada", "",
           f"Frame de **{cover['scene']}** · texto: **“{cover['text']}”** · {cover.get('description', '')}", "",
           "## 19. Requisitos de continuidad", ""]
    md += [f"- {c}" for c in spec.get("continuity_requirements", [])]
    if spec.get("notes"):
        md += ["", "## Notas", "", spec["notes"]]
    md.append("")
    return "\n".join(md)


def write_package(spec: dict) -> Path:
    out = config.path("prompts_out") / f"{spec['id']}_{spec['slug']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(package_markdown(spec), encoding="utf-8")
    return out


def variant_prompts() -> dict[str, str]:
    """Prompts de prueba de identidad (FASE 2): retrato maestro frontal por variante."""
    ident = config.identity()
    out = {}
    for key, v in ident["variants"].items():
        out[key] = (
            "Vertical 4:5 portrait photo, front view, chest-up, centered, looking straight into the camera, "
            f"{character_block({'key': key, **v})}. He is wearing a plain oversized heather grey t-shirt. "
            "Plain warm beige seamless studio backdrop, soft natural window light from the left. "
            f"Expression: calm, confident, naturally serious. {ident['humanized'][0].upper() + ident['humanized'][1:]}. Style: {ident['style']}."
        )
    return out
