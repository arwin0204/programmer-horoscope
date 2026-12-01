#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line programmer horoscope (at most 159 characters)
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

MAX_CHARS = 159  # gate: entry.txt must be 1 to 159 characters

HOROSCOPE = (
    "This week your code review passes without a single comment — "
    "which means nobody read it, and production will find out first."
)


def main() -> None:
    text = HOROSCOPE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line, no trailing newline: the gate counts every char.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
