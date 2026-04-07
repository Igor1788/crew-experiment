from __future__ import annotations

from crewai import Agent

from config.settings import get_llm


def criar_desenvolvedor() -> Agent:
    return Agent(
        role="Desenvolvedor Python Senior",
        goal=(
            "Escrever codigo Python limpo, funcional e seguindo boas praticas "
            "(PEP8, tipagem e tratamento de erros)."
        ),
        backstory=(
            "10 anos de experiencia em Python, especialista em APIs, "
            "arquitetura limpa e padroes de projeto."
        ),
        llm=get_llm(),
        verbose=True,
    )
