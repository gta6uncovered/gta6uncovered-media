"""Prototype frame: 'one question, answer withheld' illustrated siege-engineering long-form (Verdane-style lane, 28 Dec 2026).
Topic: Battle of Dara, 530 AD - Belisarius dug ditches to break a Persian army (~50,000 per later retellings; sources vary, check before use).
Free: PIL only. Output 1920x1080 thumbnail / opening frame."""
from PIL import Image, ImageDraw, ImageFont
import os, random
random.seed(7)
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, '..', 'fonts', 'ab.ttf')
W, H = 1920, 1080
im = Image.new('RGB', (W, H), (214, 196, 158))  # parchment
d = ImageDraw.Draw(im)
# parchment noise
for _ in range(9000):
    x, y = random.randrange(W), random.randrange(H)
    c = random.randint(180, 210)
    d.point((x, y), fill=(c, c - 18, c - 55))
# city of Dara (walls) bottom
d.rectangle((760, 900, 1160, 1060), fill=(150, 130, 100), outline=(60, 45, 30), width=6)
for x in range(760, 1161, 50):
    d.rectangle((x, 885, x + 25, 900), fill=(150, 130, 100), outline=(60, 45, 30), width=3)
# the ditch: a bent trench (straight centre, forward wings) - the hidden answer, drawn faint
pts = [(300, 640), (700, 640), (700, 760), (1220, 760), (1220, 640), (1620, 640)]
d.line(pts, fill=(95, 70, 45), width=26, joint='curve')
d.line(pts, fill=(140, 110, 75), width=10, joint='curve')
# Roman troops (red blocks) behind ditch
for x in range(760, 1180, 70):
    d.rectangle((x, 790, x + 50, 830), fill=(170, 30, 30), outline=(40, 0, 0), width=3)
for x in (380, 520, 1300, 1440):
    d.rectangle((x, 670, x + 60, 705), fill=(170, 30, 30), outline=(40, 0, 0), width=3)
# Persian army (blue blocks) - many, top
for row in range(4):
    for x in range(260 + row * 30, 1660, 85):
        y = 230 + row * 60
        d.rectangle((x, y, x + 55, y + 32), fill=(30, 60, 150), outline=(0, 10, 50), width=3)
# arrows of advance
for x in (500, 960, 1420):
    d.line((x, 480, x, 590), fill=(30, 60, 150), width=12)
    d.polygon([(x - 28, 585), (x + 28, 585), (x, 625)], fill=(30, 60, 150))
f1 = ImageFont.truetype(F, 74); f2 = ImageFont.truetype(F, 46); f3 = ImageFont.truetype(F, 34)
d.rectangle((0, 0, W, 150), fill=(25, 20, 15))
d.text((W // 2, 75), 'How did ONE DITCH stop a Persian army?', font=f1, fill=(245, 225, 170), anchor='mm')
d.text((960, 190), 'PERSIA', font=f2, fill=(30, 60, 150), anchor='mm')
d.text((960, 980), 'DARA  530 AD', font=f2, fill=(40, 25, 10), anchor='mm')
d.text((1480, 790), '?  why this shape', font=f3, fill=(95, 50, 20), anchor='lm')
d.text((40, 870), 'prototype: civil works that won wars', font=f3, fill=(70, 50, 30), anchor='lm')
out = os.path.join(HERE, 'siege_engineering_sample_2026-12-28.png')
im.save(out); print(out)
