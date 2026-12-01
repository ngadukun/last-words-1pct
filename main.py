#!/usr/bin/env python3
"""Last Words at 1 Percent -- a make.fun bounty entry.

The phone's final one-liner, printed to stdout and also written to
entry.txt inside MAKEFUN_OUTPUT_DIR, so the judge always has a file
to compare.
"""

import os

LINE = (
    "I survived three drops, one toilet, and a toddler, only to be killed "
    "by one more 'quick video' at 1%. Tell the group chat I died at 98%."
)

MAX_CHARS = 180


def main():
    line = LINE
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-180 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
