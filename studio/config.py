"""Carga de configuración y datos del personaje. Todo el sistema lee de acá (una sola fuente de verdad)."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def _load(rel: str) -> dict:
    with open(ROOT / rel, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


@lru_cache(maxsize=None)
def settings() -> dict:
    return _load("config/settings.yaml")


@lru_cache(maxsize=None)
def budget() -> dict:
    return _load("config/budget.yaml")


@lru_cache(maxsize=None)
def workflow() -> dict:
    return _load("config/workflow.yaml")


@lru_cache(maxsize=None)
def platforms() -> dict:
    return _load("config/platforms.yaml")


@lru_cache(maxsize=None)
def identity() -> dict:
    return _load("character/data/identity.yaml")


@lru_cache(maxsize=None)
def wardrobe() -> dict:
    return _load("character/data/wardrobe.yaml")["outfits"]


@lru_cache(maxsize=None)
def locations() -> dict:
    return _load("character/data/locations.yaml")["locations"]


def path(key: str) -> Path:
    return ROOT / settings()["paths"][key]


def character_name() -> str:
    return settings()["character"]["name"]


def load_dotenv(env_file: Path | None = None) -> None:
    """Carga .env sin dependencias externas. Nunca imprime valores. No pisa variables ya definidas."""
    env_file = env_file or ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
