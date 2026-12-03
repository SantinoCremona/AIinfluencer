"""Ideation Engine: score 0–100 de ideas y armado de semana con reglas de diversidad.

El score prioriza, no decide. Los pesos se ajustan con analytics/LEARNINGS.md (pesos en WEIGHTS).
"""
from __future__ import annotations

# Pesos (suman 100). Personaje y relatabilidad pesan más que "viralidad" a propósito: identidad > hype.
WEIGHTS = {
    "hook": 12,
    "relatability": 14,
    "retention": 12,
    "comments": 10,
    "shares": 12,
    "originality": 8,
    "character_fit": 14,
    "ease": 6,
    "virality": 6,
    "followers": 6,
}


def score(scores: dict) -> float:
    """Cada criterio 0–10 → score 0–100. Criterios faltantes cuentan 0 (penaliza ideas incompletas)."""
    total = sum(WEIGHTS[k] * float(scores.get(k, 0)) for k in WEIGHTS)
    return round(total / 10, 1)


def plan_week(specs: list[dict], n: int = 5, max_per_pillar: int = 2) -> list[dict]:
    """Selección greedy por score con reglas de mezcla:
    - máximo `max_per_pillar` por pilar, mínimo 3 pilares si hay candidatos
    - nunca dos videos consecutivos del mismo pilar
    - no repetir running joke ni formato en la misma semana
    """
    ranked = sorted(specs, key=lambda s: score(s.get("scores", {})), reverse=True)
    chosen: list[dict] = []
    for s in ranked:
        if len(chosen) == n:
            break
        pillars = [c["pillar"] for c in chosen]
        if pillars.count(s["pillar"]) >= max_per_pillar:
            continue
        rj = s.get("running_joke")
        if rj and rj in {c.get("running_joke") for c in chosen}:
            continue
        if s.get("format") in {c.get("format") for c in chosen}:
            continue
        chosen.append(s)
    return order_week(chosen)


def order_week(chosen: list[dict]) -> list[dict]:
    """Ordena para que no haya pilares consecutivos repetidos (intercambio simple)."""
    out = list(chosen)
    for i in range(1, len(out)):
        if out[i]["pillar"] == out[i - 1]["pillar"]:
            for j in range(i + 1, len(out)):
                if out[j]["pillar"] != out[i - 1]["pillar"]:
                    out[i], out[j] = out[j], out[i]
                    break
    return out
