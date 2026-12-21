"""Sec200 pro: thinking off, context on. Run detection and repair by default."""
from sec200_matrix import main

if __name__ == "__main__":
    raise SystemExit(main("both", preset=("pro", "off", "on")))
