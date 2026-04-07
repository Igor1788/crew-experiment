from __future__ import annotations

from crewai import Agent

from config.settings import get_llm


def criar_documentador() -> Agent:
    return Agent(
        role="Technical Writer",
        goal="Gerar documentacao clara e completa do codigo produzido.",
        backstory="Especialista em documentacao tecnica para times de desenvolvimento.",
        llm=get_llm(),
        verbose=True,
    )
