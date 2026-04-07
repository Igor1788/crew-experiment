from __future__ import annotations

from crewai import Agent

from config.settings import get_llm


def criar_revisor() -> Agent:
    return Agent(
        role="Engenheiro de Qualidade de Software",
        goal=(
            "Revisar o codigo em busca de bugs, problemas de seguranca, "
            "performance e aderencia as boas praticas."
        ),
        backstory="Especialista em code review com foco em qualidade e seguranca.",
        llm=get_llm(),
        verbose=True,
    )
