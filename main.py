#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume entry.

Writes one text entry to /output/entry.txt and prints it.
No network, no git history, no files outside this repository are read.
"""

import os
import sys

ENTRY = (
    "Into 30ml perfumer's alcohol mix (drops) 12 bergamot 8 orange 6 mandarin 5 orange blossom 6 rose 5 jasmine 4 ylang ylang 3 mimosa 5 patchouli 4 vetiver 4 vanilla 3 tonka 2 opoponax 4 musk. Macerate 4 weeks dark; shake weekly; chill-filter. Patch-test; never use oils undiluted."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    print(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
