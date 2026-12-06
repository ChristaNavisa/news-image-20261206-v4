#!/usr/bin/env python3
"""Sunday 6 December 2026 front page (V4 rebuild).

The page is rendered in the build session by paint.py (PIL) into
entry.png: a broadsheet with a masthead, a numbers strip, a UTC strip,
4 lead stories + 8 small stories with 12 drawn scenes, a world map,
an ALSO list of 19 more stories, and a DATE CHECK footer. Every story
happened or was first reported on Sunday 6 December 2026; the F-16
loss (Fri 4 Dec) appears only in the footer date-check.

This program is standard library only: it validates the PNG magic of
the bundled entry.png and copies it to $MAKEFUN_OUTPUT_DIR/entry.png.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as f:
        magic = f.read(8)
    if magic != PNG_MAGIC:
        sys.exit("entry.png is not a PNG")
    shutil.copyfile(SRC, dst)
    if os.path.getsize(dst) != os.path.getsize(SRC):
        sys.exit("entry.png copy is incomplete")
    print("wrote", dst)


if __name__ == "__main__":
    main()
