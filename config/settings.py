from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from crewai.llm import LLM
from dotenv import load_dotenv

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(_PROJECT_ROOT / ".env")


def _require_env(key: str) -> str:
    value = os.getenv(key)
    if value is None or not value.strip():
        raise ValueError(
            f"Defina {key} no arquivo .env na raiz do projeto (veja .env.example)."
        )
    return value.strip()


@dataclass(frozen=True)
class LocalSettings:
    model: str
    base_url: str
    temperature: float


def get_settings() -> LocalSettings:
    model = _require_env("LOCAL_MODEL")
    base_url = _require_env("OLLAMA_BASE_URL")
    temperature_raw = os.getenv("LOCAL_TEMPERATURE", "0.2").strip()
    try:
        temperature = float(temperature_raw)
    except ValueError as exc:
        raise ValueError(
            f"LOCAL_TEMPERATURE invalido: '{temperature_raw}'. Use um numero decimal."
        ) from exc

    return LocalSettings(model=model, base_url=base_url, temperature=temperature)


def get_llm() -> LLM:
    settings = get_settings()
    return LLM(
        model=settings.model,
        provider="ollama",
        base_url=settings.base_url,
        temperature=settings.temperature,
    )
