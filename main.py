#!/usr/bin/env python3
"""Sum up 4 December 2026's world news in one image.

Deterministic, offline entry for make.fun bounty
news-image-20261204.

The image is shipped in this repository as entry.png
(1024x1024 PNG, 778,354 bytes, under the 1 MiB limit).
This program only copies those exact bytes to
/output/entry.png, so running it twice writes the
same bytes both times. No network, no randomness,
no files outside this repository.
"""
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST = Path("/output/entry.png")


def main() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print(f"Wrote {DEST} ({DEST.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
