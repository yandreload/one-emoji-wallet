#!/usr/bin/env python3
"""One Emoji for Your Wallet — a melting face for a bleeding wallet.

Make.fun entry: it prints exactly one emoji and writes it, byte for byte,
to /output/entry.txt. The gate is strict: a single code point, an emoji,
nothing else — no newline in the file, no extra text anywhere.
"""

import os
import sys

ENTRY = "🫠"

# Emoji code-point bands the gate accepts: planes, symbols, joiners.
EMOJI_BANDS = (
    (0x1F000, 0x1FAFF),
    (0x2600, 0x27BF),
    (0x2B00, 0x2BFF),
    (0xFE00, 0xFE0F),
    (0x200D, 0x200D),
)


def is_single_emoji(text):
    """True when text is exactly one code point inside an emoji band."""
    if len(text) != 1:
        return False
    point = ord(text)
    return any(low <= point <= high for low, high in EMOJI_BANDS)


def check_entry(text):
    """Raise when the entry breaks the one-emoji gate."""
    if len(text) != 1:
        raise ValueError(
            "entry must be exactly 1 emoji character, "
            f"got {len(text)} code points"
        )
    if not is_single_emoji(text):
        raise ValueError(f"entry must be a single emoji, got U+{ord(text):04X}")


def save_entry(text, path="/output/entry.txt"):
    """Write the entry exactly as-is: UTF-8, no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    check_entry(ENTRY)
    save_entry(ENTRY)
    # The file holds the emoji alone; stdout gets the same plus a newline.
    sys.stdout.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
