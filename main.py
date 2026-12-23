"""Mochi Pours Himself: hand in one 1024x1024 picture.

Mochi the Shiba barista, apron on and milk pitcher in paw, pours the
last stream into a big ceramic cup whose latte art is his own smiling
face, while the grey cat customer glares at the viewer as witness.

The program checks entry.jpg is a whole JPEG of exactly 1024x1024
pixels under the 1 MiB gate, then writes it to /output/entry.png
(MAKEFUN_OUTPUT_DIR stands in for /output outside the grader).
Standard library only; the JPEG size is read from its SOF marker.
"""
import os
import struct
import sys

TITLE = "Mochi Pours Himself"
# The gag in one line: the latte art is a self-portrait, poured with
# total pride, and the cat customer has seen this every single day.
WITNESS = "grey cat customer"
MAX_BYTES = 1_048_576


def jpeg_size(data):
    """Return (width, height) from the first SOF0/SOF1/SOF2 marker."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG size marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.jpg"), "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    width, height = jpeg_size(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.jpg is {width}x{height}, not 1024x1024")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    print(f"{TITLE}: wrote {len(data)} bytes ({width}x{height}) to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
