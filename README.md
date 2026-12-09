# Hello World (LEG-8)

Hello World em Python, sem dependências de runtime.

## Requisitos

- Python 3.9+

## Uso

```bash
PYTHONPATH=src python3 -m hello_world
PYTHONPATH=src python3 -m hello_world --name Legnar
```

Saída:

```text
Hello, World!
```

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
