#!/usr/bin/env python3
"""Write the competition artifact to the output directory.

The entry is one funny one-line response from a GPS that has finally lost its
patience. The line lives in entry.txt next to this file; we read it, strip any
surrounding whitespace, and write exactly those UTF-8 bytes to entry.txt in the
output dir. No timestamps, randomness or env-dependent data: identical bytes on
every run.
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
