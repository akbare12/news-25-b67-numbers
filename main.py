#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261125.

Copies the pre-rendered front page (entry.png, drawn at build time by
gen.py with Pillow) into the grader's output directory. This program uses
only the Python standard library: the grader runs with no third-party
packages installed, so it must not import PIL, numpy or anything else
outside the standard library.
"""
import os
import shutil
import sys


def main():
    # The image is rendered at build time; at grade time we only copy it,
    # so the program stays deterministic and dependency-free.
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("wrote", dst, size, "bytes")
    if size > 1048576:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
