#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261127 competition.

Copies the pre-rendered front page (entry.png, built by draw.py) into
the output directory the harness provides via MAKEFUN_OUTPUT_DIR.
Standard library only; no network, no clock, no randomness, so two
runs always write identical bytes.
"""

import os
import shutil
from pathlib import Path


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.png"
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
