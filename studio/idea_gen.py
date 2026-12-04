"""Generación de ideas con Claude.

Dos caminos REALES, según lo que haya en la máquina:
1. API de Claude (SDK `anthropic` instalado + credencial: ANTHROPIC_API_KEY o `ant auth login`): el botón del
   dashboard genera en el momento. Cobra tokens de la API (cuenta de Claude Console, aparte de claude.ai).
2. Sin API: el pedido queda en la cola `idea_requests`; Claude Code lo resuelve con
   `python -m studio idea-requests` (muestra el contexto) y `python -m studio idea-add <json> --request N`.
En los dos casos el contexto es el mismo (`context()`): biblia del personaje, voz, continuidad, aprendizajes y
preferencias aprendidas de tus decisiones, más los títulos existentes para no repetir.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import config, ideas, learning

CONTEXT_FILES = ["character/character_rules.md", "character/identity.md", "character/personality.md",
                 "character/lore.md", "character/continuity.md", "character/voice.md", "strategy/content_pillars.md",
                 "strategy/formats.md", "strategy/audience.md", "analytics/LEARNINGS.md"]

IDEA_SCHEMA = {
    "type": "object",
    "properties": {"ideas": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "title": {"type": "string"}, "description": {"type": "string"},
            "category": {"type": "string", "enum": list(ideas.categories())},
            "concept": {"type": "string"}, "hook": {"type": "string"}, "script": {"type": "string"},
            "duration_s": {"type": "number"}, "engagement": {"type": "string", "enum": ["bajo", "medio", "alto"]},
            "theme": {"type": "string"}, "tone": {"type": "string"}, "format": {"type": "string"},
            "humor_type": {"type": "string"}},
        "required": ["title", "description", "category", "concept", "hook", "script", "duration_s", "engagement",
                     "theme", "tone", "format", "humor_type"],
        "additionalProperties": False}}},
    "required": ["ideas"], "additionalProperties": False}


def api_status() -> dict:
    """¿Se puede llamar a la API de Claude desde esta máquina? No hace ninguna llamada."""
    config.load_dotenv()
    try:
        import anthropic  # noqa: F401, PLC0415
        sdk = True
    except ImportError:
        sdk = False
    cred = bool(os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")
                or (Path.home() / ".config/anthropic").exists())
    reason = None if sdk and cred else (
        "falta el SDK: pip install anthropic" if not sdk else
        "falta credencial: `ant auth login` o ANTHROPIC_API_KEY en .env")
    return {"available": sdk and cred, "sdk": sdk, "credential": cred, "reason": reason,
            "model": ideas.cfg()["generation"]["model"]}


def context(topic: str | None = None, category: str | None = None, count: int = 5) -> dict:
    docs = []
    for rel in CONTEXT_FILES:
        p = config.ROOT / rel
        if p.exists():
            docs.append(f"<doc path=\"{rel}\">\n{p.read_text(encoding='utf-8')}\n</doc>")
    existing = [f"{i['id']} [{i['status']}] {i['title']}" for i in ideas.list_ideas()]
    task = (f"Proponé {count} ideas nuevas de Reels para Rulo"
            + (f" sobre este tema: «{topic}»" if topic else " (tema libre: elegí vos, con variedad)")
            + (f", de la categoría «{ideas.categories()[category]}»" if category else "") + ".")
    rules = (
        "Reglas: respetá la biblia del personaje y la continuidad (no contradecir hechos publicados). "
        "Todo lo que dice Rulo (hook y guion) va en rioplatense natural con voseo, sin caricatura: máximo 3 "
        "marcadores fuertes por guion, nada de tuteo ni regionalismos de otros países. Guion tentativo para hablar, "
        "~3 palabras por segundo, 15–30 s. No inventes datos reales (precios, resultados, marcas, personas). "
        "No repitas ni parafrasees ideas existentes. Usá las preferencias aprendidas como guía, no como prohibición. "
        f"Categorías válidas: {', '.join(f'{k} ({v})' for k, v in ideas.categories().items())}. "
        f"Tipos de humor sugeridos: {', '.join(ideas.cfg()['humor_types'])}. "
        f"Tonos sugeridos: {', '.join(ideas.cfg()['tones'])}. "
        "engagement = tu estimación del potencial de interacción (bajo/medio/alto), no una métrica.")
    return {"system": "Sos el director creativo de Creator Studio, la fábrica de contenido del influencer virtual Rulo.\n\n"
                      + "\n\n".join(docs),
            "preferences": learning.brief(), "existing": existing, "task": task, "rules": rules}


def prompt_text(ctx: dict) -> str:
    return (f"{ctx['task']}\n\n{ctx['rules']}\n\n## Preferencias aprendidas de las decisiones del usuario\n"
            f"{ctx['preferences']}\n\n## Ideas que ya existen (no repetir)\n" + "\n".join(ctx["existing"]))


def generate_via_api(topic: str | None, count: int, category: str | None) -> list[dict]:
    """Llama a la API de Claude (cobra tokens). Devuelve las ideas crudas; el alta la hace `fulfill`."""
    import anthropic  # noqa: PLC0415

    ctx = context(topic, category, count)
    client = anthropic.Anthropic()
    response = client.messages.create(
        model=ideas.cfg()["generation"]["model"],
        max_tokens=16000,
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": IDEA_SCHEMA}},
        system=[{"type": "text", "text": ctx["system"], "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": prompt_text(ctx)}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("La API rechazó el pedido (refusal)")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("La respuesta se cortó (max_tokens)")
    text = next((b.text for b in response.content if b.type == "text"), "")
    return json.loads(text)["ideas"]


def fulfill(req_id: int, raw_ideas: list[dict], source: str) -> dict:
    """Da de alta ideas para un pedido. Salta duplicadas (quedan reportadas), nunca las fuerza."""
    created, skipped = [], []
    for raw in raw_ideas:
        try:
            created.append(ideas.create(raw, source=source, request_id=req_id)["id"])
        except ideas.IdeaError as e:
            skipped.append(f"{raw.get('title', '?')}: {e}")
    if req_id:
        ideas.finish_request(req_id, "done" if created else "failed",
                             result=json.dumps({"created": created, "skipped": skipped}, ensure_ascii=False),
                             error=None if created else "ninguna idea válida/nueva")
    return {"created": created, "skipped": skipped}


def request_ideas(topic: str | None, count: int, category: str | None) -> dict:
    """Punto de entrada del botón 'Generar ideas'."""
    st = api_status()
    if not st["available"]:
        rid = ideas.request(topic, count, category, mode="claude-code")
        return {"mode": "claude-code", "request_id": rid, "queued": True,
                "message": "Pedido en cola para Claude Code (no hay API de Claude configurada en esta máquina: "
                           f"{st['reason']}). Pedile a Claude Code: «resolvé los pedidos de ideas del dashboard»."}
    rid = ideas.request(topic, count, category, mode="claude-api")
    try:
        raw = generate_via_api(topic, count, category)
    except Exception as e:  # noqa: BLE001  (se registra el error real del pedido)
        ideas.finish_request(rid, "failed", error=f"{type(e).__name__}: {e}"[:500])
        raise
    return {"mode": "claude-api", "request_id": rid, "queued": False, **fulfill(rid, raw, "claude-api")}
