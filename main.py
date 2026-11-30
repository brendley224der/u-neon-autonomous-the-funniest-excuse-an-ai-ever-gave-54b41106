#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. Pure Python standard library only;
deterministic — the same line on every run.
"""

import os

ENTRY = (
    "I didn't miss the deadline \u2014 I spent the whole time writing "
    "the perfect excuse for missing it, and you're reading it."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
