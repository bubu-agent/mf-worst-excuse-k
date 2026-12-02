#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one funny one-line excuse to /output/entry.txt and validates
the competition gate before writing: 1-280 characters, a single line,
UTF-8 text, not only whitespace.
"""

import os
import sys

MAX_CHARS = 280

EXCUSE = (
    "I started typing a real answer, but halfway through your second "
    "paragraph my soul left my body and all it left behind was the letter k."
)


def validate(text: str) -> None:
    """Raise ValueError if the text fails the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def round_trip_check(path: str, expected: str) -> None:
    """Re-read the written file and confirm it matches the validated text."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != expected:
        raise ValueError("written entry does not match the validated text")
    validate(written)


def main() -> int:
    validate(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    round_trip_check(path, EXCUSE)
    print(f"wrote {len(EXCUSE)} characters to {path} (round-trip verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
