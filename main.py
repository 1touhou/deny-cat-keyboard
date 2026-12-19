#!/usr/bin/env python3
"""Deliver the keyboard-cat picture to the grader's output folder.

The joke needs no explanation beyond the frame itself, so this script
stays deliberately boring: locate the bundled PNG, sanity-check its
header and dimensions, copy it out, then read the copy back to prove
nothing was mangled on the way.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_EDGE = 1024
MAX_BYTES = 1024 * 1024


def read_dimensions(blob):
    """Pull width and height out of the IHDR chunk."""
    if len(blob) < 24 or not blob.startswith(PNG_MAGIC):
        raise ValueError("file does not start with a PNG signature")
    if blob[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1

    payload = source.read_bytes()
    width, height = read_dimensions(payload)
    if (width, height) != (EXPECTED_EDGE, EXPECTED_EDGE):
        print(f"expected 1024x1024, got {width}x{height}", file=sys.stderr)
        return 1
    if len(payload) > MAX_BYTES:
        print(f"image is {len(payload)} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    destination.write_bytes(payload)

    echoed = destination.read_bytes()
    if echoed != payload:
        print("copied file does not match the bundled original", file=sys.stderr)
        return 1

    digest = hashlib.sha256(payload).hexdigest()
    print(f"wrote {destination}")
    print(f"size {width}x{height}, {len(payload)} bytes")
    print(f"sha256 {digest}")
    print("the cat denies everything")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
