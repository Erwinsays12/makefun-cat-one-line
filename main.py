#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes one line (the tournament champion, chosen from a 24-candidate
pool spanning 8 humour mechanisms) to /output/entry.txt.

Deterministic: fixed text, no clock, no network, no randomness.
"""

import os
import sys

LINE = "Milo wakes me at 4:12 every morning by sitting on my face, then acts shocked that I'm awake."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
