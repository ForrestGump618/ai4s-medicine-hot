"""Generate favicon/PWA/iOS icons for the AI4S Medicine mark.

The mark is a research lens with a pulse trace: one coherent, high-contrast
glyph instead of the previous helix and orbit decoration.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web" / "assets"
S = 1024


def draw_mark() -> Image.Image:
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    t = np.clip(xx / (S - 1) * 0.38 + yy / (S - 1) * 0.62, 0, 1)
    c0 = np.array([7, 28, 55], dtype=np.float32)
    c1 = np.array([10, 64, 95], dtype=np.float32)
    c2 = np.array([12, 139, 139], dtype=np.float32)
    a = np.clip(t / 0.58, 0, 1)[..., None]
    b = np.clip((t - 0.58) / 0.42, 0, 1)[..., None]
    arr = (c0 * (1 - a) + c1 * a) * (1 - b) + c2 * b
    img = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, alpha in [(360, 9), (270, 14), (180, 20), (100, 30)]:
        gd.ellipse((S - 120 - r, 100 - r, S - 120 + r, 100 + r), fill=(120, 245, 228, alpha))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(48)))

    # Stroke geometry mapped from the 24-unit SVG icon.
    k = S / 24
    glyph = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(glyph)
    ink = (228, 255, 251, 252)
    ring = (10.6 * k, 10.6 * k, 6.1 * k)
    width = int(1.75 * k)
    cx, cy, rr = ring
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=ink, width=width)
    d.line((15.2 * k, 15.2 * k, 19.5 * k, 19.5 * k), fill=ink, width=width)
    for x, y in [(15.2, 15.2), (19.5, 19.5)]:
        d.ellipse((x * k - width / 2, y * k - width / 2, x * k + width / 2, y * k + width / 2), fill=ink)
    pulse = [(7.3, 11.2), (9.2, 11.2), (10.3, 8.7), (12.0, 13.1), (13.3, 10.6), (14.8, 10.6)]
    d.line([(x * k, y * k) for x, y in pulse], fill=ink, width=width, joint="curve")
    for x, y in (pulse[0], pulse[-1]):
        d.ellipse((x * k - width / 2, y * k - width / 2, x * k + width / 2, y * k + width / 2), fill=ink)

    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.paste((0, 12, 28), (0, 18), glyph.split()[-1])
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(18)))
    img = Image.alpha_composite(img, glyph)
    return img


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    base = draw_mark()
    base.resize((512, 512), Image.Resampling.LANCZOS).convert("RGB").save(OUT / "icon-maskable-512.png", optimize=True)
    base.resize((180, 180), Image.Resampling.LANCZOS).convert("RGB").save(OUT / "apple-touch-icon.png", optimize=True)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=224, fill=255)
    rounded = base.copy()
    rounded.putalpha(mask)
    rounded.resize((512, 512), Image.Resampling.LANCZOS).save(OUT / "icon-512.png", optimize=True)
    rounded.resize((192, 192), Image.Resampling.LANCZOS).save(OUT / "icon-192.png", optimize=True)
    print("icons written to", OUT)


if __name__ == "__main__":
    main()
