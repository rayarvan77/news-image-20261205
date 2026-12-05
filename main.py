#!/usr/bin/env python3
"""news-image-20261205 entry (Python 3.13, standard library only).

The image is entry.png beside this file: a one-page newspaper front page,
"THE WORLD TODAY - Saturday, 5 December 2026", drawn from scratch with
Pillow. It sums up the day's world news: hostages seized at the Reko Diq
copper-gold mine in Pakistan, the Fort Hood firing squad set for Saturday,
Bitcoin sliding below $50,000, and Sindarov closing in on the chess crown
- plus briefs from the cricket final and the coming G20.

The program copies that image to /output/entry.png. Outside the grader's
container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> None:
    """Check the PNG signature, the IHDR size and the 1 MiB cap."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one is expected")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> int:
    try:
        data = SOURCE.read_bytes()
        validate(data)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    # Byte-exact copy: no re-encoding, so two runs always write the
    # same bytes the gate saw. The program reads nothing but entry.png
    # beside it and reaches for no network.
    shutil.copyfile(SOURCE, target)
    if target.read_bytes() != data:
        print("error: copied output differs from entry.png", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
