#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery.

Pure Python standard library only; no network, no randomness, no input
files. The output is deterministic: every run writes the same bytes.
"""

import os

LINE = "I kept one percent for three hours \u2014 that wasn't battery, that was my notice period."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
