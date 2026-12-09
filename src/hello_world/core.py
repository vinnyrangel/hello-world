"""Regras do Hello World, sem dependência de terminal."""

from __future__ import annotations

from datetime import date

DEFAULT_NAME = "World"
DEFAULT_CITY = "Joinville/SC"


def greet(
    name: str = DEFAULT_NAME,
    today: date | None = None,
    city: str = DEFAULT_CITY,
) -> str:
    """Devolve a saudação para ``name`` com a data e a cidade/estado.

    Um nome ou uma cidade vazios ou só com espaços caem nos padrões "World" e
    "Joinville/SC", para que a saída nunca fique incompleta. ``today`` permite
    injetar uma data fixa nos testes; sem ele, usa a data do sistema.
    """
    normalized_name = name.strip()
    normalized_city = city.strip()
    current_day = today or date.today()
    greeting = f"Hello, {normalized_name or DEFAULT_NAME}! Today is {current_day.isoformat()}."
    location = f"Location: {normalized_city or DEFAULT_CITY}."
    return f"{greeting}\n{location}"
