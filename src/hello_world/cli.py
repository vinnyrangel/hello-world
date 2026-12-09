"""Ponto de entrada de linha de comando do Hello World."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from datetime import date

from hello_world.core import DEFAULT_CITY, DEFAULT_NAME, greet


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
        description="Imprime uma saudação com a data atual e a cidade/estado.",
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
    parser.add_argument(
        "-c",
        "--city",
        default=DEFAULT_CITY,
        help=f"Cidade/estado a exibir (padrão: {DEFAULT_CITY}).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Executa a CLI e devolve o código de saída."""
    args = build_parser().parse_args(argv)
    name = args.name if args.name.strip() else DEFAULT_NAME
    city = args.city if args.city.strip() else DEFAULT_CITY
    print(greet(name, today=args.date, city=city))
    return 0


if __name__ == "__main__":
    sys.exit(main())
