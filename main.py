#!/usr/bin/env python3
"""Write one Friday-deploy line to /output/entry.txt (1-140 characters)."""

import os
from pathlib import Path

ENTRY = (
    "A Friday 5pm deploy hands your bug two unsupervised days with "
    "customers: a raccoon, bakery keys, no witnesses."
)


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUT")
    if override:
        return Path(override)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1-140 non-blank characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
