"""Code-drawn scenes for b010 (why builders paint a roof WHITE: cool roof). Side view of a flat-roof house + cut-open view.
Output: hiddenbuild/assets/b010_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw
from ballhead import CW, CH, worker, INK
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
GROUND, ROOF = 2150, 1500            # ground line, top of roof slab
SKY = (150, 205, 240); HOT = (255, 196, 150); SAND = (226, 196, 140)
DARK = (70, 72, 80); WHITE = (246, 246, 240); WALL = (236, 214, 176)


def sun(d, x=1190, y=420):
    d.ellipse([x - 150, y - 150, x + 150, y + 150], fill=(255, 220, 60), outline=(255, 170, 40), width=14)
    for k in range(12):
        a = k * math.pi / 6; d.line([(x + 190 * math.cos(a), y + 190 * math.sin(a)), (x + 260 * math.cos(a), y + 260 * math.sin(a))], fill=(255, 190, 40), width=16)


def house(d, roof_l, roof_r, cut=False, room=(250, 240, 220)):
    d.rectangle([0, GROUND, CW, CH], fill=SAND); d.line([0, GROUND, CW, GROUND], fill=INK, width=9)
    d.rectangle([120, ROOF + 70, CW - 120, GROUND], fill=room if cut else WALL, outline=INK, width=10)
    d.rectangle([90, ROOF, CW // 2, ROOF + 70], fill=roof_l, outline=INK, width=10)                 # roof slab, 2 halves
    d.rectangle([CW // 2, ROOF, CW - 90, ROOF + 70], fill=roof_r, outline=INK, width=10)
    if not cut:
        for x in (250, 880):
            d.rectangle([x, 1720, x + 260, 1950], fill=(170, 215, 240), outline=INK, width=9); d.line([x + 130, 1720, x + 130, 1950], fill=INK, width=7)


def waves(d, x0, x1, y, col=(255, 120, 60)):
    for x in range(x0, x1, 130):
        pts = [(x + 18 * math.sin(i * .8), y - i * 22) for i in range(12)]; d.line(pts, fill=col, width=10)


def thermo(d, x, y, level, col):
    d.rounded_rectangle([x, y, x + 90, y + 420], radius=45, fill='white', outline=INK, width=9)
    d.ellipse([x - 25, y + 380, x + 115, y + 520], fill=col, outline=INK, width=9)
    d.rectangle([x + 28, y + 420 - level, x + 62, y + 400], fill=col)


def ray(d, a, b, col, w=16, head=True):
    d.line([a, b], fill=col, width=w)
    if head:
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        for s in (2.6, -2.6): d.line([b, (b[0] + 50 * math.cos(ang + s), b[1] + 50 * math.sin(ang + s))], fill=col, width=w)


def save(im, n): im.save(os.path.join(A, f'b010_{n}.png'))


# 1 worker painting half the roof white in the sun (hook frame: dark half vs white half)
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im); sun(d); house(d, DARK, WHITE)
d.rectangle([CW // 2 - 40, ROOF - 10, CW // 2 + 40, ROOF + 6], fill=WHITE)                          # wet edge
waves(d, 140, CW // 2 - 60, ROOF - 40)
worker(im, 960, ROOF, .8, mood='happy', arm_l=(-1, .3), arm_r=(-.6, .9), look=(-1, .3))
d = ImageDraw.Draw(im); d.line([(860, ROOF - 60), (790, ROOF - 8)], fill=(140, 90, 50), width=16)
d.rounded_rectangle([700, ROOF - 30, 820, ROOF + 4], radius=12, fill=WHITE, outline=INK, width=7); save(im, 'paint')
# 2 dark roof baking: worker on it shocked + sweating, hot thermometer
im = Image.new('RGB', (CW, CH), HOT); d = ImageDraw.Draw(im); sun(d); house(d, DARK, DARK)
waves(d, 140, CW - 120, ROOF - 40); thermo(d, 150, 700, 400, (230, 50, 40))
worker(im, 820, ROOF, .8, mood='shock', arm_l=(-.6, -.9), arm_r=(.6, -.9), look=(-1, .4), sweat=True); save(im, 'hot')
# 3 cut-open: sun rays soak into dark roof -> red heat arrows into the room; AC box straining
im = Image.new('RGB', (CW, CH), HOT); d = ImageDraw.Draw(im); sun(d); house(d, DARK, DARK, cut=True, room=(255, 205, 185))
for x in (300, 620, 940): ray(d, (x + 300, 700), (x, ROOF - 10), (255, 190, 40))
for x in (260, 560, 860, 1160): ray(d, (x, ROOF + 90), (x, ROOF + 420), (230, 60, 40), 18)
d.rounded_rectangle([960, 1880, 1260, 2060], radius=20, fill=(225, 228, 232), outline=INK, width=9)   # AC unit
for i in range(5): d.line([990, 1910 + i * 30, 1230, 1910 + i * 30], fill=(150, 155, 160), width=6)
for k in range(3): d.arc([1240 + k * 30, 1880, 1320 + k * 30, 2060], 300, 60, fill=INK, width=8)      # rattle lines
worker(im, 520, GROUND, .85, mood='worried', arm_l=(-.9, -.2), arm_r=(.9, -.2), look=(1, -.2), sweat=True); save(im, 'cut')
# 4 white roof: rays bounce back, cool blue room, smug worker, low thermometer
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im); sun(d); house(d, WHITE, WHITE, cut=True, room=(205, 230, 250))
for x in (300, 620, 940):
    ray(d, (x + 300, 700), (x, ROOF - 10), (255, 190, 40), head=False); ray(d, (x, ROOF - 10), (x - 220, 900), (255, 190, 40))
thermo(d, 150, 1650, 120, (60, 130, 230))
worker(im, 820, GROUND, .85, mood='smug', arm_l=(-.9, -.4), arm_r=(.6, .6), look=(-1, -.3)); save(im, 'white')
fs = [Image.open(os.path.join(A, f'b010_{n}.png')).resize((540, 960)) for n in ('paint', 'hot', 'cut', 'white')]
c = Image.new('RGB', (2160, 960)); [c.paste(f, (540 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('B10SHEET', '/tmp/claude-0/b10.png'))
