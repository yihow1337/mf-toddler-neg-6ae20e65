#!/usr/bin/env python3
"""Toddler's One-Line Negotiation -- make.fun entry.

Writes a single funny toddler negotiation line to entry.txt in the
output directory ($MAKEFUN_OUTPUT_DIR or /output). The output is
byte-for-byte identical on every run.
"""
import os

# The entry: one line a toddler says while stalling bedtime, reframing
# her own tantrum as an unfinished chore she still has to complete.
LINE = "I can't go to bed, I'm not done crying."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
