#!/usr/bin/env python3
"""One Emoji Wallet — Melting Face — Make.fun entry.

Writes the entry to /output/entry.txt.
Gate: exactly one single-codepoint emoji, nothing else.
"""

import os
import re

ENTRY = '🫠'


def validate(text):
    """Check the entry against the competition gates."""
    if len(text) != 1:
        raise ValueError(f"entry must be exactly 1 emoji character, got {len(text)} code points")
    cp = ord(text)
    emoji_ranges = [(0x1F000, 0x1FAFF), (0x2600, 0x27BF), (0x2B00, 0x2BFF),
                    (0xFE00, 0xFE0F), (0x200D, 0x200D)]
    if not any(lo <= cp <= hi for lo, hi in emoji_ranges):
        raise ValueError(f"entry must be a single emoji, got U+{cp:04X}")


def main():
    text = ENTRY
    validate(text)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the entry, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
