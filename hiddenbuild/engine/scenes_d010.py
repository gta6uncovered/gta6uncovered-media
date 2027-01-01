"""Code-drawn scenes for d010 (Dubai Strategic Sewerage Tunnels: your flush falls up to 100 m down into a 75 km gravity tunnel;
replaces 100+ pump stations; one 119 m deep pump station at Jebel Ali; AED 80 billion; sewer fee 1 -> 2.8 fils/gallon).
Output: assets/d010_*.png (1440x2560). No AI images, no brand or logo, no real person."""
import os
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
SKY = (170, 210, 240); SAND = (225, 195, 140); SOIL = (170, 125, 85); SOIL2 = (140, 100, 70); ROCK = (115, 95, 80)
CONC = (195, 195, 190); SEW = (120, 110, 60); RED = (225, 50, 45); YEL = (255, 205, 60); PAPER = (250, 244, 232)
WHITE = (248, 248, 245); GLASS = (120, 180, 220); GREEN = (50, 175, 90)
def save(im, n): im.save(os.path.join(A, f'd010_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def ground(d, top):
    d.rectangle([0, top, CW, CH], fill=SOIL)
    for k, col in enumerate((SOIL, SOIL2, ROCK)):
        d.rectangle([0, top + 80 + k * 700, CW, top + 80 + (k + 1) * 700], fill=col)
    d.rectangle([0, top, CW, top + 80], fill=SAND); d.line([0, top, CW, top], fill=INK, width=8)
def arrow(d, x0, y0, x1, y1, col, w=18):
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1, y1), (x1 - 50 * math.cos(a - .5), y1 - 50 * math.sin(a - .5)), (x1 - 50 * math.cos(a + .5), y1 - 50 * math.sin(a + .5))], fill=col)
# 1 hook: tower with a flat + toilet, pipe drops to a deep tunnel ~100 m down, pump crossed out
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
TOP = 1250
d.rectangle([160, 600, 640, TOP], fill=(220, 225, 230), outline=INK, width=10)
for r in range(5):
    for c in range(3): d.rectangle([200 + c * 145, 640 + r * 115, 300 + c * 145, 720 + r * 115], fill=GLASS, outline=INK, width=5)
ground(d, TOP)
d.rectangle([420, TOP, 470, 2150], fill=CONC, outline=INK, width=6); d.line([(445, TOP), (445, 2130)], fill=SEW, width=18)
d.ellipse([260, 2050, 1300, 2420], fill=CONC, outline=INK, width=12); d.ellipse([330, 2100, 1230, 2370], fill=(60, 55, 50))
d.chord([330, 2100, 1230, 2370], 20, 160, fill=SEW)
d.line([(1180, TOP), (1180, 2120)], fill=WHITE, width=8)
for yy in (TOP, 2120): d.line([(1140, yy), (1220, yy)], fill=WHITE, width=8)
ctext(d, '~100 M', 960, 1600, F(96), WHITE, stroke=5)
d.rectangle([780, 960, 1100, 1220], fill=(90, 90, 100), outline=INK, width=8); ctext(d, 'PUMP', 940, 1040, F(70), WHITE)
d.line([(760, 940), (1120, 1240)], fill=RED, width=22); d.line([(1120, 940), (760, 1240)], fill=RED, width=22)
save(im, 'hook')
# 2 cut open: tunnel ring with a bus for scale
im = Image.new('RGB', (CW, CH), SOIL2); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 500, F(110), WHITE, stroke=6)
d.ellipse([120, 800, 1320, 2000], fill=CONC, outline=INK, width=14); d.ellipse([200, 880, 1240, 1920], fill=(60, 55, 50), outline=INK, width=10)
for k in range(12):
    import math
    a = math.radians(k * 30); d.line([(720 + 520 * math.cos(a), 1400 + 520 * math.sin(a)), (720 + 600 * math.cos(a), 1400 + 600 * math.sin(a))], fill=INK, width=6)
