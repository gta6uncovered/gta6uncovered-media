# Prototype frame for "Gulf Mega-Doc" (learning run 2026-12-08). 16:9 long-form thumbnail/first frame.
# Code-drawn cross-section of reclaimed land. ALL depths/figures are PLACEHOLDERS until Mohamed checks them.
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, '..', 'fonts')
W, H = 1920, 1080
im = Image.new('RGB', (W, H), (12, 20, 34))
d = ImageDraw.Draw(im)
def font(n, s): return ImageFont.truetype(os.path.join(F, n), s)
# sky gradient
for y in range(0, 430):
    t = y / 430
    d.line([(0, y), (W, y)], fill=(int(18 + 40 * t), int(40 + 70 * t), int(70 + 90 * t)))
sea_top = 430
# sea
d.rectangle([0, sea_top, W, H], fill=(18, 70, 110))
for i in range(0, W, 60):
    d.arc([i, sea_top - 8, i + 60, sea_top + 8], 0, 180, fill=(120, 190, 230), width=3)
# seabed
d.polygon([(0, 900), (W, 880), (W, H), (0, H)], fill=(120, 96, 60))
# reclaimed island (trapezoid of sand) with rock revetment edges
isl = [(560, 380), (1360, 380), (1560, 890), (360, 900)]
d.polygon(isl, fill=(224, 196, 140))
d.polygon([(560, 380), (600, 380), (420, 900), (360, 900)], fill=(110, 110, 118))
d.polygon([(1320, 380), (1360, 380), (1560, 890), (1500, 890)], fill=(110, 110, 118))
for x0, y0 in [(400, 820), (430, 720), (470, 610), (510, 500), (1480, 820), (1450, 720), (1410, 610), (1370, 500)]:
    d.ellipse([x0 - 22, y0 - 16, x0 + 22, y0 + 16], fill=(90, 90, 98), outline=(60, 60, 66), width=2)
# vibro-compaction probes
for x in range(680, 1260, 90):
    d.line([(x, 380), (x, 860)], fill=(255, 140, 40), width=6)
    for y in range(420, 860, 40):
        d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=(255, 180, 90), width=2)
# villa on top
d.rectangle([860, 290, 1060, 380], fill=(245, 245, 240), outline=(30, 30, 30), width=3)
d.polygon([(840, 290), (1080, 290), (960, 230)], fill=(200, 120, 70))
d.rectangle([940, 330, 980, 380], fill=(60, 80, 110))
# labels
lab = font('ab.ttf', 34)
def tag(x, y, t, c=(255, 255, 255)):
    bb = d.textbbox((x, y), t, font=lab)
    d.rectangle([bb[0] - 10, bb[1] - 6, bb[2] + 10, bb[3] + 6], fill=(0, 0, 0))
    d.text((x, y), t, font=lab, fill=c)
tag(1600, 500, 'ROCK ARMOUR', (200, 200, 210))
tag(1150, 940, 'SEABED ~10 m* ', (235, 210, 160))
tag(620, 640, 'SAND SHAKEN DENSE', (255, 190, 110))
tag(1100, 250, 'VILLA', (255, 255, 255))
# title
tf = font('ab.ttf', 96)
d.text((60, 40), "WHY DOESN'T IT SINK?", font=tf, fill=(255, 220, 60), stroke_width=6, stroke_fill=(0, 0, 0))
d.text((60, 150), 'An island poured from sand, explained by a QS', font=font('ab.ttf', 44), fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
d.text((60, H - 60), '* placeholder figures - prototype only', font=font('ab.ttf', 28), fill=(220, 220, 220))
out = os.path.join(HERE, 'gulf_megadoc_sample_2026-12-08.png')
im.save(out)
print(out)
