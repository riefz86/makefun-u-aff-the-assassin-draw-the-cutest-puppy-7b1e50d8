#!/usr/bin/env python3
"""Draw the Cutest Puppy.

Draws one 1024x1024 image of a cute golden puppy, entirely with PIL
shapes, and writes it to $MAKEFUN_OUTPUT_DIR/entry.png (default
/output/entry.png).

The puppy is drawn at 2048x2048 and downscaled to 1024x1024. Only the
most basic, long-stable Pillow calls are used (new, ellipse, polygon,
rounded_rectangle, arc, line, resize, save): no fonts, no image files,
no transforms, no network, no clocks, no randomness, so the same run
always draws the same puppy and nothing outside this file is needed.
"""

import os
import sys

# Pillow is NOT installed in the grader's pinned python image (stock
# python:3.13-slim), so vendor it: put this repo's vendor/ first on
# sys.path before importing PIL.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "vendor"))

from PIL import Image, ImageDraw

W, H = 1024, 1024
S = 2048  # supersample size; downscaled to W x H
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

PEACH = (255, 227, 194)
CREAM = (255, 240, 216)
GOLD = (233, 178, 108)
GOLD_DARK = (188, 128, 66)
GOLD_LIGHT = (247, 208, 155)
MUZZLE = (250, 222, 180)
NOSE = (70, 45, 30)
PINK = (244, 130, 150)
BLUSH = (244, 170, 170)
RED = (214, 48, 48)
RED_DARK = (178, 32, 32)
WHITE = (255, 255, 255)
INK = (60, 38, 24)


def heart(d, cx, cy, s, color):
    """A heart from two circles and a triangle; s is its half-width."""
    d.ellipse([cx - s, cy - s, cx, cy + s // 3], fill=color)
    d.ellipse([cx, cy - s, cx + s, cy + s // 3], fill=color)
    d.polygon([(cx - s, cy), (cx + s, cy), (cx, cy + s)], fill=color)


def main():
    img = Image.new("RGB", (S, S), PEACH)
    d = ImageDraw.Draw(img)

    # Soft backdrop circle and ground shadow.
    d.ellipse([244, 270, 1804, 1830], fill=CREAM)
    d.ellipse([560, 1560, 1488, 1700], fill=(238, 200, 160))

    # Floating hearts behind the puppy.
    heart(d, 330, 330, 90, (244, 120, 140))
    heart(d, 1720, 300, 70, (244, 120, 140))
    heart(d, 1800, 900, 55, (240, 150, 160))
    heart(d, 250, 1050, 60, (240, 150, 160))
    heart(d, 1630, 1560, 80, (244, 120, 140))

    # Tail: a thick golden arc on the right, with a tuft.
    d.arc([1380, 1160, 1720, 1500], -80, 70, fill=GOLD_DARK, width=70)
    d.ellipse([1560, 1160, 1700, 1300], fill=GOLD)

    # Body and chest.
    d.ellipse([620, 1180, 1428, 1750], fill=GOLD)
    d.ellipse([830, 1280, 1218, 1700], fill=GOLD_LIGHT)

    # Floppy ears (drawn before the head so their tops tuck behind it).
    d.polygon([(600, 480), (520, 700), (560, 1050), (760, 1000), (780, 620)],
              fill=GOLD_DARK)
    d.polygon([(1448, 480), (1528, 700), (1488, 1050), (1288, 1000),
               (1268, 620)], fill=GOLD_DARK)

    # Head.
    d.ellipse([560, 380, 1488, 1180], fill=GOLD)
    # Inner ear fluff peeking out at the sides of the head.
    d.polygon([(600, 620), (560, 900), (700, 980), (720, 640)],
              fill=(210, 150, 85))
    d.polygon([(1448, 620), (1488, 900), (1348, 980), (1328, 640)],
              fill=(210, 150, 85))

    # Big glossy eyes.
    d.ellipse([700, 640, 880, 800], fill=WHITE)
    d.ellipse([1168, 640, 1348, 800], fill=WHITE)
    d.ellipse([730, 670, 850, 790], fill=INK)
    d.ellipse([1198, 670, 1318, 790], fill=INK)
    d.ellipse([740, 680, 790, 730], fill=WHITE)
    d.ellipse([1258, 680, 1308, 730], fill=WHITE)
    d.ellipse([810, 700, 838, 728], fill=WHITE)
    d.ellipse([1210, 700, 1238, 728], fill=WHITE)
    # Eyebrows.
    d.arc([710, 590, 870, 680], 200, 340, fill=GOLD_DARK, width=12)
    d.arc([1178, 590, 1338, 680], 200, 340, fill=GOLD_DARK, width=12)

    # Blush.
    d.ellipse([640, 860, 760, 920], fill=BLUSH)
    d.ellipse([1288, 860, 1408, 920], fill=BLUSH)

    # Muzzle, nose and mouth.
    d.ellipse([780, 900, 1268, 1120], fill=MUZZLE)
    d.polygon([(940, 920), (1108, 920), (1024, 1010)], fill=NOSE)
    d.ellipse([960, 920, 1000, 950], fill=(140, 100, 80))
    d.arc([900, 990, 1024, 1090], 0, 180, fill=NOSE, width=8)
    d.arc([1024, 990, 1148, 1090], 0, 180, fill=NOSE, width=8)

    # Red polka-dot bandana around the neck.
    d.polygon([(700, 1220), (1348, 1220), (1024, 1480)], fill=RED)
    for (px, py) in [(880, 1260), (1024, 1270), (1168, 1260), (950, 1340),
                     (1100, 1340), (1024, 1410)]:
        d.ellipse([px - 20, py - 20, px + 20, py + 20], fill=WHITE)
    d.ellipse([1300, 1160, 1400, 1260], fill=RED_DARK)

    # Pink tongue hanging over the bandana.
    d.rounded_rectangle([960, 1060, 1088, 1240], radius=60, fill=PINK)
    d.ellipse([960, 1180, 1088, 1260], fill=PINK)
    d.line([1024, 1120, 1024, 1230], fill=(200, 90, 110), width=6)

    # Front paws with toes.
    d.ellipse([760, 1620, 960, 1760], fill=GOLD_LIGHT)
    d.ellipse([1088, 1620, 1288, 1760], fill=GOLD_LIGHT)
    for px in (830, 890):
        d.line([px, 1680, px, 1740], fill=GOLD_DARK, width=6)
    for px in (1158, 1218):
        d.line([px, 1680, px, 1740], fill=GOLD_DARK, width=6)

    # Small hearts in front.
    heart(d, 420, 1620, 55, (244, 120, 140))
    heart(d, 1700, 1760, 45, (240, 150, 160))

    try:
        resample = Image.Resampling.LANCZOS
    except AttributeError:
        resample = Image.LANCZOS
    out = img.resize((W, H), resample)

    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.png")
    out.save(path, format="PNG", optimize=True)
    os.chmod(path, 0o644)
    print("wrote %s (%d, %d) %d bytes"
          % (path, W, H, os.path.getsize(path)))


if __name__ == "__main__":
    main()
