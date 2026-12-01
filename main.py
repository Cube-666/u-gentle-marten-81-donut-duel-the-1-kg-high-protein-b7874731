#!/usr/bin/env python3
"""Fluffy High-Protein Donuts — make.fun "Donut Duel" entry (program/v1).

Writes the complete 1 kg high-protein donut recipe to /output/entry.txt,
exactly as the sealed scorer expects: one UTF-8 text of 1–1000 characters.
The recipe itself lives in recipe.txt beside this file so the text the
program emits is a single, reviewable source of truth.

Usage:
    python3 main.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Gate required by the sealed scorer: the entry must be a single UTF-8
# text of between 1 and 1000 characters, inclusive.
MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE_FILE = Path(__file__).resolve().parent / "recipe.txt"
OUTPUT_FILE = Path("/output/entry.txt")


def read_recipe() -> str:
    """Read the recipe text as UTF-8."""
    return RECIPE_FILE.read_text(encoding="utf-8")


def validate(recipe: str) -> None:
    """Enforce the 1–1000 character gate; fail loudly if outside."""
    length = len(recipe)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise ValueError(
            f"Recipe must be {MIN_CHARS}–{MAX_CHARS} characters, "
            f"got {length}."
        )
    # A bare whitespace-only blob would pass the length gate but is not a
    # real recipe — refuse to submit an empty-looking entry.
    if not recipe.strip():
        raise ValueError("Recipe must contain non-whitespace content.")


def write_output(recipe: str) -> None:
    """Create /output if needed and write the exact text to entry.txt."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(recipe, encoding="utf-8")


def main() -> int:
    recipe = read_recipe()
    validate(recipe)
    write_output(recipe)
    print(f"Wrote {len(recipe)} characters to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
