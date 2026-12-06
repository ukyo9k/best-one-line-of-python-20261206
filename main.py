#!/usr/bin/env python3
"""Write the Best One Line of Python entry to the output directory.

The entry is a single Python expression that prints a Sierpinski
triangle using one bitwise test. This script keeps the entry as a
constant, validates it, and writes it verbatim to entry.txt.
"""

import os

ENTRY = "print('\\n'.join(''.join('#' if x&y==x else ' ' for x in range(32)) for y in range(32)))"

MAX_ENTRY_CHARS = 500


def validate(entry):
    """Check the entry is a non-empty single submission of sane length."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(entry) <= MAX_ENTRY_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_ENTRY_CHARS)
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    return entry


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote %s (%d chars)" % (path, len(entry)))


if __name__ == "__main__":
    main()
