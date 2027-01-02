"""Code-drawn scenes for b024 (why manhole covers are round: a round lid can't fall through its own hole; a square one can, on its diagonal).
Hook square-vs-round, cut-open shaft under the street, square diagonal trick, circle same width every way, 45-135 kg weight, bonus (roll, no lining up, less metal).
Output: assets/b024_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
ROAD = (95, 98, 105); ROAD2 = (120, 123, 130); IRON = (70, 72, 80); IRON2 = (105, 108, 118); SOIL = (150, 112, 80); SOIL2 = (125, 92, 65)
CONC = (185, 182, 175); RED = (225, 50, 45); GREEN = (50, 175, 90); YEL = (255, 205, 60); PAPER = (250, 244, 232); DARK = (30, 30, 34); SKY = (170, 205, 235)
G = 2300
def save(im, n): im.save(os.path.join(A, f'b024_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def street(top=1500):
    im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
    d.rectangle([0, top, CW, CH], fill=ROAD)
    for x in range(60, CW, 360): d.rectangle([x, top + 60, x + 180, top + 85], fill=(235, 235, 235))
    return im, d
def cover(d, cx, cy, rx, ry=None):
    ry = ry or rx
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=IRON, outline=INK, width=10)
    d.ellipse([cx - rx * .82, cy - ry * .82, cx + rx * .82, cy + ry * .82], outline=IRON2, width=8)
    for k in range(-3, 4):
        d.line([cx - rx * .7, cy + k * ry * .2, cx + rx * .7, cy + k * ry * .2], fill=IRON2, width=6)
def tick(d, x, y, s=1.0):
    d.line([(x - 60 * s, y), (x - 15 * s, y + 50 * s), (x + 70 * s, y - 60 * s)], fill=GREEN, width=int(26 * s))
def cross(d, x, y, s=1.0):
    d.line([(x - 60 * s, y - 60 * s), (x + 60 * s, y + 60 * s)], fill=RED, width=int(26 * s)); d.line([(x + 60 * s, y - 60 * s), (x - 60 * s, y + 60 * s)], fill=RED, width=int(26 * s))
def arrow(d, a, b, col, w=14):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6): d.line([b, (b[0] + 45 * math.cos(ang + s), b[1] + 45 * math.sin(ang + s))], fill=col, width=w)
# 1 hook: square lid tipping into its square hole (red X) vs round cover safe (green tick)
im, d = street(1300)
d.rectangle([150, 1650, 610, 1830], fill=DARK, outline=INK, width=8)                       # square hole (perspective)
d.polygon([(260, 1480), (470, 1420), (560, 1760), (350, 1830)], fill=IRON, outline=INK, width=10)   # square lid falling in on edge
cross(d, 380, 1100, 1.3)
d.ellipse([830, 1640, 1330, 1840], fill=DARK, outline=INK, width=8)
cover(d, 1080, 1700, 250, 100); tick(d, 1080, 1100, 1.3)
ctext(d, 'SQUARE', 380, 1930, F(80), 'white', stroke=4); ctext(d, 'ROUND', 1080, 1930, F(80), 'white', stroke=4)
worker(im, 720, 2450, .62, mood='shock', arm_l=(-1.4, -.9), arm_r=(1.4, -.9), look=(-1, 0)); save(im, 'hook')
# 2 cut open: section under the street: cover on a lip, round shaft going down
im = Image.new('RGB', (CW, CH), SOIL); d = ImageDraw.Draw(im)
for y in range(1000, CH, 140): d.line([0, y, CW, y + 30], fill=SOIL2, width=6)
d.rectangle([0, 700, CW, 900], fill=ROAD, outline=INK, width=8)
d.rectangle([420, 900, 1020, CH], fill=CONC, outline=INK, width=10); d.rectangle([480, 900, 960, CH], fill=DARK)
for y in range(1050, CH, 170): d.rectangle([690, y, 750, y + 24], fill=IRON2, outline=INK, width=4)   # ladder rungs
d.rectangle([420, 860, 520, 900], fill=IRON2, outline=INK, width=6); d.rectangle([920, 860, 1020, 900], fill=IRON2, outline=INK, width=6)  # lip/frame
d.rectangle([460, 800, 980, 860], fill=IRON, outline=INK, width=10)                         # lid
ctext(d, 'CUT OPEN', 720, 420, F(110), YEL, stroke=5)
arrow(d, (1230, 640), (1000, 830), YEL); ctext(d, 'IRON LID', 1200, 540, F(70), 'white', stroke=4)
arrow(d, (230, 1150), (440, 900), YEL); ctext(d, 'THIN LIP', 250, 1170, F(70), 'white', stroke=4)
ctext(d, 'ROUND SHAFT', 720, 1500, F(80), 'white', stroke=4)
save(im, 'cut')
# 3 square trick: the diagonal is longer than the side
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'SQUARE LID', 720, 520, F(110), INK)
d.rectangle([370, 800, 1070, 1500], fill=IRON, outline=INK, width=12)
arrow(d, (370, 1580), (1070, 1580), INK, 12); ctext(d, 'SIDE = 1', 720, 1610, F(80), INK)
d.line([(370, 1500), (1070, 800)], fill=RED, width=16); ctext(d, 'DIAGONAL = 1.41', 720, 1750, F(90), RED, stroke=3)
worker(im, 1200, 2500, .55, mood='worried', arm_l=(-1.3, -.7), arm_r=(1.0, -1.2), look=(-1, 0), sweat=True); save(im, 'square')
# 4 round: same width every way
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'ROUND LID', 720, 520, F(110), INK)
cover(d, 720, 1200, 380)
for a in (0, 45, 90, 135):
    r = math.radians(a); d.line([(720 - 380 * math.cos(r), 1200 - 380 * math.sin(r)), (720 + 380 * math.cos(r), 1200 + 380 * math.sin(r))], fill=GREEN, width=14)
ctext(d, 'SAME WIDTH EVERY WAY', 720, 1700, F(84), GREEN, stroke=3); ctext(d, 'NO ANGLE FITS THROUGH', 720, 1830, F(72), INK)
worker(im, 260, 2500, .55, mood='smug', arm_l=(-1.0, .3), arm_r=(1.3, -.7), look=(1, 0)); save(im, 'round')
# 5 weight: worker straining to lift a lid, 45-135 kg
im, d = street(1700)
cover(d, 720, 1880, 300, 110)
ctext(d, '45 - 135 KG', 720, 700, F(140), RED, stroke=6); ctext(d, 'CAST IRON', 720, 880, F(80), INK)
worker(im, 380, 2350, .7, mood='worried', arm_l=(1.2, .6), arm_r=(1.4, .3), look=(1, 0), sweat=True)
worker(im, 1080, 2350, .7, mood='shock', arm_l=(-1.4, .3), arm_r=(-1.2, .6), look=(-1, 0), sweat=True); save(im, 'weight')
# 6 bonus: rolls, no lining up, less metal
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'BONUS', 720, 480, F(120), YEL, stroke=6)
cover(d, 360, 900, 170); arrow(d, (560, 900), (760, 900), INK); ctext(d, 'ROLLS', 360, 1100, F(70), INK)
cover(d, 1080, 900, 170); ctext(d, 'ANY TURN FITS', 1080, 1100, F(64), INK)
d.rectangle([300, 1350, 700, 1750], fill=IRON2, outline=INK, width=10); cover(d, 500, 1550, 200)
ctext(d, 'LESS METAL', 1110, 1480, F(84), GREEN, stroke=3); ctext(d, 'THAN A SQUARE', 1110, 1600, F(64), INK)
worker(im, 720, 2500, .55, mood='happy', arm_l=(-1.2, -.9), arm_r=(1.2, -.9)); save(im, 'bonus')
fs = [Image.open(os.path.join(A, f'b024_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'square', 'round', 'weight', 'bonus')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b24.png'))
