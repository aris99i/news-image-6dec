#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 6 December's world news in one
image" (news-image-20261206).

The repository holds the finished front page as entry.png, drawn fresh in the
building session: THE WORLD — Sunday, 6 December 2026, led by the Army's
firing-squad execution of Fort Hood gunman Nidal Hasan, with the Jikeng tunnel
fire in China, the killing of Hamas military chief Nafez Sabih, the Saudi-Houthi
escalation, Schumer's retirement, the Russian strikes on Kyiv, and the day's
smaller wires: Iran's Hormuz tanker claim, the Nvidia grilling, Papua's toll.

This program copies that image to the output directory. It uses only the Python
standard library and writes the same bytes on every run. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def picture_size(path):
    """Width and height of a PNG or JPEG from its first bytes, else None."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    if head[:2] != b"\xff\xd8":
        return None
    with open(path, "rb") as fh:
        data = fh.read(65536)
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker in (0x01,) or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def main():
    problems = []
    size = os.path.getsize(SRC)
    dims = picture_size(SRC)
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        problems.append("entry.png is neither a PNG nor a JPEG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(f"entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})")
    if problems:
        for line in problems:
            print(f"main.py: gate refuses entry.png: {line}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"main.py: copied entry.png ({size:,} bytes, {dims[0]}x{dims[1]}) "
          f"to {DST}")


if __name__ == "__main__":
    main()
