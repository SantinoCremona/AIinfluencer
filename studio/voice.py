"""Voice Engine: genera la voz por escena (una línea = un archivo, duración exacta conocida).

Proveedores:
- placeholder: silencio con duración estimada (palabras/seg + pausas). Sirve para probar timing y edición. NO es voz.
- manual:      usa archivos grabados/generados a mano en <proyecto>/audio/voice/<SCENE>.wav (o .mp3)
- elevenlabs:  API REST de ElevenLabs. IMPLEMENTADO, NO PROBADO (sin clave y host bloqueado en este entorno).
"""
from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

from . import config, db, specs

PAUSE_TAGS = {"pausa": 0.45, "silencio": 1.2, "suspiro": 0.6, "risa nasal": 0.4, "respira": 0.4}


def estimate_duration(raw_vo: str) -> float:
    if not raw_vo:
        return 0.0
    wps = config.settings()["voice"]["placeholder_wps"]
    words = len(specs.clean_vo(raw_vo).split())
    pauses = sum(PAUSE_TAGS.get(t.strip().lower(), 0.0) for t in re.findall(r"\[([^\]]+)\]", raw_vo))
    slow = 1.15 if re.search(r"\[(lento|más bajo)", raw_vo, re.I) else 1.0
    return round(words / wps * slow + pauses, 2)


def probe_duration(p: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def _silence(out: Path, seconds: float) -> None:
    sr = config.settings()["audio"]["sample_rate"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={sr}:cl=mono",
                    "-t", f"{max(seconds, 0.05):.3f}", str(out)], check=True)


def to_tts_text(raw_vo: str) -> str:
    """Traduce marcas de dirección a puntuación que los TTS interpretan como pausa/entonación."""
    t = re.sub(r"\[(pausa|silencio)\]", "...", raw_vo, flags=re.I)
    t = re.sub(r"\[[^\]]*\]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def _elevenlabs(text: str, out: Path) -> None:
    import requests  # noqa: PLC0415

    cfg = config.settings()["voice"]["elevenlabs"]
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key or not cfg.get("voice_id"):
        raise RuntimeError("ElevenLabs no configurado: falta ELEVENLABS_API_KEY en .env o voice.elevenlabs.voice_id.")
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{cfg['voice_id']}",
        headers={"xi-api-key": key, "accept": "audio/mpeg", "content-type": "application/json"},
        json={"text": text, "model_id": cfg["model_id"],
              "voice_settings": {"stability": cfg["stability"], "similarity_boost": cfg["similarity_boost"],
                                 "style": cfg["style"]}},
        timeout=120,
    )
    r.raise_for_status()
    mp3 = out.with_suffix(".mp3")
    mp3.write_bytes(r.content)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ar",
                    str(config.settings()["audio"]["sample_rate"]), "-ac", "1", str(out)], check=True)


def generate(spec: dict, project_dir: Path, provider: str | None = None) -> list[dict]:
    """Devuelve [{scene_id, path, duration, placeholder}] — una entrada por escena (path None si no hay voz)."""
    provider = provider or config.settings()["voice"]["provider"]
    vdir = project_dir / "audio" / "voice"
    vdir.mkdir(parents=True, exist_ok=True)
    results = []
    for s in spec["scenes"]:
        raw = s.get("vo") or ""
        spoken = specs.clean_vo(raw)
        out = vdir / f"{s['id']}.wav"
        if not spoken:
            results.append({"scene_id": s["id"], "path": None, "duration": 0.0, "placeholder": False})
            continue
        if provider == "placeholder":
            _silence(out, estimate_duration(raw))
            placeholder = True
        elif provider == "manual":
            found = [p for p in (vdir / f"{s['id']}.wav", vdir / f"{s['id']}.mp3") if p.exists()]
            if not found:
                raise FileNotFoundError(f"Falta {vdir}/{s['id']}.wav (proveedor manual)")
            out = found[0]
            placeholder = False
        elif provider == "elevenlabs":
            _elevenlabs(to_tts_text(raw), out)
            placeholder = False
            db.log_generation(video_id=spec["id"], scene_id=s["id"], kind="voice", provider="elevenlabs",
                              model=config.settings()["voice"]["elevenlabs"]["model_id"], prompt=to_tts_text(raw),
                              status="completed", output_path=str(out))
        else:
            raise ValueError(f"Proveedor de voz desconocido: {provider}")
        results.append({"scene_id": s["id"], "path": out, "duration": probe_duration(out), "placeholder": placeholder})
    return results
