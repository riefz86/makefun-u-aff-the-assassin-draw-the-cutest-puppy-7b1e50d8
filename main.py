"""Draw The Cutest Puppy.

A golden puppy drawn purely with basic Pillow primitives -- ellipses,
polygons, arcs and rounded rectangles -- on a peach background with
floating hearts. No fonts, no transforms, no file reads, no network.

The picture is drawn at 2048x2048 and downscaled to 1024x1024 with
LANCZOS so the edges stay smooth.

Pillow is vendored in this repository (vendor/, Pillow 13.0.0 .pyc) and
is inserted on sys.path before the import, because the grader image is
stock python:3.13-slim with no PIL installed.
"""

import os
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE / "vendor"))

from PIL import Image, ImageDraw

# Draw big, then downscale for smooth edges.
S = 2048
OUT = 1024

# Palette.
PEACH = (255, 214, 170)
PEACH_LIGHT = (255, 231, 204)
PEACH_DEEP = (255, 196, 140)
GOLD = (246, 198, 103)
GOLD_DARK = (217, 154, 69)
GOLD_LIGHT = (252, 214, 140)
CREAM = (253, 235, 200)
BROWN = (58, 42, 32)
PINK = (255, 143, 168)
PINK_SOFT = (255, 178, 193)
PINK_DEEP = (255, 107, 129)
RED = (230, 57, 70)
WHITE = (255, 255, 255)


def draw_heart(draw, cx, cy, s, color):
    """A heart from two circles and a downward triangle."""
    r = int(s * 0.36)
    draw.ellipse([cx - r - int(s * 0.30), cy - int(s * 0.28) - r,
                  cx - int(s * 0.30) + r, cy - int(s * 0.28) + r],
                 fill=color)
    draw.ellipse([cx + int(s * 0.30) - r, cy - int(s * 0.28) - r,
                  cx + int(s * 0.30) + r, cy - int(s * 0.28) + r],
                 fill=color)
    draw.polygon([(cx - int(s * 0.66), cy - int(s * 0.05)),
                  (cx + int(s * 0.66), cy - int(s * 0.05)),
                  (cx, cy + int(s * 0.78))], fill=color)


