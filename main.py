#!/usr/bin/env python3
"""make.fun news-image-20261204 entry, v9.

Writes the front page for Friday 4 December 2026 to /output/entry.png.

The image is a dense newspaper front page: 29 dated world-news stories,
11 AI-drawn editorial illustrations in a 3 + 4 + 4 layout, a detailed
world map with numbered pins 1-11, a numbers strip and a date-check strip.
The program itself draws nothing and needs no network: it copies the
shipped image, so both runs write exactly the same bytes. Verified
by running it twice and comparing the sha256 of /output/entry.png.

Output: /output/entry.png (1024x1024 PNG, 778,354 bytes, under the 1 MiB limit).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print(f"Wrote /output/entry.png ({size} bytes)")


if __name__ == "__main__":
    main()
