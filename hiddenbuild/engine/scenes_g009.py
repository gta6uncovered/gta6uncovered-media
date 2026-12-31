"""Code-drawn scenes for g009 (Mohenjo-daro: ~4,500 years ago nearly every house had a bathing area + drain into covered baked-brick street drains).
Hook street of brick houses with the drain cut open below; close-up section (wall chute -> covered street drain, ~2 m deep in places);
700+ wells; timeline 2500 BC -> today. Output: assets/g009_*.png (1440x2560). No AI images, no brand or logo, no real person."""
import os
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
SKY = (250, 214, 160); BRICK = (190, 105, 70); BRICK2 = (160, 85, 55); MORTAR = (215, 170, 130); SOIL = (140, 105, 75)
STONE = (205, 200, 185); WATER = (80, 160, 225); RED = (225, 50, 45); YEL = (255, 205, 60); PAPER = (250, 244, 232); DARK = (70, 45, 35)
def save(im, n): im.save(os.path.join(A, f'g009_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def bricks(d, x0, y0, x1, y1, bw=80, bh=34, col=BRICK):
    d.rectangle([x0, y0, x1, y1], fill=MORTAR)
    r = 0; y = y0
    while y < y1:
        off = (bw // 2) if r % 2 else 0; x = x0 - off
        while x < x1:
            d.rectangle([max(x0, x + 3), y + 3, min(x1, x + bw - 3), min(y1, y + bh - 3)], fill=col if (x // bw + r) % 3 else BRICK2)
            x += bw
        y += bh; r += 1
    d.rectangle([x0, y0, x1, y1], outline=INK, width=8)
def house(d, x0, x1, base, h):
    bricks(d, x0, base - h, x1, base)
    for k in range(2):
        wx = x0 + 50 + k * ((x1 - x0) // 2)
        d.rectangle([wx, base - h + 60, wx + 70, base - h + 150], fill=DARK, outline=INK, width=6)
    d.rectangle([x0 + (x1 - x0) // 2 - 45, base - 190, x0 + (x1 - x0) // 2 + 45, base], fill=DARK, outline=INK, width=6)
ST = 1500  # street level
# 1 hook: brick houses, street, drain cut open under the street with water flowing
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
d.ellipse([1080, 560, 1300, 780], fill=(255, 240, 180))
house(d, 40, 520, ST, 620); house(d, 560, 1000, ST, 500); house(d, 1040, 1420, ST, 700)
for x0 in (300, 790, 1240):                                                                   # wall chutes
    d.rectangle([x0, ST - 380, x0 + 40, ST], fill=BRICK2, outline=INK, width=5)
    d.line([(x0 + 20, ST - 300), (x0 + 20, ST + 40)], fill=WATER, width=14)
d.rectangle([0, ST, CW, CH], fill=SOIL); d.rectangle([0, ST, CW, ST + 60], fill=(200, 170, 120)); d.line([0, ST, CW, ST], fill=INK, width=8)
bricks(d, 0, ST + 200, CW, ST + 520, col=BRICK)                                                # drain walls
d.rectangle([0, ST + 260, CW, ST + 460], fill=(60, 40, 30)); d.rectangle([0, ST + 380, CW, ST + 460], fill=WATER)
for x in range(0, CW, 240): d.rectangle([x + 6, ST + 140, x + 232, ST + 205], fill=STONE, outline=INK, width=6)   # cover stones
for x in (300, 790, 1240): d.line([(x + 20, ST + 40), (x + 20, ST + 380)], fill=WATER, width=14)
for x in (200, 700, 1100): d.polygon([(x, ST + 400), (x + 70, ST + 420), (x, ST + 440)], fill=(255, 255, 255))
save(im, 'hook')
# 2 close-up section: house wall chute -> street, covered drain, ~2 m deep
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)

bricks(d, 120, 900, 520, 1600)                                                                 # house wall
d.rectangle([380, 950, 450, 1600], fill=DARK, outline=INK, width=6); d.line([(415, 1000), (415, 1600)], fill=WATER, width=20)
d.rectangle([120, 1600, 1360, 1660], fill=(200, 170, 120), outline=INK, width=6)                # street
d.rectangle([120, 1660, 1360, 2300], fill=SOIL)
bricks(d, 520, 1700, 1260, 2260)
d.rectangle([600, 1700, 1180, 2180], fill=(60, 40, 30)); d.rectangle([600, 2020, 1180, 2180], fill=WATER)
d.rectangle([560, 1640, 1220, 1710], fill=STONE, outline=INK, width=8)                          # cover stone
d.line([(415, 1600), (415, 1680), (640, 1680), (640, 2040)], fill=WATER, width=20)
d.line([(1300, 1640), (1300, 2260)], fill=INK, width=6)
for yy in (1640, 2260): d.line([(1270, yy), (1330, yy)], fill=INK, width=6)
ctext(d, '~2 M', 1300, 1900, F(60), INK, stroke=0)
ctext(d, 'COVERED', 890, 1560, F(60), INK)
save(im, 'cut')
# 3 wells: a grid of well rings, "700+"
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, '700+ WELLS', 720, 640, F(120), (40, 120, 200), stroke=5); ctext(d, 'IN ONE CITY', 720, 790, F(80), INK)
for r in range(5):
    for c in range(5):
        x, y = 210 + c * 255, 1000 + r * 255
        d.ellipse([x - 95, y - 95, x + 95, y + 95], fill=BRICK, outline=INK, width=8)
        d.ellipse([x - 55, y - 55, x + 55, y + 55], fill=WATER, outline=INK, width=6)
ctext(d, 'CLEAN IN. DIRTY OUT.', 720, 2300, F(80), INK)
save(im, 'wells')
# 4 timeline: 2500 BC -> today, and 250 acres
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'BUILT ~2500 BC', 720, 640, F(110), RED, stroke=5)
d.line([(150, 1300), (1290, 1300)], fill=INK, width=14)
for x, lab, sub in ((180, '2500', 'BC'), (560, '1900', 'BC'), (1000, '1921', 'DUG UP'), (1260, '2026', 'TODAY')):
    d.ellipse([x - 30, 1270, x + 30, 1330], fill=YEL, outline=INK, width=6)
    ctext(d, lab, x, 1150, F(64), INK); ctext(d, sub, x, 1370, F(48), INK)
d.rectangle([180, 1290, 560, 1310], fill=RED)
bricks(d, 320, 1600, 1120, 2050, bw=100, bh=40)
ctext(d, '~250 ACRES', 720, 1760, F(110), (255, 255, 255), stroke=6)
save(im, 'time')
fs = [Image.open(os.path.join(A, f'g009_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'wells', 'time')]
c = Image.new('RGB', (960, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/g9.png'))
