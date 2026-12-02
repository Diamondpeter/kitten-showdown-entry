"""Kitten Showdown entry: write our kitten picture to /output/entry.png.

The picture (kitten.jpg, shipped in this repo) shows a tiny ginger kitten
on a sunny windowsill reaching for a soap bubble. This program simply
copies that picture to the output path the judge reads.
"""

import os
import shutil
import struct

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.jpg")
OUTPUT = "/output/entry.png"

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def _jpeg_dimensions(path):
    """Read width/height from a JPEG header without any extra dependency."""
    with open(path, "rb") as fh:
        data = fh.read(2)
        if data != b"\xff\xd8":
            raise ValueError("not a JPEG")
        while True:
            marker = fh.read(2)
            if len(marker) < 2 or marker[0] != 0xFF:
                raise ValueError("bad JPEG marker")
            if marker[1] in (0xC0, 0xC1, 0xC2):
                fh.read(3)
                height, width = struct.unpack(">HH", fh.read(4))
                return width, height
            length = struct.unpack(">H", fh.read(2))[0]
            fh.seek(length - 2, 1)


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)
    size = os.path.getsize(OUTPUT)
    width, height = _jpeg_dimensions(OUTPUT)
    assert size <= MAX_BYTES, f"output {size} bytes exceeds {MAX_BYTES}"
    assert width <= MAX_DIM and height <= MAX_DIM, (
        f"output {width}x{height} exceeds {MAX_DIM}x{MAX_DIM}"
    )
    print(f"Wrote {OUTPUT} ({size} bytes, {width}x{height}) — gate OK")


if __name__ == "__main__":
    main()
