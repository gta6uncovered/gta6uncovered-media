"""Prototype frame: "Gulf List" - numbered sketch-card listicle (Discovery 2026-12-05, score 7).
Format seen: Stash Stick / Finance Theory / Money Stick ("5 businesses that never go out of demand",
13-17K reactions, 10-19% shares). Our twist: UAE site careers for the pravasi audience, drawn by us.
Free: pure PIL. Run: python tools/samples/gulf_list_sample.py
"""
import random, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
random.seed(7)

def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONTS, name), size)
    except OSError:
        return ImageFont.load_default()

img = Image.new("RGB", (W, H), (244, 238, 222))
d = ImageDraw.Draw(img)
# paper grain
for _ in range(16000):
    x, y = random.randrange(W), random.randrange(H)
    c = random.randint(225, 240)
    d.point((x, y), fill=(c, c - 5, c - 18))

INK = (40, 38, 36)

def wobble_line(p1, p2, w=5, passes=2):
    for k in range(passes):
        pts = []
        n = 12
        for i in range(n + 1):
            t = i / n
            x = p1[0] + (p2[0] - p1[0]) * t + random.uniform(-2, 2)
            y = p1[1] + (p2[1] - p1[1]) * t + random.uniform(-2, 2)
            pts.append((x, y))
        d.line(pts, fill=INK, width=w - k * 2, joint="curve")

def wobble_circle(cx, cy, r, w=5):
    pts = [(cx + (r + random.uniform(-2, 2)) * math.cos(a / 30 * 2 * math.pi),
            cy + (r + random.uniform(-2, 2)) * math.sin(a / 30 * 2 * math.pi)) for a in range(31)]
    d.line(pts, fill=INK, width=w, joint="curve")

def stickman(cx, top, scale=1.0, hat=None, arm_up=False):
    r = 42 * scale
    hy = top + r
    d.ellipse((cx - r, hy - r, cx + r, hy + r), fill=(250, 248, 240))
    wobble_circle(cx, hy, r)
    # eyes + smile
    d.ellipse((cx - 16*scale, hy - 8*scale, cx - 8*scale, hy), fill=INK)
    d.ellipse((cx + 8*scale, hy - 8*scale, cx + 16*scale, hy), fill=INK)
    d.arc((cx - 18*scale, hy - 4*scale, cx + 18*scale, hy + 20*scale), 20, 160, fill=INK, width=4)
    if hat:
        d.chord((cx - r - 6, hy - r - 30, cx + r + 6, hy - 6), 180, 360, fill=hat, outline=INK, width=4)
        d.line((cx - r - 16, hy - 18, cx + r + 16, hy - 18), fill=INK, width=6)
    neck = hy + r
    hip = neck + 150 * scale
    wobble_line((cx, neck), (cx, hip))
    if arm_up:
        wobble_line((cx, neck + 30), (cx + 85*scale, neck - 40*scale))
    else:
        wobble_line((cx, neck + 30), (cx + 80*scale, neck + 100*scale))
    wobble_line((cx, neck + 30), (cx - 80*scale, neck + 100*scale))
    wobble_line((cx, hip), (cx - 55*scale, hip + 140*scale))
    wobble_line((cx, hip), (cx + 55*scale, hip + 140*scale))
    return neck

# headline
title = font("ab.ttf", 84)
sub = font("ab.ttf", 38)
ml = font("NotoSansMalayalam-Bold.ttf", 46)
d.text((W // 2, 170), "1. MEP TECHNICIAN", font=title, fill=INK, anchor="mm")
wobble_line((150, 250), (930, 250), w=6)

# scene: duct + pipe rack, technician with orange hard hat pointing up
for y in (520, 600):
    wobble_line((120, y), (960, y), w=5)
for x in range(160, 960, 160):
    wobble_line((x, 520), (x, 600), w=4)
d.text((540, 485), "DUCT", font=font("ab.ttf", 40), fill=INK, anchor="mm")
# pipes with colour bands (chilled water blue, fire red)
for i, (y, col) in enumerate(((680, (70, 120, 200)), (740, (200, 60, 50)))):
    d.rounded_rectangle((120, y - 16, 960, y + 16), radius=16, fill=(250, 248, 240), outline=INK, width=4)
    for bx in range(220, 960, 220):
        d.rectangle((bx, y - 16, bx + 30, y + 16), fill=col)
stickman(420, 900, 1.25, hat=(240, 140, 40), arm_up=True)
stickman(720, 960, 1.05, hat=(250, 250, 250))
# speech bubble
d.rounded_rectangle((640, 820, 1010, 930), radius=30, fill=(255, 255, 255), outline=INK, width=4)
d.text((825, 875), "Chiller down again?", font=font("ab.ttf", 30), fill=INK, anchor="mm")

# reason strip
d.rounded_rectangle((90, 1420, 990, 1640), radius=24, fill=(255, 226, 120), outline=INK, width=5)
d.text((540, 1480), "Every tower needs cooling, water & fire safety", font=font("ab.ttf", 33), fill=INK, anchor="mm")
d.text((540, 1540), "for its whole life, not just while it's built.", font=font("ab.ttf", 33), fill=INK, anchor="mm")
d.text((540, 1600), "(salary card: real source needed)", font=font("ab.ttf", 30), fill=(120, 60, 40), anchor="mm")

d.text((540, 1720), "ഒരിക്കലും പണി തീരാത്ത ജോലി", font=ml, fill=INK, anchor="mm")
d.text((540, 1820), "5 UAE site jobs that never run out of work", font=sub, fill=(90, 85, 80), anchor="mm")

img = img.filter(ImageFilter.SMOOTH)
out = os.path.join(HERE, "gulf_list_sample_2026-12-05.png")
img.save(out)
print(out)
