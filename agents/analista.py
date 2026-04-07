from __future__ import annotations

from crewai import Agent

from config.settings import get_llm


def criar_analista() -> Agent:
    return Agent(
        role="Analista de Requisitos de Software",
        goal=(
            "Interpretar a solicitacao do usuario, identificar requisitos funcionais "
            "e nao funcionais, e criar um plano tecnico detalhado."
        ),
        backstory=(
            "Especialista em analise de sistemas com foco em clareza e viabilidade tecnica."
        ),
        llm=get_llm(),
        verbose=True,
    )
