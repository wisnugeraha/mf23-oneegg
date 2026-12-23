#!/usr/bin/env python3
"""Write a single plain-text breakfast upgrade line to /output/entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "Fry one egg in chilli crisp until the edges go lacy-crisp and the "
    "yolk stays runny; spoon the fiery oil over the top and mop up "
    "every golden drop with hot toast."
)


def output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        target = Path(sys.argv[1])
        return target if target.suffix == ".txt" else target / "entry.txt"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def check(line: str) -> None:
    assert len(line) < 180, f"line too long: {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert "#" not in line and "http" not in line.lower(), "no hashtags or URLs"


def main() -> None:
    check(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
