#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single-line roast of the Go programming language to
/output/entry.txt. The text is a fixed constant, so every run
produces byte-identical output.
"""

import os

ENTRY = (
    "Go turned error handling into a copy-paste exercise: "
    "half your code is if err != nil, "
    "the other half is pretending that's a design choice"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    # Enforce the competition gate before writing: 1-160 characters,
    # a single line, and not whitespace-only.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
