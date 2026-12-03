"""Subtítulos de marca en ASS (libass vía FFmpeg).

- Chunks cortos (máx N palabras), cortando en puntuación.
- Palabras destacadas (emphasis del spec) en color de marca.
- Timing: cada línea de voz tiene duración exacta (la voz se genera por escena); dentro de la línea, los chunks se
  reparten proporcionalmente a la cantidad de caracteres. Sin ASR: robusto y reproducible.
- Texto en pantalla (on_screen_text) en estilo superior separado.
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from . import config

PUNCT_BREAK = re.compile(r"[.,!?…:;]$")


def _norm(w: str) -> str:
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def _emphasis_mask(words: list[str], emphasis: list[str]) -> list[bool]:
    mask = [False] * len(words)
    normed = [_norm(w) for w in words]
    for phrase in emphasis:
        pw = [_norm(x) for x in str(phrase).split() if _norm(x)]
        n = len(pw)
        for i in range(len(words) - n + 1):
            if normed[i:i + n] == pw:
                for j in range(i, i + n):
                    mask[j] = True
    return mask


def chunk_line(text: str, emphasis: list[str], max_words: int | None = None) -> list[list[tuple[str, bool]]]:
    if not text:
        return []
    max_words = max_words or config.settings()["subtitles"]["max_words_per_chunk"]
    words = text.split()
    mask = _emphasis_mask(words, emphasis)
    chunks, cur = [], []
    for w, hl in zip(words, mask):
        cur.append((w, hl))
        if len(cur) >= max_words or (PUNCT_BREAK.search(w) and len(cur) >= 2):
            chunks.append(cur)
            cur = []
    if cur:
        if len(cur) == 1 and chunks and len(chunks[-1]) < max_words + 1:
            chunks[-1].extend(cur)   # evitar una palabra huérfana sola en pantalla
        else:
            chunks.append(cur)
    return chunks


def _ass_color(hex_color: str, alpha: int = 0) -> str:
    h = hex_color.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H{alpha:02X}{b}{g}{r}".upper()


def _ts(t: float) -> str:
    t = max(0.0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("{", "(").replace("}", ")")


def header() -> str:
    st = config.settings()["subtitles"]
    v = config.settings()["video"]
    font = st["font"]
    prim, outl = _ass_color(st["primary_color"]), _ass_color(st["outline_color"])
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {v['width']}
PlayResY: {v['height']}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{font},{st['font_size']},{prim},{prim},{outl},&H64000000,0,0,0,0,100,100,0,0,1,{st['outline']},{st['shadow']},2,80,80,{st['margin_v']},1
Style: Top,{font},{int(st['font_size'] * 0.8)},{prim},{prim},{outl},&H64000000,0,0,0,0,100,100,2,0,1,{st['outline']},0,8,80,80,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def render_chunk(chunk: list[tuple[str, bool]]) -> str:
    st = config.settings()["subtitles"]
    hl, prim = _ass_color(st["highlight_color"]), _ass_color(st["primary_color"])
    parts = []
    for w, is_hl in chunk:
        w = _escape(w.upper() if st.get("uppercase") else w)
        parts.append(f"{{\\c{hl}}}{w}{{\\c{prim}}}" if is_hl else w)
    return " ".join(parts)


def build_events(timeline: list[dict]) -> list[str]:
    """timeline: [{start, end, text, emphasis, on_screen_text, scene_start, scene_end}] (segundos)."""
    events = []
    for item in timeline:
        if item.get("on_screen_text"):
            events.append(f"Dialogue: 1,{_ts(item['scene_start'])},{_ts(item['scene_end'])},Top,,0,0,0,,"
                          f"{_escape(item['on_screen_text'])}")
        chunks = chunk_line(item.get("text", ""), item.get("emphasis") or [])
        if not chunks:
            continue
        lens = [sum(len(w) + 1 for w, _ in c) for c in chunks]
        total = sum(lens)
        dur = item["end"] - item["start"]
        t = item["start"]
        for c, n in zip(chunks, lens):
            d = dur * n / total
            events.append(f"Dialogue: 0,{_ts(t)},{_ts(t + d)},Sub,,0,0,0,,{render_chunk(c)}")
            t += d
    return events


def write_ass(timeline: list[dict], out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(header() + "\n".join(build_events(timeline)) + "\n", encoding="utf-8")
    return out


def write_srt(timeline: list[dict], out: Path) -> Path:
    """SRT plano (para subir como subtítulo cerrado en plataformas que lo aceptan)."""
    def ts(t: float) -> str:
        ms = int(round(t * 1000))
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    lines, i = [], 1
    for item in timeline:
        if item.get("text"):
            lines += [str(i), f"{ts(item['start'])} --> {ts(item['end'])}", item["text"], ""]
            i += 1
    out.write_text("\n".join(lines), encoding="utf-8")
    return out