d.rounded_rectangle([370, 1340, 1070, 1700], 30, fill=YEL, outline=INK, width=10)
for c in range(4): d.rectangle([410 + c * 160, 1390, 530 + c * 160, 1500], fill=GLASS, outline=INK, width=5)
d.ellipse([430, 1660, 530, 1760], fill=INK); d.ellipse([900, 1660, 1000, 1760], fill=INK)
d.line([(120, 2120), (1320, 2120)], fill=WHITE, width=8)
for xx in (120, 1320): d.line([(xx, 2080), (xx, 2160)], fill=WHITE, width=8)
ctext(d, 'UP TO 6.5 M WIDE', 720, 2180, F(84), WHITE, stroke=5)
save(im, 'cut')
# 3 gravity: long sloping tunnel under the city, arrows downhill, 100+ pump stations crossed out
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
ground(d, 1000)
for i, x in enumerate(range(60, 1400, 230)):
    h = 160 + (i * 70) % 260; d.rectangle([x, 1000 - h, x + 170, 1000], fill=(215, 220, 225), outline=INK, width=6)
d.polygon([(0, 1500), (CW, 2100), (CW, 2300), (0, 1700)], fill=CONC, outline=INK)
d.polygon([(0, 1540), (CW, 2140), (CW, 2260), (0, 1660)], fill=(60, 55, 50))
d.polygon([(0, 1610), (CW, 2210), (CW, 2260), (0, 1660)], fill=SEW)
for k in range(3): arrow(d, 150 + k * 420, 1560 + k * 176, 420 + k * 420, 1672 + k * 176, YEL, 16)
ctext(d, 'GRAVITY', 720, 450, F(130), INK, stroke=0); ctext(d, 'REPLACES 100+ PUMP STATIONS', 720, 620, F(64), RED, stroke=3)
save(im, 'gravity')
# 4 the one giant pump: 119 m deep shaft at the end
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
ground(d, 600)
d.rectangle([460, 600, 980, 2400], fill=CONC, outline=INK, width=12); d.rectangle([520, 600, 920, 2340], fill=(70, 65, 60))
d.rectangle([0, 2000, 520, 2260], fill=CONC, outline=INK, width=8); d.rectangle([0, 2060, 520, 2240], fill=SEW)
d.rounded_rectangle([560, 2060, 880, 2320], 30, fill=(90, 90, 110), outline=INK, width=10); ctext(d, 'PUMP', 720, 2140, F(70), WHITE)
d.rectangle([690, 700, 750, 2060], fill=(150, 150, 160), outline=INK, width=6)
arrow(d, 720, 1900, 720, 800, YEL, 20)
d.line([(1100, 600), (1100, 2320)], fill=WHITE, width=8)
for yy in (600, 2320): d.line([(1060, yy), (1140, yy)], fill=WHITE, width=8)
ctext(d, '119 M', 1230, 1400, F(100), WHITE, stroke=5)
ctext(d, 'ONE DEEP LIFT', 720, 300, F(100), INK)
save(im, 'pump')
# 5 cost: AED 80 billion, per resident
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
for r in range(4):
    for c in range(6):
        x, y = 190 + c * 212, 1000 + r * 260
        d.ellipse([x - 55, y - 110, x + 55, y], fill=(250, 200, 160), outline=INK, width=6); d.rounded_rectangle([x - 75, y, x + 75, y + 120], 30, fill=GREEN if (r + c) % 2 else (60, 120, 200), outline=INK, width=6)
save(im, 'cost')
# 6 your sewer fee: 1 -> 2 -> 2.8 fils per gallon
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'YOUR SEWER FEE', 720, 520, F(110), INK); ctext(d, 'FILS PER GALLON', 720, 660, F(70), INK)
for i, (yr, v) in enumerate((('2015', 1.0), ('2025', 1.5), ('2026', 2.0), ('2027', 2.8))):
    x = 200 + i * 290; h = int(v * 420)
    d.rectangle([x, 2100 - h, x + 200, 2100], fill=RED if yr == '2027' else (120, 160, 210), outline=INK, width=8)
    ctext(d, str(v).rstrip('0').rstrip('.'), x + 100, 2100 - h - 110, F(84), INK); ctext(d, yr, x + 100, 2140, F(64), INK)
save(im, 'fee')
fs = [Image.open(os.path.join(A, f'd010_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'gravity', 'pump', 'cost', 'fee')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/d10.png'))
