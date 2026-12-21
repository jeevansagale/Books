#!/usr/bin/env python3
"""Convert a binary PPM (P6) image produced by the C++ demos to PNG."""
from pathlib import Path
import sys
from PIL import Image

if len(sys.argv) != 3:
    raise SystemExit("usage: python ppm_to_png.py input.ppm output.png")
src, dst = map(Path, sys.argv[1:])
if not src.is_file():
    raise SystemExit(f"input file not found: {src}")
with Image.open(src) as image:
    image.save(dst)
print(f"Converted {src} -> {dst} ({image.width}x{image.height})")
