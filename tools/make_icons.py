"""Generate PWA / iOS icons for the AI4S Medicine index mark."""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "web" / "assets"
S = 1024


def draw_mark() -> Image.Image:
    img = Image.new("RGB", (S, S), "#f3f5f4")
    d = ImageDraw.Draw(img)
    accent = "#176b69"
    # Three rounded modules and a plus: an index/grid symbol, deliberately
    # unrelated to the previous helix or any third-party brand mark.
    d.rounded_rectangle((168, 168, 466, 466), radius=68, fill=accent)
    d.rounded_rectangle((520, 168, 818, 466), radius=68, fill="#8bb9b3")
    d.rounded_rectangle((168, 520, 466, 818), radius=68, fill="#4d948f")
    width = 58
    d.line((550, 656, 792, 656), fill=accent, width=width)
    d.line((671, 535, 671, 777), fill=accent, width=width)
    for x, y in [(550 - width // 2, 656), (792 - width // 2, 656), (671, 535 - width // 2), (671, 777 - width // 2)]:
        d.ellipse((x, y, x + width, y + width), fill=accent)
    return img


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    base = draw_mark()
    # Full-bleed variants for iOS and maskable icons.
    base.resize((512, 512), Image.Resampling.LANCZOS).save(OUT / "icon-maskable-512.png", optimize=True)
    base.resize((180, 180), Image.Resampling.LANCZOS).save(OUT / "apple-touch-icon.png", optimize=True)
    # Rounded "any" icons.
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=216, fill=255)
    rounded = base.convert("RGBA")
    rounded.putalpha(mask)
    rounded.resize((512, 512), Image.Resampling.LANCZOS).save(OUT / "icon-512.png", optimize=True)
    rounded.resize((192, 192), Image.Resampling.LANCZOS).save(OUT / "icon-192.png", optimize=True)
    print("icons written to", OUT)


if __name__ == "__main__":
    main()
