#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program.

Writes this entry's picture to /output/entry.png.

The picture is an original AI-generated portrait: one fluffy golden
retriever puppy, head tilted, big dark eyes, a gentle smile, a tiny
hand-knitted sunflower-yellow scarf, a small orange butterfly resting
on its nose, sitting in a sunlit meadow with soft blurred sunflowers
behind it at golden hour. One clear subject, centred, well lit, with
nothing distracting — built to the judge's brief, in its order:
a genuinely cute dog at the centre first, then charm, composition,
craft, and a fresh setting rather than a stock image.

The portrait ships in this repository as dog.png (832x832, under
1 MiB). This program copies it to the output path the grader reads
and verifies it first: a whole PNG, within the size and dimension
caps. Standard library only — no third-party packages, no network,
no files outside this repository.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path):
    """Return (width, height) from a PNG's IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("dog.png is not a whole PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("dog.png has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("missing dog.png next to main.py", file=sys.stderr)
        return 1

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print("dog.png is %d bytes, over the 1048576 cap" % size,
              file=sys.stderr)
        return 1

    width, height = png_dimensions(SOURCE)
    if width > MAX_SIDE or height > MAX_SIDE:
        print("dog.png is %dx%d, over the 1024x1024 cap" % (width, height),
              file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)

    # Verify the copy before reporting success: the grader reads
    # exactly this file, so a short or corrupt write must fail loudly
    # here instead of passing the gate as a broken image.
    with open(OUTPUT_PATH, "rb") as handle:
        written_bytes = handle.read()
    with open(SOURCE, "rb") as handle:
        source_bytes = handle.read()
    if written_bytes != source_bytes:
        print("copy mismatch: /output/entry.png differs from dog.png",
              file=sys.stderr)
        return 1

    written = len(written_bytes)
    print("wrote %s (%dx%d PNG, %d bytes)" % (OUTPUT_PATH, width, height,
                                              written))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
