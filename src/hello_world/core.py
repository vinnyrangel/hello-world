"""Regras do Hello World, sem dependência de terminal."""

from __future__ import annotations

DEFAULT_NAME = "World"


def greet(name: str = DEFAULT_NAME) -> str:
    """Devolve a saudação para ``name``.

    Um nome vazio ou só com espaços cai no padrão "World", para que a saída
    nunca fique incompleta.
    """
    normalized_name = name.strip()
    return f"Hello, {normalized_name or DEFAULT_NAME}!"
