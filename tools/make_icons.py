"""Generate the PWA / iOS app icons from a procedural vector-like drawing."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web" / "assets"
S = 1024


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def cubic(p0, p1, p2, p3, steps=90):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        q = 1 - t
        x = q**3 * p0[0] + 3 * q * q * t * p1[0] + 3 * q * t * t * p2[0] + t**3 * p3[0]
        y = q**3 * p0[1] + 3 * q * q * t * p1[1] + 3 * q * t * t * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def draw_mark():
    # Diagonal navy → ocean → teal gradient.
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    t = np.clip((xx / (S - 1) * 0.55 + yy / (S - 1) * 0.45), 0, 1)
    c0 = np.array([6, 22, 48], dtype=np.float32)
    c1 = np.array([9, 70, 110], dtype=np.float32)
    c2 = np.array([12, 178, 168], dtype=np.float32)
    first = np.clip(t / 0.62, 0, 1)[..., None]
    second = np.clip((t - 0.62) / 0.38, 0, 1)[..., None]
    arr = (c0 * (1 - first) + c1 * first) * (1 - second) + c2 * second
    img = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

    # Top-right glow.
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, alpha in [(420, 10), (350, 16), (280, 22), (210, 26), (140, 34), (80, 40)]:
        gd.ellipse((800 - r, 100 - r, 800 + r, 100 + r), fill=(130, 248, 228, alpha))
    glow = glow.filter(ImageFilter.GaussianBlur(42))
    img = Image.alpha_composite(img, glow)

    # Orbit rings.
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((512 - 322, 512 - 322, 512 + 322, 512 + 322), outline=(255, 255, 255, 32), width=4)
    for a in range(0, 360, 12):
        rad = np.deg2rad(a)
        x = 512 + 248 * np.cos(rad)
        y = 512 + 248 * np.sin(rad)
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 38))
    img = Image.alpha_composite(img, layer)

    # Helix shadow + crisp strokes.
    helix = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(helix)
    left = cubic((304, 216), (600, 344), (600, 680), (304, 808))
    right = cubic((720, 216), (424, 344), (424, 680), (720, 808))
    W = 42
    for strand in (left, right):
        hd.line(strand, fill=(226, 255, 250, 250), width=W, joint="curve")
        for p in (strand[0], strand[-1]):
            hd.ellipse((p[0] - W / 2, p[1] - W / 2, p[0] + W / 2, p[1] + W / 2), fill=(226, 255, 250, 250))
    for y, x1, x2 in [(308, 368, 656), (424, 348, 676), (600, 356, 668), (716, 368, 656)]:
        hd.line((x1, y, x2, y), fill=(186, 255, 242, 250), width=30)
        for x in (x1, x2):
            hd.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(186, 255, 242, 250))
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.paste((0, 14, 30), (0, 20), helix.split()[-1])
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))
    img = Image.alpha_composite(img, shadow)
    img = Image.alpha_composite(img, helix)

    # Warm observation dot.
    dot = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dot)
    cx, cy = 730, 256
    for r, alpha in [(110, 20), (86, 32), (76, 46), (64, 70)]:
        dd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 212, 102, alpha))
    dot = dot.filter(ImageFilter.GaussianBlur(10))
    img = Image.alpha_composite(img, dot)
    dd = ImageDraw.Draw(img)
    dd.ellipse((cx - 54, cy - 54, cx + 54, cy + 54), fill=(255, 210, 103, 255))
    dd.ellipse((cx - 25, cy - 25, cx + 25, cy + 25), fill=(255, 245, 225, 255))
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    base = draw_mark()
    # iOS applies its own squircle mask to apple-touch-icon; give it a full bleed.
    for size, name in [(512, "apple-touch-icon.png"), (512, "icon-maskable-512.png")]:
        base.resize((size, size), Image.Resampling.LANCZOS).convert("RGB").save(OUT / name, optimize=True)
    # "any" icons carry their own rounded-square silhouette.
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=232, fill=255)
    rounded = base.copy()
    rounded.putalpha(mask)
    for size, name in [(512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon.png")]:
        # apple-touch-icon overwritten below with full-bleed if this loop comes first
        rounded.resize((size, size), Image.Resampling.LANCZOS).save(OUT / name, optimize=True)
    # apple-touch-icon should be full bleed (opaque) for iOS squircle masking.
    base.resize((180, 180), Image.Resampling.LANCZOS).convert("RGB").save(OUT / "apple-touch-icon.png", optimize=True)
    print("icons written to", OUT)


if __name__ == "__main__":
    main()
