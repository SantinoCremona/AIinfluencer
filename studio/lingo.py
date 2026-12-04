"""Chequeo de identidad lingüística (rioplatense) de guiones, captions y CTAs.

Reglas en character/data/voice.yaml. Dos niveles:
- error: rompe la identidad (tuteo, vosotros, regionalismos de otros países, copy). Bloquea sync/prompts.
- aviso: dosificación (muletillas), palabras neutras con versión rioplatense, locución más larga que la escena.
"""
from __future__ import annotations

import re
from collections import Counter
from functools import lru_cache

import yaml

from . import config, specs


@lru_cache(maxsize=1)
def rules() -> dict:
    return yaml.safe_load((config.ROOT / "character/data/voice.yaml").read_text(encoding="utf-8"))


def _norm(text: str | None) -> str:
    return specs.clean_vo(text).lower()


def spoken_lines(spec: dict) -> list[tuple[str, str]]:
    """(dónde, texto) de todo lo que 'dice' Rulo: locuciones, hook, caption y CTA."""
    out = [(s["id"], s.get("vo") or "") for s in spec.get("scenes", [])]
    out += [(k, spec.get(k) or "") for k in ("hook", "caption", "cta")]
    return [(w, t) for w, t in out if t and specs.clean_vo(t)]


def markers_in(text: str) -> Counter:
    t = _norm(text)
    return Counter({name: len(re.findall(pat, t)) for name, pat in rules()["strong_markers"].items()
                    if re.search(pat, t)})


def check_text(text: str, where: str = "") -> list[tuple[str, str]]:
    """Errores/avisos de un texto suelto (sirve también para respuestas a comentarios)."""
    r, t, out = rules(), _norm(text), []
    for origin, pats in r["forbidden"].items():
        for pat in pats:
            m = re.search(pat, t)
            if m:
                out.append(("error", f"{where}: «{m.group(0)}» no es rioplatense ({origin})"))
    for word, alt in r["prefer"].items():
        if re.search(rf"\b{re.escape(word)}\b", t):
            out.append(("aviso", f"{where}: «{word}» suena neutro → {alt}"))
    return out


def check(spec: dict) -> list[tuple[str, str]]:
    from . import voice  # import tardío: voice importa specs
    r, lim, out = rules(), rules()["limits"], []
    total = Counter()
    for where, text in spoken_lines(spec):
        out += check_text(text, where)
        if where.startswith("S"):
            total += markers_in(text)
    vid = spec.get("id", "?")
    if sum(total.values()) > lim["strong_markers_per_video"]:
        out.append(("aviso", f"{vid}: {sum(total.values())} marcadores fuertes ({', '.join(total)}) — máx. "
                             f"{lim['strong_markers_per_video']}: suena a personaje que se hace el argentino"))
    for name, n in total.items():
        if n > lim["same_marker_per_video"]:
            out.append(("aviso", f"{vid}: «{name}» aparece {n} veces"))
    voc = sum(total[v] for v in r["vocatives"])
    if voc > lim["vocatives_per_video"]:
        out.append(("aviso", f"{vid}: {voc} vocativos (boludo/amigo/hermano/flaco) — máx. {lim['vocatives_per_video']}"))
    vo_all = " ".join(_norm(s.get("vo")) for s in spec.get("scenes", []))
    if len(re.findall(r"\bre\s+\w", vo_all)) > lim["re_per_video"]:
        out.append(("aviso", f"{vid}: abuso de «re»"))
    for s in spec.get("scenes", []):
        est = voice.estimate_duration(s.get("vo") or "")
        if est > float(s["duration"]) + lim["duration_tolerance_s"]:
            out.append(("aviso", f"{s['id']}: locución ≈{est:.1f}s no entra en {s['duration']}s — recortar"))
        clean = _norm(s.get("vo"))
        for ph in s.get("emphasis") or []:
            if str(ph).lower() not in clean:
                out.append(("aviso", f"{s['id']}: énfasis «{ph}» no está en la locución"))
    return out


def errors(spec: dict) -> list[str]:
    return [m for lvl, m in check(spec) if lvl == "error"]


def batch_check(all_specs: list[dict]) -> list[tuple[str, str]]:
    """Rotación: un mismo marcador en demasiados videos de la tanda se vuelve muletilla."""
    share = rules()["limits"]["marker_share_in_batch"]
    seen = Counter()
    for sp in all_specs:
        seen.update(set(markers_in(" ".join(s.get("vo") or "" for s in sp.get("scenes", [])))))
    n = max(len(all_specs), 1)
    return [("aviso", f"tanda: «{m}» está en {c}/{n} videos (> {share:.0%}) — rotar")
            for m, c in seen.items() if c / n > share]


def report(all_specs: list[dict]) -> str:
    lines, usage = [], Counter()
    for sp in all_specs:
        res = check(sp)
        mk = Counter()
        for s in sp.get("scenes", []):
            mk += markers_in(s.get("vo") or "")
        usage.update(set(mk))
        icon = "✗" if any(l == "error" for l, _ in res) else ("!" if res else "✓")
        lines.append(f"{icon} {sp['id']}  marcadores: {', '.join(mk) or '—'}")
        lines += [f"    [{l}] {m}" for l, m in res]
    lines += [f"  [{l}] {m}" for l, m in batch_check(all_specs)]
    if len(all_specs) > 1:
        lines.append("Uso en la tanda: " + ", ".join(f"{k}×{v}" for k, v in usage.most_common()))
    return "\n".join(lines)
