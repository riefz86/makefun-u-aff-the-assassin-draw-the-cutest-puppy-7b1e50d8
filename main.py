#!/usr/bin/env python3
"""Draw the Cutest Puppy — entry for make.fun bounty
u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8

Draws ONE cute puppy image entirely with code (PIL shapes, pixels and
procedural drawing — no photo, no copied artwork) and writes it to
/output/entry.png. The gate requires a whole PNG or JPEG of at most
1 MiB and 1024 by 1024 pixels.

The puppy: a golden pup with big round eyes, floppy ears, a pink tongue
and a red polka-dot bandana, drawn supersampled at 2048 and downscaled
to 1024 for smooth edges.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor; final image is 1024x1024
W = 1024 * S
H = 1024 * S

CREAM = (255, 244, 224, 255)
FUR = (242, 193, 132, 255)
FUR_DARK = (214, 154, 84, 255)
EAR = (176, 122, 62, 255)
EAR_INNER = (222, 164, 110, 255)
MUZZLE = (255, 243, 224, 255)
NOSE = (196, 90, 92, 255)
TONGUE = (242, 139, 155, 255)
TONGUE_DARK = (226, 110, 130, 255)
EYE = (46, 32, 26, 255)
BLUSH = (244, 150, 130, 90)
BANDANA = (228, 87, 74, 255)
BANDANA_DARK = (198, 62, 52, 255)
WHITE = (255, 255, 255, 255)
OUTLINE = (120, 74, 38, 255)


def ellipse(draw, cx, cy, rx, ry, **kw):
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def rotated_ellipse(base, cx, cy, rx, ry, angle, fill):
    """Draw an ellipse on its own layer, rotate it, paste it back."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill)
    layer = layer.rotate(angle, center=(cx, cy), resample=Image.BICUBIC)
    base.alpha_composite(layer)


def heart(draw, cx, cy, s, fill):
    """A small heart made of two circles and a triangle."""
    r = s * 0.5
    ellipse(draw, cx - r * 0.55, cy - r * 0.25, r * 0.62, r * 0.62, fill=fill)
    ellipse(draw, cx + r * 0.55, cy - r * 0.25, r * 0.62, r * 0.62, fill=fill)
    draw.polygon(
        [(cx - r * 1.12, cy - r * 0.05), (cx + r * 1.12, cy - r * 0.05),
         (cx, cy + r * 1.25)],
        fill=fill,
    )


