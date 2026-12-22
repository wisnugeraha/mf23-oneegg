#!/usr/bin/env python3
"""Write a single plain-text breakfast upgrade line to /output/entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "Fry one egg in chilli crisp until the edges turn lacy and crisp, "
    "yolk still runny; spoon the hot chilli oil over it and mop up "
    "every golden, fiery drop with toast."
)


def output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        target = Path(sys.argv[1])
        return target if target.suffix == ".txt" else target / "entry.txt"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
