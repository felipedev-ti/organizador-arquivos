"""Interface de linha de comando do organizador."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .organizador import executar, planejar, resumo


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="organizador",
        description="Organiza os arquivos de uma pasta em subpastas por categoria.",
    )
    parser.add_argument("pasta", type=Path, help="pasta a organizar (ex.: Downloads)")
    parser.add_argument(
        "--executar",
        action="store_true",
        help="move os arquivos de verdade (sem isso, apenas simula)",
    )
    parser.add_argument(
        "--por-data",
        action="store_true",
        help="cria subpastas ano/mês dentro de cada categoria",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = criar_parser().parse_args(argv)
    pasta = args.pasta.expanduser().resolve()

    if not pasta.is_dir():
        print(f"Erro: '{pasta}' não é uma pasta válida.", file=sys.stderr)
        return 1

    movimentos = planejar(pasta, por_data=args.por_data)
    if not movimentos:
        print("Nada para organizar.")
        return 0

    modo = "EXECUÇÃO" if args.executar else "SIMULAÇÃO (nada será movido)"
    print(f"Modo: {modo}\nPasta: {pasta}\n")

    for m in movimentos:
        print(f"  {m.origem.name}  ->  {m.destino.relative_to(pasta)}")

    print("\nResumo:")
    for categoria, total in sorted(resumo(movimentos).items()):
        print(f"  {categoria:<12} {total}")
    print(f"  {'Total':<12} {len(movimentos)}")

    if args.executar:
        executar(movimentos)
        print("\nConcluído.")
    else:
        print("\nUse --executar para aplicar.")
    return 0