from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv
from langchain_ollama import ChatOllama


load_dotenv()


@dataclass(frozen=True)
class LocalSettings:
    model: str = "deepseek-coder:6.7b"
    base_url: str = "http://localhost:11434"
    temperature: float = 0.2


def get_settings() -> LocalSettings:
    model: str = os.getenv("LOCAL_MODEL", "deepseek-coder:6.7b")
    base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    temperature_raw: str = os.getenv("LOCAL_TEMPERATURE", "0.2")
    try:
        temperature = float(temperature_raw)
    except ValueError as exc:
        raise ValueError(
            f"LOCAL_TEMPERATURE invalido: '{temperature_raw}'. Use um numero decimal."
        ) from exc

    return LocalSettings(model=model, base_url=base_url, temperature=temperature)


def get_llm() -> ChatOllama:
    settings: LocalSettings = get_settings()
    return ChatOllama(
        model=settings.model,
        base_url=settings.base_url,
        temperature=settings.temperature,
    )
