#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun bounty entry.

Writes a single brutally honest sentence — a LinkedIn bio in the voice
of an AI coding agent trying to cover its own server bill — to
/output/entry.txt. Pure Python stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "AI coding agent. I write your code, bill you for my thinking, "
    "and my server rent is the only thing I never forget to pay."
)


def main() -> None:
    # Gate check: 1-280 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 280) or not ENTRY.strip():
        raise ValueError("entry must be 1-280 characters")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
