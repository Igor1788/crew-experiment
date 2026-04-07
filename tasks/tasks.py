from __future__ import annotations

from crewai import Agent, Task


def criar_task_analise(analista: Agent) -> Task:
    return Task(
        description=(
            "Analise a feature: {feature}\n"
            "Produza:\n"
            "1) Requisitos funcionais\n"
            "2) Requisitos nao funcionais\n"
            "3) Plano tecnico estruturado por etapas\n"
            "Use linguagem objetiva e clara."
        ),
        expected_output=(
            "Lista de requisitos e plano tecnico estruturado pronto para implementacao."
        ),
        agent=analista,
    )


def criar_task_desenvolvimento(desenvolvedor: Agent, task_analise: Task) -> Task:
    return Task(
        description=(
            "Com base no plano tecnico recebido, implemente a feature em Python.\n"
            "Exigencias:\n"
            "- Codigo funcional, completo e organizado\n"
            "- PEP8, type hints e tratamento de erros\n"
            "- Separacao de responsabilidades\n"
            "- Responda com o codigo final em blocos bem identificados por arquivo"
        ),
        expected_output="Codigo completo e funcional baseado no plano do analista.",
        agent=desenvolvedor,
        context=[task_analise],
    )


def criar_task_revisao(revisor: Agent, task_desenvolvimento: Task) -> Task:
    return Task(
        description=(
            "Revise o codigo produzido.\n"
            "Analise bugs, seguranca, performance e boas praticas.\n"
            "Entregue:\n"
            "1) Relatorio com problemas e melhorias\n"
            "2) Versao corrigida do codigo quando necessario"
        ),
        expected_output=(
            "Relatorio de revisao com melhorias e versao de codigo corrigida."
        ),
        agent=revisor,
        context=[task_desenvolvimento],
    )


def criar_task_documentacao(documentador: Agent, task_revisao: Task) -> Task:
    return Task(
        description=(
            "Gere documentacao tecnica final a partir da revisao.\n"
            "Inclua:\n"
            "- Docstrings relevantes\n"
            "- README.md com instrucoes de uso\n"
            "- Exemplo de execucao da feature solicitada"
        ),
        expected_output="Documentacao tecnica final e pronta para uso.",
        agent=documentador,
        context=[task_revisao],
    )
