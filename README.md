# Hello World (LEG-8, LEG-9, LEG-10)

Hello World em Python, sem dependências de runtime. Exibe uma saudação com o
nome, a data atual e a cidade/estado.

## Requisitos

- Python 3.9+

## Uso

Sem instalar o pacote:

```bash
PYTHONPATH=src python3 -m hello_world
PYTHONPATH=src python3 -m hello_world --name Legnar
PYTHONPATH=src python3 -m hello_world --name Legnar --date 2026-01-02
PYTHONPATH=src python3 -m hello_world --city Florianópolis/SC
```

Saída (exemplo com a data do dia):

```text
Hello, Vinicius! Today is 2026-12-08.
Location: Joinville/SC.
```

Opções:

- `-n, --name`: nome saudado (padrão: `Vinicius`). Nome vazio cai em `World`.
- `-d, --date`: data em `AAAA-MM-DD` (padrão: hoje, no fuso do sistema).
- `-c, --city`: cidade/estado (padrão: `Joinville/SC`). Valor vazio cai no padrão.

## Instalação (opcional)

```bash
python3 -m pip install .
hello-world
```

## Testes

Sem dependências externas, usando `unittest`:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Com `pytest` instalado, os mesmos testes também rodam via `pytest`.

## Estrutura

```text
src/hello_world/core.py   # lógica pura (greet)
src/hello_world/cli.py    # CLI com argparse
tests/                    # testes de unidade
```
