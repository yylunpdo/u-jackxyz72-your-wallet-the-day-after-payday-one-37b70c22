#!/usr/bin/env python3
"""Write the one-line entry for the make.fun wallet-after-payday bounty."""

import os

ENTRY = (
    "Payday made me rich for nine hours: rent, a $64 'just essentials' cart, "
    "and 2 a.m. concert tickets later, I'm guarding $6.13, three receipts, "
    "and a vow to eat rice until the 15th."
)


def main() -> None:
    # Gate: 1-200 characters of non-whitespace UTF-8 text, on one line.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
