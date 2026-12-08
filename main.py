#!/usr/bin/env python3
"""JAMCOIN — the one-line memecoin pitch.

Writes a single sentence pitching JAMCOIN, the official currency of the
third-floor office photocopier, to /output/entry.txt.
"""

import os

ENTRY = (
    "JAMCOIN is the official currency of the third-floor photocopier, "
    "which has jammed on every document since 2019 and only "
    "accepts payment in JAMCOIN."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
