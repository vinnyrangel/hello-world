"""Ponto de entrada de linha de comando do Hello World."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from hello_world.core import DEFAULT_NAME, greet


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hello-world",
        description="Imprime uma saudação.",
    )
    parser.add_argument(
        "-n",
        "--name",
        default=DEFAULT_NAME,
        help=f"Nome saudado (padrão: {DEFAULT_NAME}).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Executa a CLI e devolve o código de saída."""
    args = build_parser().parse_args(argv)
    name = args.name if args.name.strip() else DEFAULT_NAME
    print(greet(name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
