"""Regras do Hello World, sem dependência de terminal."""

from __future__ import annotations

from datetime import date

DEFAULT_NAME = "World"


def greet(name: str = DEFAULT_NAME, today: date | None = None) -> str:
    """Devolve a saudação para ``name`` com a data.

    Um nome vazio ou só com espaços cai no padrão "World", para que a saída
    nunca fique incompleta. ``today`` permite injetar uma data fixa nos testes;
    sem ele, usa a data do sistema.
    """
    normalized_name = name.strip()
    current_day = today or date.today()
    return (
        f"Hello, {normalized_name or DEFAULT_NAME}! "
        f"Today is {current_day.isoformat()}."
    )
