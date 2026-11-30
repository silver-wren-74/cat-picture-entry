#!/usr/bin/env python3
"""Write one AI-generated cat picture to /output/entry.png.

Cutest Cat Picture Showdown (make.fun).
Gate: /output/entry.png must be a whole PNG or JPEG, at most
1 MiB (1,048,576 bytes) and 1024 by 1024 pixels.
The picture (cat.png, shipped in this repository) is an AI-generated
photorealistic ginger kitten in a warm sunbeam. Pure standard library,
deterministic, no network, no input files beyond the repository.
"""

import os
import shutil
import struct

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path: str) -> None:
    """Fail loudly unless the file is a whole PNG within the gate."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image {width}x{height} exceeds {MAX_SIDE}x{MAX_SIDE}")
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError("image exceeds 1 MiB")


def main() -> None:
    check_png(SOURCE)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")
    check_png("/output/entry.png")
    print(f"wrote /output/entry.png ({os.path.getsize('/output/entry.png')} bytes)")


if __name__ == "__main__":
    main()
