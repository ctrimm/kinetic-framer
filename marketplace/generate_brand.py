#!/usr/bin/env python3
"""Generate Kinetic OG image + favicon set. Run once; outputs sit beside this file."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))
BG = (16, 16, 20)        # #101014
BONE = (242, 240, 234)   # #F2F0EA
ACCENT = (255, 90, 38)   # #FF5A26
GHOST = (70, 70, 82)

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_word(d, xy, text, size, fill):
    d.text(xy, text, font=font(size), fill=fill)

# --- OG image 1200x630: the word at three depths = the parallax idea ---
img = Image.new("RGB", (1200, 630), BG)
d = ImageDraw.Draw(img)
# ghost layers offset up-left / down-right (layers travelling at different speeds)
draw_word(d, (72, 218), "KINETIC", 150, GHOST)
draw_word(d, (100, 246), "KINETIC", 150, (110, 110, 124))
draw_word(d, (128, 274), "KINETIC", 150, BONE)
d.rectangle([128, 452, 218, 466], fill=ACCENT)
_sub = "MOTION PORTFOLIO FOR STUDIOS — FREE FRAMER TEMPLATE"
_size = 30
while _size > 12 and d.textlength(_sub, font=font(_size)) > 1200 - 128 - 48:
    _size -= 1
d.text((128, 486), _sub, font=font(_size), fill=(178, 176, 168))
d.text((72, 64), "IGNITE BRIGHT", font=font(28), fill=ACCENT)
img.save(os.path.join(OUT, "og-image.png"))

# --- Icon: bone K on off-black with accent offset ghost ---
def icon(size):
    im = Image.new("RGB", (size, size), BG)
    dd = ImageDraw.Draw(im)
    s = int(size * 0.72)
    # centre the K by measuring
    f = font(s)
    bbox = dd.textbbox((0, 0), "K", font=f)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x, y = (size - w) // 2 - bbox[0], (size - h) // 2 - bbox[1]
    off = max(2, size // 24)
    dd.text((x + off, y + off), "K", font=f, fill=ACCENT)
    dd.text((x, y), "K", font=f, fill=BONE)
    return im

icon(512).save(os.path.join(OUT, "android-chrome-512x512.png"))
icon(192).save(os.path.join(OUT, "android-chrome-192x192.png"))
icon(180).save(os.path.join(OUT, "apple-touch-icon.png"))
icon(32).save(os.path.join(OUT, "favicon-32x32.png"))
icon(16).save(os.path.join(OUT, "favicon-16x16.png"))
icon(48).save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
print("wrote:", sorted(f for f in os.listdir(OUT) if f.endswith((".png", ".ico"))))
