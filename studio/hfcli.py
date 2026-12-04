"""Wrapper del CLI oficial de Higgsfield (`npm install -g @higgsfield/cli`, binario `higgsfield`).

Es el backend recomendado por Higgsfield para Claude Code (verificado 2026-12-04, CLI v1.2.2).
- Auth: OAuth en el navegador (`higgsfield auth login`); la sesión vive en ~/.config/higgsfield/ (NO en el repo).
- Workspace: `higgsfield workspace set <id>` (una vez por máquina).
- Media: los flags aceptan UUID (job id de una generación previa o upload id) o ruta local (se sube sola).
- `generate cost` cotiza sin gastar. `generate create` GASTA créditos: sólo se llama desde higgsfield.generate_cli
  con approve=True (ver CLAUDE.md: plan + costo + OK del usuario).
- El modo "ilimitado" del trial NO está disponible desde Claude Code (el CLI no acepta use_unlim).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path


class CLIError(RuntimeError):
    pass


def available() -> bool:
    return shutil.which("higgsfield") is not None


def _env() -> dict:
    return {**os.environ, "HIGGSFIELD_TELEMETRY": "0", "NO_COLOR": "1"}


def run(args: list[str], json_out: bool = True, timeout: int = 120) -> dict | list | str:
    if not available():
        raise CLIError("Falta el CLI: npm install -g @higgsfield/cli")
    cmd = ["higgsfield", *(["--json"] if json_out else []), *args]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=_env())
    out = (p.stdout or "").strip()
    if p.returncode != 0:
        msg = (p.stderr or out).strip()
        if re.search(r"Session expired|Not authenticated|not logged in", msg, re.I):
            msg += "\n→ Falta login: correr scripts/hf_login.sh (ver docs/higgsfield_cli.md)"
        raise CLIError(msg)
    if not json_out:
        return out
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return out


def to_flags(params: dict) -> list[str]:
    """{'aspect_ratio': '9:16', 'image_references': [a, b], 'character_images': [c]} → flags del CLI.
    Los media roles con flag propio se repiten; el resto de listas va como JSON (lo exige el CLI)."""
    media_flags = {"image_references", "video_references", "audio_references", "start_image", "end_image"}
    flags: list[str] = []
    for k, v in params.items():
        if v is None:
            continue
        if k in media_flags:
            for item in (v if isinstance(v, list) else [v]):
                flags += [f"--{k.replace('_', '-')}", str(item)]
        elif isinstance(v, (list, dict)):
            flags += [f"--{k}", json.dumps(v)]
        elif isinstance(v, bool):
            flags += [f"--{k}", "true" if v else "false"]
        else:
            flags += [f"--{k}", str(v)]
    return flags


def status() -> dict:
    """Login, plan, créditos y workspace. No gasta nada."""
    res = {"cli": available(), "authenticated": False, "workspace": None, "plan": None, "credits": None, "error": None}
    if not res["cli"]:
        res["error"] = "CLI no instalado"
        return res
    try:
        ws = run(["workspace", "list"])
        items = ws if isinstance(ws, list) else ws.get("items", ws.get("workspaces", [])) if isinstance(ws, dict) else []
        res["authenticated"] = True
        sel = run(["workspace", "status"], json_out=False)
        res["workspace"] = sel
        for w in items:
            if isinstance(w, dict) and (w.get("is_selected") or w.get("selected")):
                res["plan"], res["credits"] = w.get("plan_type") or w.get("plan"), w.get("credits")
        if res["credits"] is None:
            txt = run(["account", "status"], json_out=False)
            m = re.search(r"(\w+) plan, ([\d.]+) credits", str(txt))
            if m:
                res["plan"], res["credits"] = m.group(1), float(m.group(2))
    except CLIError as e:
        res["error"] = str(e).splitlines()[0]
    return res


def cost(job_type: str, params: dict) -> float:
    out = run(["generate", "cost", job_type, *to_flags(params)])
    if isinstance(out, dict) and "credits" in out:
        return float(out["credits"])
    m = re.search(r"([\d.]+)\s*credits", str(out))
    if not m:
        raise CLIError(f"Cotización ilegible: {out}")
    return float(m.group(1))


def upload(path: Path) -> str:
    out = run(["upload", "create", str(path)], json_out=False)
    m = re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", str(out))
    if not m:
        raise CLIError(f"Upload sin id: {out}")
    return m.group(0)


def _find(obj, key):
    if isinstance(obj, dict):
        if obj.get(key):
            return obj[key]
        for v in obj.values():
            r = _find(v, key)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = _find(v, key)
            if r:
                return r
    return None


def create(job_type: str, params: dict, wait_timeout: str = "30m") -> dict:
    """GASTA CRÉDITOS. Crea el job, espera y devuelve {'id', 'status', 'result_url', 'raw'}."""
    out = run(["generate", "create", job_type, *to_flags(params), "--wait", "--wait-timeout", wait_timeout],
              timeout=60 * 45)
    return {"id": _find(out, "id"), "status": _find(out, "status"), "result_url": _find(out, "result_url"), "raw": out}


def get(job_id: str) -> dict:
    return run(["generate", "get", job_id])


def download(url: str, out: Path) -> Path:
    import requests  # noqa: PLC0415

    out.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(out, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
    return out
