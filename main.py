#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single excuse line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

LINE = (
    "Sorry I'm late: a wedding party borrowed my umbrella for photos, "
    "then the photographer posed me in 23 shots as the groom's cousin."
)


def validate(line: str) -> None:
    """Mirror the sealed gate: UTF-8, 1-140 characters, not only space."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with a space")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-140")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # raises if the text cannot be UTF-8


def main() -> None:
    line = LINE
    validate(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