def draw_puppy():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # --- soft peach background with a vertical glow ---
    for y in range(H):
        t = y / H
        r = int(255 - 8 * t)
        g = int(236 - 26 * t)
        b = int(214 - 30 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b, 255))
    # faint polka dots
    dot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dot)
    for (gx, gy) in [(140, 180), (1860, 220), (200, 880), (1900, 900),
                     (1024, 120), (320, 1560), (1720, 1500), (1024, 1960)]:
        ellipse(dd, gx, gy, 34, 34, fill=(255, 255, 255, 60))
    img.alpha_composite(dot)
    # soft halo behind the puppy: concentric rings fading outward
    # (a blurred hard edge leaves a visible ring; rings fake a gradient)
    for i in range(16):
        t = i / 15
        rad = 760 - 560 * t
        alpha = int(255 * (1 - t) * 0.55)
        ellipse(d, W // 2, 1080, rad, rad, fill=(255, 252, 240, alpha))

    cx, cy = W // 2, 980  # head centre

    # --- floppy ears (behind the head) ---
    rotated_ellipse(img, cx - 520, cy - 60, 210, 330, -28, EAR)
    rotated_ellipse(img, cx + 520, cy - 60, 210, 330, 28, EAR)
    rotated_ellipse(img, cx - 500, cy - 30, 130, 230, -28, EAR_INNER)
    rotated_ellipse(img, cx + 500, cy - 30, 130, 230, 28, EAR_INNER)

    # --- head ---
    ellipse(d, cx, cy, 560, 500, fill=FUR)
    # forehead tuft: one soft curl, not spikes
    ellipse(d, cx - 40, cy - 500, 95, 60, fill=FUR_DARK)
    ellipse(d, cx + 55, cy - 495, 70, 48, fill=FUR_DARK)

    # --- muzzle patches ---
    ellipse(d, cx - 190, cy + 210, 240, 170, fill=MUZZLE)
    ellipse(d, cx + 190, cy + 210, 240, 170, fill=MUZZLE)
    ellipse(d, cx, cy + 230, 300, 180, fill=MUZZLE)

    # --- blush ---
    ellipse(d, cx - 380, cy + 130, 90, 60, fill=BLUSH)
    ellipse(d, cx + 380, cy + 130, 90, 60, fill=BLUSH)

    # --- eyes: big, round, glossy ---
    for ex in (cx - 260, cx + 260):
        ellipse(d, ex, cy - 90, 105, 125, fill=EYE)
        ellipse(d, ex - 30, cy - 135, 38, 46, fill=WHITE)
        ellipse(d, ex + 42, cy - 45, 16, 20, fill=WHITE)
    # tiny eyebrows
    d.arc([cx - 380, cy - 300, cx - 140, cy - 150], 200, 340,
          fill=OUTLINE, width=14)
    d.arc([cx + 140, cy - 300, cx + 380, cy - 150], 200, 340,
          fill=OUTLINE, width=14)

    # --- nose ---
    d.rounded_rectangle([cx - 110, cy + 120, cx + 110, cy + 230],
                        radius=55, fill=NOSE)
    ellipse(d, cx - 55, cy + 145, 22, 14, fill=(255, 255, 255, 110))

    # --- mouth ---
    d.arc([cx - 190, cy + 210, cx - 10, cy + 380], 20, 160,
          fill=OUTLINE, width=16)
    d.arc([cx + 10, cy + 210, cx + 190, cy + 380], 20, 160,
          fill=OUTLINE, width=16)

    # --- bandana under the chin ---
    d.polygon([(cx - 430, cy + 480), (cx + 430, cy + 480),
               (cx + 300, cy + 760), (cx, cy + 880), (cx - 300, cy + 760)],
              fill=BANDANA)
    d.polygon([(cx - 430, cy + 480), (cx + 430, cy + 480),
               (cx + 380, cy + 600), (cx - 380, cy + 600)],
              fill=BANDANA_DARK)
    for (bx, by) in [(cx - 260, 1560), (cx - 60, 1620), (cx + 160, 1560),
                     (cx + 300, 1680), (cx - 330, 1700), (cx + 40, 1740),
                     (cx - 150, 1800)]:
        ellipse(d, bx, by, 26, 26, fill=WHITE)

    # --- tongue sticking out over the bandana, tilted playfully ---
    tongue = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(tongue)
    td.rounded_rectangle([cx - 95, cy + 330, cx + 105, cy + 660],
                         radius=95, fill=TONGUE)
    td.line([(cx + 5, cy + 420), (cx + 5, cy + 620)], fill=TONGUE_DARK,
            width=12)
    tongue = tongue.rotate(-6, center=(cx, cy + 480), resample=Image.BICUBIC)
    img.alpha_composite(tongue)
    d = ImageDraw.Draw(img)

    # --- front paws at the bottom ---
    ellipse(d, cx - 330, 1880, 210, 120, fill=FUR)
    ellipse(d, cx + 330, 1880, 210, 120, fill=FUR)
    for px in (cx - 330, cx + 330):
        for k, tx in enumerate((-70, 0, 70)):
            d.line([(px + tx, 1830 + 20 * abs(k - 1)),
                    (px + tx, 1930)], fill=FUR_DARK, width=10)

    # --- floating hearts ---
    heart(d, 300, 300, 110, (244, 120, 130, 255))
    heart(d, 1760, 380, 90, (244, 120, 130, 220))
    heart(d, 1840, 1300, 70, (244, 120, 130, 200))

    # downscale to the 1024 entry size
    return img.resize((1024, 1024), Image.LANCZOS)


def main() -> None:
    out = draw_puppy().convert("RGB")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.png"
    out.save(path, optimize=True)
    # Self-check against the gate: whole PNG, at most 1 MiB, 1024x1024.
    size = os.path.getsize(path)
    assert size <= 1_048_576, f"entry.png is {size} bytes, over 1 MiB"
    assert out.size == (1024, 1024), f"entry.png is {out.size}"
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
