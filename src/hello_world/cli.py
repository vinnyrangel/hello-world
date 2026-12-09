"""Ponto de entrada de linha de comando do Hello World."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from datetime import date

from hello_world.core import DEFAULT_NAME, greet


def _parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"data inválida: {value!r} (use AAAA-MM-DD)"
        ) from exc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hello-world",
        description="Imprime uma saudação com a data atual.",
    )
    parser.add_argument(
        "-n",
        "--name",
        default="Vinicius",
        help="Nome saudado (padrão: Vinicius).",
    )
    parser.add_argument(
        "-d",
        "--date",
        type=_parse_date,
        default=None,
        help=f"Data a exibir em AAAA-MM-DD (padrão: hoje, {date.today().isoformat()}).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Executa a CLI e devolve o código de saída."""
    args = build_parser().parse_args(argv)
    name = args.name if args.name.strip() else DEFAULT_NAME
    print(greet(name, today=args.date))
    return 0


if __name__ == "__main__":
    sys.exit(main())
