#!/usr/bin/env python3
"""Generate the Swerve favicon set. Run once; outputs sit beside this file."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))
BG = (16, 16, 20)        # #101014
BONE = (242, 240, 234)   # #F2F0EA
ACCENT = (51, 214, 194)  # #33D6C2
GHOST = (70, 70, 82)

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_word(d, xy, text, size, fill):
    d.text(xy, text, font=font(size), fill=fill)

# The OG image is rendered from og-image.html (see MARKETPLACE_LISTING.md).

# --- Icon: bone S on off-black with accent offset ghost ---
def icon(size):
    im = Image.new("RGB", (size, size), BG)
    dd = ImageDraw.Draw(im)
    s = int(size * 0.72)
    # centre the K by measuring
    f = font(s)
    bbox = dd.textbbox((0, 0), "S", font=f)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x, y = (size - w) // 2 - bbox[0], (size - h) // 2 - bbox[1]
    off = max(2, size // 24)
    dd.text((x + off, y + off), "S", font=f, fill=ACCENT)
    dd.text((x, y), "S", font=f, fill=BONE)
    return im

icon(512).save(os.path.join(OUT, "android-chrome-512x512.png"))
icon(192).save(os.path.join(OUT, "android-chrome-192x192.png"))
icon(180).save(os.path.join(OUT, "apple-touch-icon.png"))
icon(32).save(os.path.join(OUT, "favicon-32x32.png"))
icon(16).save(os.path.join(OUT, "favicon-16x16.png"))
icon(48).save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
print("wrote:", sorted(f for f in os.listdir(OUT) if f.endswith((".png", ".ico"))))
