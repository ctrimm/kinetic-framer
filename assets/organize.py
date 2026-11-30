#!/usr/bin/env python3
"""Rename generated images to clean names, derive per-project covers from
heroes (3:2 centre crop), and build contact sheets for visual QA.
Run from the repo root: python3 assets/organize.py"""
import os, glob
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECTS = ["emberline", "north-pier", "pulsegrid", "fieldnotes",
            "maison-verre", "low-orbit"]

def rename(folder):
    for f in sorted(glob.glob(os.path.join(folder, "media-generation-*.jpg"))):
        base = os.path.basename(f)
        stem = base[len("media-generation-"):].rsplit("-0-", 1)[0]
        target = os.path.join(folder, stem + ".jpg")
        if not os.path.exists(target):
            os.rename(f, target)
    for f in glob.glob(os.path.join(folder, "*.json")):
        os.remove(f)

for p in PROJECTS:
    rename(os.path.join(ROOT, "projects", p))
rename(os.path.join(ROOT, "site"))

# Covers: 3:2 centre crop of each hero, max width 1200.
for p in PROJECTS:
    hero = Image.open(os.path.join(ROOT, "projects", p, "hero.jpg"))
    w, h = hero.size
    target_ratio = 3 / 2
    if w / h > target_ratio:
        nw = int(h * target_ratio); x0 = (w - nw) // 2
        box = (x0, 0, x0 + nw, h)
    else:
        nh = int(w / target_ratio); y0 = (h - nh) // 2
        box = (0, y0, w, y0 + nh)
    cover = hero.crop(box)
    if cover.width > 1200:
        cover = cover.resize((1200, 800), Image.LANCZOS)
    cover.save(os.path.join(ROOT, "projects", p, "cover.jpg"), quality=88)
    print(p, "hero", hero.size, "-> cover", cover.size)

# Contact sheets: one per project (hero + cover + 3 gallery) and one for site.
def sheet(items, out, cols=3, thumb_w=480):
    rows = (len(items) + cols - 1) // cols
    thumb_h = int(thumb_w * 9 / 16)
    label_h = 28
    img = Image.new("RGB", (cols * thumb_w, rows * (thumb_h + label_h)), (24, 24, 28))
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except Exception:
        font = ImageFont.load_default()
    for i, (label, path) in enumerate(items):
        r, c = divmod(i, cols)
        x, y = c * thumb_w, r * (thumb_h + label_h)
        im = Image.open(path).convert("RGB")
        im.thumbnail((thumb_w, thumb_h))
        img.paste(im, (x, y))
        d.text((x + 8, y + thumb_h + 4), label, font=font, fill=(242, 240, 234))
    img.save(out, quality=85)
    print("sheet:", out, img.size)

qa = os.path.join(ROOT, "qa")
os.makedirs(qa, exist_ok=True)
for p in PROJECTS:
    d = os.path.join(ROOT, "projects", p)
    items = [(f"{p}/{n}", os.path.join(d, n + ".jpg"))
             for n in ("hero", "cover", "gallery-1", "gallery-2", "gallery-3")]
    sheet(items, os.path.join(qa, f"contact-{p}.jpg"))
site = os.path.join(ROOT, "site")
items = [(f"site/{n}", os.path.join(site, n + ".jpg"))
         for n in ("home-hero", "studio-space", "studio-team", "cta-background")]
sheet(items, os.path.join(qa, "contact-site.jpg"), cols=2)
print("done")
