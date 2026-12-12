#!/usr/bin/env python3
"""Competition entry generator for gourmet 3-ingredient recipe (duck, balsamic, salt)."""

from os import environ
from pathlib import Path

RECIPE_ENTRY = (
    "Duck breast rendered slow in a cold pan until glass-crisp, "
    "kissed with aged balsamic and flaky sea salt. Simple home ingredients, Michelin-star soul."
)

MAX_CHARACTER_LIMIT = 160


def generate_entry() -> None:
    assert len(RECIPE_ENTRY) <= MAX_CHARACTER_LIMIT, f"Entry exceeds {MAX_CHARACTER_LIMIT} characters!"
    assert len(RECIPE_ENTRY) > 0, "Entry cannot be empty!"

    output_directory = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)

    target_file = output_directory / "entry.txt"
    target_file.write_text(RECIPE_ENTRY, encoding="utf-8")
    target_file.chmod(0o644)

    print(f"Entry generated successfully. Length: {len(RECIPE_ENTRY)} characters.")


if __name__ == "__main__":
    generate_entry()
