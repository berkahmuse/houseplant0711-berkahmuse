#!/usr/bin/env python3
"""Write the houseplant's complaint to the entry file.

No randomness and no clock: every invocation emits identical bytes.
OUTPUT_DIR may relocate the result; otherwise /output is used.
"""

import os
import sys

LINE = (
    "Seven days dry: I've logged every wilt, the cactus will testify, "
    "and the fern's ready to spill to Plant Protective Services. Unlike you."
)


def acceptable(text):
    """Check the one-line, 1-280 character gate before writing."""
    if len(text) < 1 or len(text) > 280:
        return False
    if "\n" in text or "\r" in text:
        return False
    # Reject doubled spaces too, so the emitted line stays canonical.
    return bool(text.strip()) and text == text.strip() and "  " not in text


def main():
    if not acceptable(LINE):
        print("entry failed validation", file=sys.stderr)
        return 1
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(
        os.path.join(destination, "entry.txt"),
        "w",
        encoding="utf-8",
        newline="\n",
    ) as stream:
        stream.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
