from __future__ import annotations

import argparse
from typing import NoReturn

from crew.software_crew import SoftwareCrew


def obter_feature() -> str:
    parser = argparse.ArgumentParser(
        description="Executa um fluxo multiagente com CrewAI + DeepSeek."
    )
    parser.add_argument(
        "--feature",
        type=str,
        required=False,
        help="Descricao da feature a ser implementada.",
    )
    args = parser.parse_args()

    if args.feature:
        return args.feature.strip()

    entrada: str = input("Descreva a feature desejada: ").strip()
    if not entrada:
        raise ValueError("A descricao da feature nao pode ser vazia.")
    return entrada


def main() -> NoReturn:
    try:
        feature: str = obter_feature()
        print("[INFO] Instanciando SoftwareCrew...")
        software_crew = SoftwareCrew()
        print("[INFO] Executando pipeline...")
        resultado = software_crew.executar(feature=feature)
        print("\n===== RESULTADO FINAL =====")
        print(resultado["resultado_final"])
        print(f"\n[INFO] Arquivos salvos em: {resultado['output_dir']}")
    except Exception as exc:
        print(f"[ERRO] {exc}")
        raise SystemExit(1) from exc
    raise SystemExit(0)


if __name__ == "__main__":
    main()
