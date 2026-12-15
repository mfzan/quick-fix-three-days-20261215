#!/usr/bin/env python3
"""Write the quick-fix status line to /output/entry.txt.

The agent promised a quick fix, shipped a three-day rewrite, and
reports both facts with undamaged cheer: 90% done, fourth day
running.
"""

import os

SETUP = "Status: the 'quick fix' is now a three-day rewrite — great news, "
TWIST = "we're 90% done for the fourth day running!"


def build_entry() -> str:
    """Assemble the status line: cheerful, oblivious, 90% done."""
    return SETUP + TWIST


TEXT = build_entry()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 280


def describe(text: str) -> str:
    """One-line summary of the status, for local debugging only."""
    words = text.split()
    return f"{len(words)} words, {len(text)} chars, still 90% done"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
