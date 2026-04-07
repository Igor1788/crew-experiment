from __future__ import annotations

from typing import Any

from crewai import Crew, Process

from agents.analista import criar_analista
from agents.desenvolvedor import criar_desenvolvedor
from agents.documentador import criar_documentador
from agents.revisor import criar_revisor
from tasks.tasks import (
    criar_task_analise,
    criar_task_desenvolvimento,
    criar_task_documentacao,
    criar_task_revisao,
)
from tools.code_tools import criar_diretorio_output, salvar_etapas, salvar_texto


class SoftwareCrew:
    def __init__(self) -> None:
        self.analista = criar_analista()
        self.desenvolvedor = criar_desenvolvedor()
        self.revisor = criar_revisor()
        self.documentador = criar_documentador()

        self.task_analise = criar_task_analise(self.analista)
        self.task_desenvolvimento = criar_task_desenvolvimento(
            self.desenvolvedor, self.task_analise
        )
        self.task_revisao = criar_task_revisao(self.revisor, self.task_desenvolvimento)
        self.task_documentacao = criar_task_documentacao(
            self.documentador, self.task_revisao
        )

        self.crew = Crew(
            agents=[
                self.analista,
                self.desenvolvedor,
                self.revisor,
                self.documentador,
            ],
            tasks=[
                self.task_analise,
                self.task_desenvolvimento,
                self.task_revisao,
                self.task_documentacao,
            ],
            process=Process.sequential,
            verbose=True,
        )

    def executar(self, feature: str) -> dict[str, Any]:
        print("[INFO] Iniciando pipeline de agentes...")
        output_dir = criar_diretorio_output()

        try:
            resultado = self.crew.kickoff(inputs={"feature": feature})
        except Exception as exc:
            mensagem = f"Falha ao executar CrewAI: {exc}"
            salvar_texto(output_dir / "erro.txt", mensagem)
            raise RuntimeError(mensagem) from exc

        final_text: str = str(resultado)
        salvar_texto(output_dir / "resultado_final.txt", final_text)

        etapas: list[tuple[str, str]] = []
        tasks_output = getattr(resultado, "tasks_output", None)
        if tasks_output:
            nomes = [
                "01_analise.txt",
                "02_desenvolvimento.txt",
                "03_revisao.txt",
                "04_documentacao.txt",
            ]
            for i, task_output in enumerate(tasks_output):
                raw = getattr(task_output, "raw", str(task_output))
                nome = nomes[i] if i < len(nomes) else f"etapa_{i + 1:02d}.txt"
                etapas.append((nome, str(raw)))
            salvar_etapas(output_dir, etapas)

        return {"resultado_final": final_text, "output_dir": str(output_dir)}
