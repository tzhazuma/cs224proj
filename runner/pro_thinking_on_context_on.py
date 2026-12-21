"""Sec200 pro: thinking on, context on. Run detection and repair by default."""
from sec200_matrix import main

if __name__ == "__main__":
    raise SystemExit(main("both", preset=("pro", "on", "on")))
