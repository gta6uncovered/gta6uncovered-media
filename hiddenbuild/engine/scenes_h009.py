"""Code-drawn scenes for h009 (hydraulic ram pump: no motor, no power; water hammer pushes part of a stream uphill).
Hook stream -> small ram -> pipe up to a hilltop farm tank; cut-open ram (drive pipe, waste valve, delivery valve, air chamber);
the BANG (valve slams, pressure spike); numbers (1.2 m fall -> 7.3 m lift, NC State example); history (1796 paper mill);
tanks filled per day; ending. Output: assets/h009_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
SKY = (196, 228, 248); GRASS = (120, 185, 95); HILL = (95, 160, 80); WATER = (70, 150, 235); PIPE = (110, 110, 120)
IRON = (75, 90, 110); RED = (225, 50, 45); YEL = (255, 205, 60); GREEN = (50, 175, 90); PAPER = (250, 244, 232); TANK = (235, 235, 240)
def save(im, n): im.save(os.path.join(A, f'h009_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def arrow(d, a, b, col, w=16):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6): d.line([b, (b[0] + 50 * math.cos(ang + s), b[1] + 50 * math.sin(ang + s))], fill=col, width=w)
def ram(d, x, y, s=1.0):
    k = lambda v: int(v * s)
    d.rectangle([x - k(110), y - k(70), x + k(110), y + k(70)], fill=IRON, outline=INK, width=k(10))         # body
    d.rounded_rectangle([x - k(70), y - k(330), x + k(70), y - k(70)], radius=k(60), fill=(120, 140, 165), outline=INK, width=k(10))  # air chamber
    d.rectangle([x + k(110), y - k(40), x + k(170), y + k(10)], fill=IRON, outline=INK, width=k(6))           # waste valve
def landscape(title=True):
    im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
    d.polygon([(0, 1500), (500, 700), (900, 900), (CW, 1000), (CW, CH), (0, CH)], fill=HILL)               # hill (left high)
    d.polygon([(0, 2100), (CW, 1700), (CW, CH), (0, CH)], fill=GRASS)
    d.rectangle([260, 520, 560, 760], fill=TANK, outline=INK, width=10); ctext(d, 'TANK', 410, 590, F(70), INK)   # hilltop tank
    d.polygon([(250, 520), (410, 430), (570, 520)], fill=(200, 80, 60), outline=INK)
    d.line([(CW, 1650), (1100, 1780), (900, 1900)], fill=WATER, width=60)                                  # stream from upper right
    d.line([(900, 1900), (760, 2010)], fill=PIPE, width=34)                                                # drive pipe (downhill)
    ram(d, 700, 2050, .8)
    d.line([(650, 1830), (560, 1500), (430, 760)], fill=PIPE, width=24)                                    # delivery pipe uphill
    for i in range(3): d.ellipse([820 + i * 60, 2080 + i * 30, 850 + i * 60, 2110 + i * 30], fill=WATER)  # waste water
    return im, d
# 1 hook: water climbing to the hilltop, no motor
im, d = landscape()
arrow(d, (560, 1380), (460, 900), WATER, 22)
d.ellipse([560, 1880, 860, 2220], outline=RED, width=14)
ctext(d, 'NO MOTOR', 1000, 1180, F(100), 'white', stroke=6); ctext(d, 'NO POWER', 1000, 1310, F(100), YEL, stroke=6)
save(im, 'hook')
# 2 cut open the ram
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 120, F(110), INK); ctext(d, 'THE RAM PUMP', 720, 250, F(90), RED)
d.rectangle([60, 1500, 620, 1600], fill=(160, 200, 240), outline=INK, width=10)                         # drive pipe
for x in range(120, 600, 110): arrow(d, (x, 1550), (x + 70, 1550), WATER, 10)
ctext(d, 'DRIVE PIPE', 340, 1640, F(56), INK); ctext(d, 'STREAM IN', 340, 1710, F(56), (30, 90, 200))
d.rectangle([620, 1440, 1060, 1660], fill=(160, 200, 240), outline=INK, width=12)                       # body
d.rectangle([1060, 1500, 1180, 1600], fill=(200, 200, 205), outline=INK, width=10)                     # waste valve (open)
ctext(d, 'WASTE VALVE', 1180, 1680, F(56), RED)
d.rounded_rectangle([700, 700, 980, 1380], radius=120, fill=(230, 240, 250), outline=INK, width=12)     # air chamber
d.rectangle([712, 1050, 968, 1360], fill=(160, 200, 240))
ctext(d, 'AIR', 840, 830, F(80), INK); ctext(d, 'CUSHION', 840, 920, F(60), INK)
d.polygon([(760, 1440), (920, 1440), (840, 1390)], fill=GREEN, outline=INK); ctext(d, 'ONE-WAY', 480, 1330, F(56), GREEN); ctext(d, 'VALVE', 480, 1395, F(56), GREEN)
d.line([(980, 900), (1260, 900), (1260, 420)], fill=(160, 200, 240), width=60); d.line([(980, 900), (1260, 900), (1260, 420)], fill=INK, width=6)
arrow(d, (1260, 820), (1260, 470), WATER, 16); ctext(d, 'UPHILL', 1180, 340, F(64), INK)
ctext(d, 'TWO VALVES. NOTHING ELSE.', 720, 1900, F(78), INK); save(im, 'cut')
# 3 the bang: valve slams -> pressure spike
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
d.rectangle([60, 1500, 620, 1600], fill=(160, 200, 240), outline=INK, width=10)
d.rectangle([620, 1440, 1060, 1660], fill=(160, 200, 240), outline=INK, width=12)
d.rectangle([1060, 1440, 1090, 1660], fill=RED, outline=INK, width=6)                                  # valve slammed shut
d.rounded_rectangle([700, 700, 980, 1380], radius=120, fill=(230, 240, 250), outline=INK, width=12)
d.rectangle([712, 900, 968, 1360], fill=(160, 200, 240))
for r in (120, 200, 280): d.arc([1075 - r, 1550 - r, 1075 + r, 1550 + r], 300, 60, fill=RED, width=14)
ctext(d, 'BANG!', 1110, 1200, F(130), RED, stroke=8)
arrow(d, (840, 1300), (840, 760), (30, 90, 200), 22)
ctext(d, 'WATER HAMMER', 720, 300, F(110), INK); ctext(d, 'PUSHES WATER UP', 720, 430, F(90), (30, 90, 200))
ctext(d, '20-100 TIMES A MINUTE', 720, 1900, F(80), INK); save(im, 'bang')
# 4 numbers: 1.2 m fall -> 7.3 m lift
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
d.rectangle([0, 2000, CW, CH], fill=GRASS); d.line([0, 2000, CW, 2000], fill=INK, width=8)
d.rectangle([980, 1700, 1300, 2000], fill=WATER, outline=INK, width=8); ctext(d, 'STREAM', 1140, 1780, F(60), 'white', stroke=3)
d.line([(940, 1700), (940, 2000)], fill=INK, width=8); ctext(d, '1.2 m', 800, 1810, F(80), INK)
ram(d, 520, 2000 - 70, .7)
d.line([(520, 1700), (520, 640)], fill=PIPE, width=28)
d.rectangle([380, 440, 660, 640], fill=TANK, outline=INK, width=10)
d.line([(220, 640), (220, 2000)], fill=INK, width=8); ctext(d, '7.3 m', 220, 1200, F(90), RED, stroke=5)
ctext(d, 'FALL 1.2 m', 1000, 700, F(90), INK); ctext(d, 'LIFT 6x HIGHER', 1000, 830, F(90), RED, stroke=4)
save(im, 'numbers')
# 5 history: 1796 paper mill + still running examples
im = Image.new('RGB', (CW, CH), PAPER); d = ImageDraw.Draw(im)
ctext(d, '1796', 720, 300, F(260), INK)
d.rectangle([320, 800, 1120, 1400], fill=(215, 195, 160), outline=INK, width=12)                       # mill
d.polygon([(280, 800), (720, 560), (1160, 800)], fill=(170, 80, 60), outline=INK)
for x in (420, 640, 860): d.rectangle([x, 920, x + 140, 1080], fill=SKY, outline=INK, width=8)
d.rectangle([0, 1400, CW, 1520], fill=WATER)
ctext(d, 'FIRST SELF-RUNNING RAM', 720, 1650, F(80), INK); ctext(d, 'A FRENCH PAPER MILL', 720, 1770, F(80), RED)
save(im, 'history')
# 6 tanks per day: 11 x 1,000 L tanks
im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
d.rectangle([0, 2000, CW, CH], fill=GRASS)
for i in range(11):
    x = 120 + (i % 4) * 310; y = 700 + (i // 4) * 420
    d.rectangle([x, y, x + 220, y + 300], fill=TANK, outline=INK, width=8); d.rectangle([x + 10, y + 120, x + 210, y + 290], fill=WATER)
ctext(d, '~11,000 L A DAY', 720, 300, F(120), INK); ctext(d, '= 11 TANKS. AED 0 POWER', 720, 450, F(84), GREEN, stroke=4)
save(im, 'tanks')
fs = [Image.open(os.path.join(A, f'h009_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'bang', 'numbers', 'history', 'tanks')]
c = Image.new('RGB', (1440, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/h09.png'))
