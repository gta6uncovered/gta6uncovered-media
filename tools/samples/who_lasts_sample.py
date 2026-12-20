# Free prototype frame (PIL only) for card O41 "Who lasts?" personified contest (20 Dec 2026).
# Shell copied from MindFrame Animation ("Motivation vs Discipline vs Obsession: 365 Days on One Bar", 31M):
# 3-4 personified characters, one endurance challenge, a day/year counter, they drop out one by one.
# Our version = building MATERIALS in the Dubai sun, so the winner teaches one real engineering fact.
# Run: python3 -I tools/samples/who_lasts_sample.py  -> who_lasts_sample_2026-12-20.png
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "fonts", "ab.ttf")
W, H = 1080, 1920
img = Image.new("RGB", (W, H), (18, 14, 12))
d = ImageDraw.Draw(img)

# hot sky gradient
for y in range(H):
    t = y / H
    r = int(70 + 120 * (1 - t)); g = int(30 + 60 * (1 - t)); b = int(15 + 10 * (1 - t))
    d.line([(0, y), (W, y)], fill=(r, g, b))

# sun with glow
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((W // 2 - 260, 330, W // 2 + 260, 850), fill=(255, 190, 60, 140))
glow = glow.filter(ImageFilter.GaussianBlur(70))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img)
d.ellipse((W // 2 - 120, 470, W // 2 + 120, 710), fill=(255, 220, 110))

# ground (sand) + steel bar the characters hang from
d.rectangle((0, 1560, W, H), fill=(196, 150, 92))
d.rectangle((60, 900, W - 60, 930), fill=(90, 96, 104))
for x in (80, W - 100):
    d.rectangle((x, 900, x + 20, 1560), fill=(70, 74, 80))

def f(sz):
    return ImageFont.truetype(FONT, sz)

def char(cx, body, label, state, cracked=False, rust=False, falling=False):
    top = 930
    dy = 260 if falling else 0
    # arms up to the bar
    if not falling:
        d.line([(cx - 40, top + 150), (cx - 50, top)], fill=body, width=18)
        d.line([(cx + 40, top + 150), (cx + 50, top)], fill=body, width=18)
    # body + ball head
    d.rounded_rectangle((cx - 60, top + 140 + dy, cx + 60, top + 330 + dy), 40, fill=body)
    d.ellipse((cx - 70, top + 20 + dy, cx + 70, top + 160 + dy), fill=body)
    # eyes (sweat / strain)
    d.ellipse((cx - 35, top + 70 + dy, cx - 15, top + 95 + dy), fill=(255, 255, 255))
    d.ellipse((cx + 15, top + 70 + dy, cx + 35, top + 95 + dy), fill=(255, 255, 255))
    d.ellipse((cx - 30, top + 78 + dy, cx - 20, top + 90 + dy), fill=(0, 0, 0))
    d.ellipse((cx + 20, top + 78 + dy, cx + 30, top + 90 + dy), fill=(0, 0, 0))
    d.ellipse((cx + 55, top + 60 + dy, cx + 70, top + 85 + dy), fill=(140, 200, 255))  # sweat drop
    if cracked:
        d.line([(cx - 10, top + 30 + dy), (cx + 10, top + 80 + dy), (cx - 5, top + 120 + dy), (cx + 15, top + 200 + dy)],
               fill=(40, 25, 15), width=6)
    if rust:
        for (ox, oy) in ((-30, 200), (20, 250), (-10, 290), (30, 40)):
            d.ellipse((cx + ox - 14, top + oy + dy - 14, cx + ox + 14, top + oy + dy + 14), fill=(150, 70, 30))
    # legs
    d.line([(cx - 25, top + 320 + dy), (cx - 30, top + 420 + dy)], fill=body, width=18)
    d.line([(cx + 25, top + 320 + dy), (cx + 30, top + 420 + dy)], fill=body, width=18)
    # name tag
    tw = d.textlength(label, font=f(46))
    d.rounded_rectangle((cx - tw / 2 - 18, 1600, cx + tw / 2 + 18, 1670), 16, fill=(15, 15, 15))
    d.text((cx - tw / 2, 1608), label, font=f(46), fill=(255, 255, 255))
    sw = d.textlength(state, font=f(34))
    d.text((cx - sw / 2, 1690), state, font=f(34), fill=(40, 20, 10))

char(250, (165, 110, 60), "TIMBER", "cracking", cracked=True, falling=True)
char(540, (120, 140, 165), "STEEL", "rusting", rust=True)
char(830, (170, 170, 165), "CONCRETE", "holding")

# title (two short lines, max 2 numbers on screen)
def centered(y, text, size, fill, stroke=6):
    tw = d.textlength(text, font=f(size))
    d.text(((W - tw) / 2, y), text, font=f(size), fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

centered(125, "TIMBER vs STEEL vs CONCRETE", 56, (255, 255, 255))
centered(215, "Who survives 50 Dubai summers?", 56, (255, 215, 120))
# counter
d.rounded_rectangle((W // 2 - 250, 1775, W // 2 + 250, 1885), 24, fill=(160, 20, 20))
centered(1790, "SUMMER 12", 70, (255, 255, 255), stroke=0)

out = os.path.join(HERE, "who_lasts_sample_2026-12-20.png")
img.save(out)
print(out)
