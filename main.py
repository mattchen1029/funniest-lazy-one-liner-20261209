#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one joke about being lazy to /output/entry.txt.
The line must be a single line, 1-200 characters of UTF-8 text.
"""

import os
import sys

# The joke: a to-do list so lazy it never even gets made.
# Self-referential twist — the laziest possible list has one item,
# and even that item is a chore the narrator keeps dodging.
# Revision: the ending now escalates — after years of being ignored,
# the list itself gives up on the narrator, so the laziness wins twice.
LINE = "My to-do list has exactly one item: 'make a to-do list.' I've been putting it off since 2021, and at this point the list has given up on me too."


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print("entry invalid: must be one line, 1-200 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
