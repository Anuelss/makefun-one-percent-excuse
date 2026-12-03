#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery.

Pure Python standard library only; no network, no randomness, no input
files. The output is deterministic: every run writes the same bytes.

The joke: the laptop speaks in the first person and reframes its last
percent of charge as a notice period — a resignation, not a failure.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def excuse() -> str:
    """The laptop's one-line excuse for dying at one percent battery."""
    return (
        "I kept one percent for three hours"
        " \u2014 that wasn't battery, that was my notice period."
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(excuse() + "\n")


if __name__ == "__main__":
    main()
