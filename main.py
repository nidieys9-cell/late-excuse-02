#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single-line App Store style description of LateAgain, a
late-excuse generator app, to $ENTRY_OUTPUT (default /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "LateAgain turns oversleeping into a boss-ready excuse in 10 seconds: "
    "pick your manager, tone, and commute, tap to copy, send. "
    "Download before your next alarm."
)


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if len(text.encode("utf-8")) > 500:
        raise ValueError("entry exceeds the 500-character gate in UTF-8 bytes")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main():
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(output_path, "rb") as f:
        raw = f.read()
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        raise ValueError("entry file must not end with a newline")
    written = raw.decode("utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("read-back does not match entry")
    print(written)
    print(f"characters: {len(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
