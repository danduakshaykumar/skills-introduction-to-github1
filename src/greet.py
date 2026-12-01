#!/usr/bin/env python3
"""Small runnable example: greet one or more names.

Usage:
    python3 src/greet.py
    python3 src/greet.py Ada Grace
"""

from __future__ import annotations

import sys


def greet(names: list[str]) -> list[str]:
    """Return one greeting line per name, defaulting to "world"."""
    return [f"Hello, {name}!" for name in (names or ["world"])]


def main(argv: list[str]) -> int:
    for line in greet(argv[1:]):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
