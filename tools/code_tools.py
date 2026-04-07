from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Iterable


def criar_diretorio_output() -> Path:
    timestamp: str = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir: Path = Path("outputs") / timestamp
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def salvar_texto(caminho: Path, conteudo: str) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(conteudo, encoding="utf-8")


def salvar_etapas(output_dir: Path, etapas: Iterable[tuple[str, str]]) -> None:
    for nome_arquivo, conteudo in etapas:
        salvar_texto(output_dir / nome_arquivo, conteudo)
