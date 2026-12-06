#!/usr/bin/env python3
"""Write the one-emoji market read to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is written verbatim, exactly one emoji, with no trailing newline.
"""
import os
from pathlib import Path

ENTRY = "🩸"

OUTPUT_FILE = "entry.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_FILE).write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
