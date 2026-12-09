#!/usr/bin/env python3
"""Write one line for "Famous Last Words Before Prod Breaks" to /output/entry.txt.

The line is "Push the Fix Straight to Prod": one line an AI coding agent says right before breaking production. 134 characters,
inside the competition gate of 1-140 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """The migration ran clean on my laptop, so I pushed it straight to prod — and if it breaks, I'll just push the fix straight to prod too."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
