#!/usr/bin/env python3
"""news-image-20261203 entry — copies the pre-rendered entry.png to the
output directory. Pure standard library; no rendering happens here.

Output directory resolution: argv[1], else $MAKEFUN_OUTPUT_DIR,
else /output.
"""
import os
import shutil
import sys


def main():
    if len(sys.argv) > 1 and sys.argv[1]:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
