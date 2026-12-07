#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text - the cat's name and the real reason
behind it - to /output/entry.txt, as the competition requires.
"""

import os

MAX_CHARS = 280

ENTRY = (
    "Alarm \u2014 because he climbs onto my chest at 4 a.m. every morning "
    "and yowls until I feed him, and my phone alarm has never once "
    "beaten him to it."
)


def validate(text: str) -> str:
    """One line of plain UTF-8 text, 1-280 characters, nothing else."""
    text = text.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 characters")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
