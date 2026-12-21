#!/usr/bin/env python3
"""Validate the dimensions and visible content of the two CPU graphics demos."""
from pathlib import Path
from PIL import Image

checks = [
    (Path("rasterizer.png"), (640, 420), 4_000),
    (Path("raytracer.png"), (320, 180), 20_000),
]
for path, expected_size, min_non_background in checks:
    if not path.is_file():
        raise SystemExit(f"FAIL: missing {path}")
    with Image.open(path) as image:
        image.load()
        if image.mode != "RGB":
            raise SystemExit(f"FAIL: {path} mode is {image.mode}, expected RGB")
        if image.size != expected_size:
            raise SystemExit(f"FAIL: {path} size is {image.size}, expected {expected_size}")
        colors = image.getcolors(maxcolors=1_000_000)
        if not colors:
            raise SystemExit(f"FAIL: {path} has too many unique colors for this validator")
        if len(colors) < 3:
            raise SystemExit(f"FAIL: {path} has only {len(colors)} distinct colors")
        pixel_counts = sorted((count for count, _ in colors), reverse=True)
        if pixel_counts[0] >= image.width * image.height - min_non_background:
            raise SystemExit(f"FAIL: {path} is mostly one flat color")
        print(f"{path}: RGB {image.width}x{image.height}; {len(colors)} colours; content check PASS")
print("Image output checks: PASS")
