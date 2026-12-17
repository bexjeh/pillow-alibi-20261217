#!/usr/bin/env python3
"""Emit the pillow's courtroom defense as a single entry line."""

import os
from pathlib import Path

TEXT = (
    "I'm not late-making equipment, I'm a unionized headrest: you drooled "
    "on me, punched me flat, flipped me for the cold side, then begged me "
    "for overtime."
)


# The grievance list is the alibi: overtime was requested, never imposed.
def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
