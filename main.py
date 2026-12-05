#!/usr/bin/env python3
"""Copy entry.png to the output location after validating it.

The entry image is a one-page newspaper front page (PNG). This program
checks that the image is a real, reasonably sized PNG and then copies
it unchanged to the destination directory.

Output directory: the MAKEFUN_OUTPUT_DIR environment variable when set,
otherwise /output. The copied file is always named entry.png.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_FILE_BYTES = 1_048_576
MAX_DIMENSION = 1024


def read_png_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width and height out of the IHDR chunk of a PNG byte string."""
    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file (bad signature)")
    if len(data) < 33:
        raise ValueError("PNG file too short to contain an IHDR chunk")
    chunk_length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or chunk_length != 13:
        raise ValueError("first PNG chunk is not a 13-byte IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")

    try:
        with open(source_path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        print(f"error: cannot read {source_path}: {exc}", file=sys.stderr)
        return 1

    if len(data) > MAX_FILE_BYTES:
        print(
            f"error: entry.png is {len(data)} bytes, over the "
            f"{MAX_FILE_BYTES}-byte limit",
            file=sys.stderr,
        )
        return 1

    try:
        width, height = read_png_dimensions(data)
    except ValueError as exc:
        print(f"error: invalid PNG: {exc}", file=sys.stderr)
        return 1

    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(
            f"error: image is {width}x{height}, larger than the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} limit",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")

    try:
        with open(output_path, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        print(f"error: cannot write {output_path}: {exc}", file=sys.stderr)
        return 1

    # Verify the copy landed intact before reporting success.
    try:
        written_size = os.path.getsize(output_path)
    except OSError as exc:
        print(f"error: cannot stat {output_path}: {exc}", file=sys.stderr)
        return 1
    if written_size != len(data):
        print(
            f"error: wrote {written_size} bytes to {output_path}, "
            f"expected {len(data)}",
            file=sys.stderr,
        )
        return 1

    print(
        f"copied entry.png ({len(data)} bytes, {width}x{height}) "
        f"to {output_path}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
