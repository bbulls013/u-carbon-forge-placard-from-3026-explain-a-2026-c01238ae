#!/usr/bin/env python3
"""Placard from 3026 — writes a single museum wall card to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Robot vacuum with self-emptying base (Roomba i7+, 2026): a low plastic "
    "disc that mapped each room, ate dust and crumbs by wandering into "
    "furniture, then returned to its dock to vomit into a paper bag, often "
    "with a cat seated on top as passenger."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
