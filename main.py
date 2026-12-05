#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry (program/v1).

Writes one line (at most 280 characters) promoting Indonesia to the
world to /output/entry.txt, where the sealed gate scorer reads it.

The line is a fixed, hand-written string: the program's job is to emit
it byte-identically and to self-check it against the gate before
writing — UTF-8 text, 1 to 280 characters, not only whitespace, a
single line, no trailing newline.
"""

import os
import sys

LINE = (
    "Swim with manta rays in Raja Ampat at dawn, climb Bromo above a sea "
    "of clouds by noon, eat sate off a smoky street grill for a dollar at "
    "night \u2014 Indonesia packs three lifetimes into one week. "
    "Book the flight."
)


def main() -> int:
    text = LINE
    # Self-check against the gate before writing anything.
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(f"error: entry is {len(text)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry must not start or end with whitespace",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Verify the file on disk is byte-identical to the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: written bytes differ from the line", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars, {len(written)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
