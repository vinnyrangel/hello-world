"""Permite executar o pacote com ``python -m hello_world``."""

import sys

from hello_world.cli import main

if __name__ == "__main__":
    sys.exit(main())
