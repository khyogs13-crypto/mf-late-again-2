#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written sentence: the program is
deterministic by design, so every run produces the same text.
"""

import os
import sys

EXCUSE = (
    "I was ready on time, but my toddler hid my car keys "
    "in the washing machine and pressed start."
)
# Verified 2026-12-09: 93 characters, one sentence, one line — inside the
# gate's 1..140 character window, and identical across repeated runs.


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
