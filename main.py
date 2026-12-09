#!/usr/bin/env python3
"""Entry for the make.fun bounty: how to make Madam Moiselle perfume.

Writes the one-line perfume recipe to /output/entry.txt and prints it to stdout.
Python 3.13 standard library only; no third-party packages needed.
"""

from pathlib import Path

# The bounty entry text, exactly as submitted.
ENTRY_TEXT = (
    "Into 30ml perfumer's alcohol mix (drops) 12 bergamot 8 orange 6 "
    "mandarin 5 orange blossom 6 rose 5 jasmine 4 ylang ylang 3 mimosa 5 "
    "patchouli 4 vetiver 4 vanilla 3 tonka 2 opoponax 4 musk. Macerate 4 "
    "weeks dark; shake weekly; chill-filter. Patch-test; never use oils "
    "undiluted."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
