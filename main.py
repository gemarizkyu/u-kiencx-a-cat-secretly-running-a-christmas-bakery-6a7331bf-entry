#!/usr/bin/env python3
"""Humans Away: the night manager of the Christmas bakery.

Midnight in a snowbound bakery. The door sign says CLOSED and the
note under it explains everything: humans away. So the orange tabby
has taken the shift. Chef hat tilted, red apron dusted white, he
stands on a stool with one paw on the oven dial and a clipboard in
the other - gingerbread, mince pies, star cookies and the Christmas
pudding all ticked off, only the croissant tree left unchecked. The
floury paw prints across the counter give away his whole route, and
his wide eyes say he has just heard you come in.

The picture ships as entry.png next to this file. Running the
program checks that file (PNG signature, 1024x1024, under the 1 MiB
cap, closing IEND chunk) and copies it to the output folder as
entry.png, then checks the copy again. Standard library only: no
network, no model calls, no clock, no randomness, so every run
produces byte-identical output.

Local preview:  MAKEFUN_OUTPUT_DIR=out python3 main.py
The grader runs it with /output as the output directory. The
clipboard, the paw prints and the little "humans away" note are
the whole confession; the cat himself admits nothing.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
WIDTH = 1024
HEIGHT = 1024
SIZE_CAP = 1024 * 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"
IEND = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def check_png(path):
    """Return the byte count, or raise if the PNG breaks a cap."""
    blob = path.read_bytes()
    if len(blob) > SIZE_CAP:
        raise ValueError(f"{path.name} is {len(blob)} bytes, cap {SIZE_CAP}")
    if blob[:8] != SIGNATURE:
        raise ValueError(f"{path.name} does not start with the PNG signature")
    if blob[-12:] != IEND:
        raise ValueError(f"{path.name} does not end with the IEND chunk")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"{path.name} is {width}x{height}, want {WIDTH}x{HEIGHT}")
    return len(blob)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    before = check_png(PICTURE)
    target = out_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    after = check_png(target)
    if after != before:
        raise ValueError(f"copy is {after} bytes, source was {before}")
    print(f"wrote {target} ({after} bytes, {WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
