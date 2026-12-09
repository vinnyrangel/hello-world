# Hello World (LEG-8, LEG-9)

Hello World em Python, sem dependências de runtime. Exibe uma saudação com o
nome e a data atual.

## Requisitos

- Python 3.9+

## Uso

```bash
PYTHONPATH=src python3 -m hello_world
PYTHONPATH=src python3 -m hello_world --name Legnar
PYTHONPATH=src python3 -m hello_world --name Legnar --date 2026-01-02
```

Saída (exemplo com a data do dia):

```text
Hello, Vinicius! Today is 2026-12-07.
```

Opções:

- `-n, --name`: nome saudado (padrão: `Vinicius`). Nome vazio cai em `World`.
- `-d, --date`: data em `AAAA-MM-DD` (padrão: hoje, no fuso do sistema).

## Testes

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Estrutura

```text
src/hello_world/core.py   # lógica pura (greet)
src/hello_world/cli.py    # CLI com argparse
tests/                    # testes de unidade
```
