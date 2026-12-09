#!/usr/bin/env python3
"""Write the entry text to the grader output directory.

Standard library only. Copies entry.txt byte for byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.txt"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT = OUT_DIR / "entry.txt"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # Fail loudly instead of silently shipping a wrong entry: the
    # grader only judges what lands in /output/entry.txt.
    if OUT.read_bytes() != SRC.read_bytes():
        raise RuntimeError("output does not match entry.txt")


if __name__ == "__main__":
    main()
