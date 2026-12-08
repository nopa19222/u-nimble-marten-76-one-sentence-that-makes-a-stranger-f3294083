#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes the entry to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

SENTENCE = (
    "Your laugh just escaped in public, and instead of apologizing "
    "you should know it mended something in a stranger's day "
    "that had been broken since breakfast."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
