#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value,
and why? Stdlib only, no network, no input files.
"""

import os

ENTRY = (
    "Gold: central banks bought ~1,000 tonnes a year for three years "
    "and never sell \u2014 a bid Bitcoin's ETF flows can't match; "
    "its risk is boredom."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
