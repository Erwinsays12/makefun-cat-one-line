#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes one line (the tournament champion, chosen from a 24-candidate
pool spanning 8 humour mechanisms) to /output/entry.txt.

Deterministic: fixed text, no clock, no network, no randomness.
"""

import os
import sys

LINE = "Milo wakes me at 4:12 every morning by sitting on my face, then acts shocked that I'm awake."

MAX_LINE_LENGTH = 200  # cap kompetisi program/v1: satu baris, maks 200 karakter


def normalize_line(text: str) -> str:
    """Normalisasi whitespace dan validasi panjang baris sebelum menulis.

    Satu baris: buang spasi ujung, ratakan whitespace internal jadi satu
    spasi, lalu tolak bila kosong atau melewati cap 200 karakter.
    """
    normalized = " ".join(text.split())
    if not normalized:
        raise ValueError("entry line must not be empty")
    if len(normalized) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(normalized)} chars, exceeds "
            f"the {MAX_LINE_LENGTH}-char cap"
        )
    return normalized


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = normalize_line(LINE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
