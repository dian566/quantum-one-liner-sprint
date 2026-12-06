#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny quantum-themed line to /output/entry.txt.

One line, 1-280 characters: something a quantum computer would say, or a joke
about superposition, entanglement, or Schrodinger's cat. No physics lecture
inside the joke — just the punchline.
"""

import argparse
import os
import unicodedata

ENTRY = "Schrödinger's cat reviewed my code: it's both a bug and a feature until someone opens the PR."
MAX_LEN = 280


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 280 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if any(unicodedata.category(ch).startswith("C") for ch in entry):
        raise ValueError("entry must not contain control characters")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    parser = argparse.ArgumentParser(description="Write the quantum one-liner to /output/entry.txt")
    parser.add_argument("--print", action="store_true", help="print the line instead of writing the file")
    args = parser.parse_args()
    entry = validate(ENTRY)
    if args.print:
        print(f"{entry} ({len(entry)} chars)")
        return
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