def draw_sparkle(draw, cx, cy, s, color):
    """A four-point star from two thin diamonds."""
    draw.polygon([(cx, cy - s), (cx + s // 4, cy - s // 4),
                  (cx + s, cy), (cx + s // 4, cy + s // 4),
                  (cx, cy + s), (cx - s // 4, cy + s // 4),
                  (cx - s, cy), (cx - s // 4, cy - s // 4)],
                 fill=color)


def draw_puppy(draw):
    """The puppy, centred, facing the viewer."""
    cx = S // 2

    # Body, a golden oval below the head.
    draw.ellipse([cx - 430, 1380, cx + 430, 1980], fill=GOLD)
    draw.ellipse([cx - 300, 1520, cx + 300, 1980], fill=GOLD_LIGHT)

    # Floppy ears, behind the head.
    draw.ellipse([cx - 560, 660, cx - 170, 1230], fill=GOLD_DARK)
    draw.ellipse([cx + 170, 660, cx + 560, 1230], fill=GOLD_DARK)
    draw.ellipse([cx - 480, 760, cx - 250, 1150], fill=(198, 132, 52))
    draw.ellipse([cx + 250, 760, cx + 480, 1150], fill=(198, 132, 52))

    # Head.
    draw.ellipse([cx - 520, 600, cx + 520, 1660], fill=GOLD)
    # Forehead tuft.
    draw.ellipse([cx - 120, 600, cx + 120, 780], fill=GOLD_LIGHT)

    # Red polka-dot bandana around the neck, under the chin.
    draw.polygon([(cx - 430, 1560), (cx + 430, 1560),
                  (cx, 1880)], fill=RED)
    for dx, dy in ((-300, 1620), (-140, 1660), (20, 1610),
                   (180, 1670), (320, 1620), (-60, 1740),
                   (120, 1760), (-210, 1720), (240, 1730)):
        draw.ellipse([cx + dx - 22, dy - 22, cx + dx + 22, dy + 22],
                     fill=WHITE)
    # Two fold lines from the bandana's top corners toward its tip.
    draw.line([(cx - 430, 1560), (cx - 120, 1760)], fill=(196, 38, 54),
              width=6)
    draw.line([(cx + 430, 1560), (cx + 120, 1760)], fill=(196, 38, 54),
              width=6)

    # Muzzle.
    draw.ellipse([cx - 250, 1180, cx + 250, 1500], fill=CREAM)

    # Big sparkly eyes.
    for ex in (cx - 300, cx + 300):
        draw.ellipse([ex - 115, 900, ex + 115, 1130], fill=WHITE)
        draw.ellipse([ex - 72, 950, ex + 72, 1100], fill=BROWN)
        draw.ellipse([ex - 38, 968, ex + 18, 1024], fill=WHITE)
        draw.ellipse([ex + 28, 1030, ex + 58, 1060], fill=WHITE)
    # Happy eyebrows.
    draw.arc([cx - 400, 800, cx - 200, 940], start=200, end=340,
             fill=GOLD_DARK, width=14)
    draw.arc([cx + 200, 800, cx + 400, 940], start=200, end=340,
             fill=GOLD_DARK, width=14)

    # Nose.
    draw.rounded_rectangle([cx - 95, 1210, cx + 95, 1310], radius=45,
                           fill=BROWN)
    draw.ellipse([cx - 55, 1222, cx - 5, 1258], fill=(120, 90, 80))
    # Mouth: two small arcs under the nose.
    draw.arc([cx - 110, 1300, cx, 1400], start=10, end=170,
             fill=BROWN, width=10)
    draw.arc([cx, 1300, cx + 110, 1400], start=10, end=170,
             fill=BROWN, width=10)

    # Pink tongue sticking out, over the bandana.
    draw.rounded_rectangle([cx - 75, 1380, cx + 75, 1620], radius=38,
                           fill=PINK)
    draw.ellipse([cx - 75, 1560, cx + 75, 1680], fill=PINK)
    draw.line([(cx, 1420), (cx, 1620)], fill=PINK_DEEP, width=8)

    # Blush cheeks.
    draw.ellipse([cx - 470, 1160, cx - 330, 1240], fill=PINK_SOFT)
    draw.ellipse([cx + 330, 1160, cx + 470, 1240], fill=PINK_SOFT)

    # Front paws at the bottom.
    draw.ellipse([cx - 380, 1840, cx - 120, 1990], fill=CREAM)
    draw.ellipse([cx + 120, 1840, cx + 380, 1990], fill=CREAM)
    for px in (cx - 290, cx - 200, cx + 200, cx + 290):
        draw.line([(px, 1900), (px, 1960)], fill=GOLD_DARK, width=8)


def main():
    img = Image.new("RGB", (S, S), PEACH)
    draw = ImageDraw.Draw(img)

    # Soft lighter blobs in the background.
    draw.ellipse([-260, -260, 620, 620], fill=PEACH_LIGHT)
    draw.ellipse([1428, 1428, 2308, 2308], fill=PEACH_LIGHT)
    draw.ellipse([1560, -200, 2248, 488], fill=PEACH_DEEP)
    draw.ellipse([-200, 1560, 488, 2248], fill=PEACH_DEEP)

    # Floating hearts around the puppy.
    for cx, cy, s, color in (
            (230, 330, 150, PINK_DEEP),
            (1810, 300, 120, PINK),
            (1650, 620, 90, PINK_SOFT),
            (330, 700, 100, PINK),
            (1860, 1000, 130, PINK_DEEP),
            (170, 1080, 105, PINK_SOFT),
            (1900, 1500, 95, PINK),
            (150, 1620, 120, PINK_DEEP)):
        draw_heart(draw, cx, cy, s, color)

    # Little sparkles between the hearts.
    for cx, cy, s in ((520, 240, 42), (1520, 200, 36), (1980, 700, 40),
                      (90, 700, 34), (1750, 1750, 44), (300, 1900, 38)):
        draw_sparkle(draw, cx, cy, s, WHITE)

    draw_puppy(draw)

    img = img.resize((OUT, OUT), Image.LANCZOS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, format="PNG")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
