#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes one resignation line to /output/entry.txt.
Limit: 25 words.
"""

import os
import sys

# Exactly 25 words: the tenure and the can count make it a real
# resignation, and the cat keeps only the perk it actually valued.
MESSAGE = (
    "After 9 years, 4,380 cans, and zero promotions to outside, I resign "
    "effective immediately: the couch is yours, but the 3 a.m. zoomies remain mine."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) <= 25, f"entry is {len(line.split())} words, gate allows 25"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
