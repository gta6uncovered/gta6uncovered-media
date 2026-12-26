"""Code-drawn scenes for b017 (the geyser pipe that drips on purpose: T&P relief valve, opens at 150 psi or ~99 C / 210 F).
Bathroom geyser with drip pipe, cut-open tank + valve, valve close-up (spring), 'never plug it', the lever test.
Output: assets/b017_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from ballhead import CW, CH, worker, INK
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(R, 'assets')
def F(s): return ImageFont.truetype(os.path.join(R, '..', 'tools', 'fonts', 'ab.ttf'), s)
TILE = (215, 232, 240); TILE2 = (190, 212, 224); FLOOR = (170, 180, 190); RED = (225, 50, 45); GREEN = (50, 175, 90)
BRASS = (215, 170, 60); WHITE = (248, 248, 245); WATER = (90, 160, 230); HOT = (235, 110, 70); G = 2300
def save(im, n): im.save(os.path.join(A, f'b017_{n}.png'))
def ctext(d, s, x, y, f, c, stroke=0):
    d.text((x - d.textlength(s, font=f) / 2, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=INK)
def bathroom():
    im = Image.new('RGB', (CW, CH), TILE); d = ImageDraw.Draw(im)
    for x in range(0, CW, 180): d.line([x, 0, x, G - 60], fill=TILE2, width=4)
    for y in range(0, G - 60, 180): d.line([0, y, CW, y], fill=TILE2, width=4)
    d.rectangle([0, G - 60, CW, CH], fill=FLOOR); d.line([0, G - 60, CW, G - 60], fill=INK, width=9)
    return im, d
def geyser(d, x, y, w=520, h=900, cut=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=w // 2 - 20, fill=WHITE, outline=INK, width=10)
    if cut:
        d.rounded_rectangle([x + 40, y + 60, x + w - 40, y + h - 60], radius=w // 2 - 60, fill=WATER, outline=INK, width=6)
        for i in range(5):                                             # heating element zig-zag
            yy = y + h - 180 - i * 22
            d.line([(x + 120, yy), (x + w - 120, yy - 11)], fill=HOT, width=14)
        for (bx, by) in ((x + 180, y + 500), (x + 320, y + 380), (x + 250, y + 260)):
            d.ellipse([bx - 18, by - 18, bx + 18, by + 18], outline=WHITE, width=5)
    if not cut:                                                        # dial + cold in / hot out pipes
        cx, cy = x + w // 2, y + h // 2
        d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=(235, 235, 235), outline=INK, width=8)
        d.line([(cx, cy), (cx + 50, cy - 50)], fill=RED, width=10)
        d.pieslice([cx - 70, cy - 70, cx + 70, cy + 70], 200, 340, fill=None, outline=HOT, width=8)
    for k, col in ((0.32, WATER), (0.68, HOT)):
        d.rectangle([x + w * k - 18, y + h - 10, x + w * k + 18, y + h + 120], fill=col, outline=INK, width=5)
    # T&P valve on the top-right shoulder + drain pipe down the side
    vx, vy = x + w - 70, y + 140
    d.rectangle([vx, vy - 30, vx + 90, vy + 40], fill=BRASS, outline=INK, width=6)
    d.rectangle([vx + 70, vy - 80, vx + 150, vy - 55], fill=BRASS, outline=INK, width=5)   # lever
    d.rectangle([vx + 90, vy - 5, vx + 140, vy + 25], fill=BRASS, outline=INK, width=5)
    d.rectangle([vx + 110, vy + 25, vx + 140, G - 140], fill=(200, 200, 205), outline=INK, width=5)
    if cut: d.line([(vx + 20, vy + 10), (vx - 140, vy + 210)], fill=BRASS, width=16)      # probe into the water
    return vx + 125, G - 140                                            # pipe outlet
def drop(d, x, y, s=1.0):
    d.polygon([(x, y - 40 * s), (x - 22 * s, y), (x + 22 * s, y)], fill=WATER)
    d.ellipse([x - 22 * s, y - 16 * s, x + 22 * s, y + 26 * s], fill=WATER, outline=INK, width=3)
# 1 hook: geyser with a dripping pipe, worker shocked
im, d = bathroom()
px, py = geyser(d, 200, 560)
drop(d, px, py + 60); drop(d, px, py + 140, .8)
d.ellipse([px - 90, G - 50, px + 90, G - 20], fill=(120, 130, 140))
worker(im, 1200, G, 1.0, mood='shock', arm_l=(-1.4, -.9), arm_r=(1.2, -.9), look=(-1, 0)); save(im, 'hook')
# 2 cut open the tank: hot water + the valve's probe
im = Image.new('RGB', (CW, CH), (250, 244, 232)); d = ImageDraw.Draw(im)
ctext(d, 'CUT OPEN', 720, 110, F(110), INK); ctext(d, 'THE GEYSER', 720, 240, F(90), RED)
geyser(d, 330, 520, w=640, h=1300, cut=True)
ctext(d, 'SAFETY VALVE', 1060, 420, F(64), INK)
d.line([(1060, 500), (1010, 600)], fill=INK, width=8)
ctext(d, 'HOT WATER', 650, 1950, F(70), WATER, stroke=3); save(im, 'cut')
# 3 valve close-up: spring holds a disc shut; pressure pushes it up
im = Image.new('RGB', (CW, CH), (250, 244, 232)); d = ImageDraw.Draw(im)
ctext(d, 'INSIDE THE VALVE', 720, 110, F(100), INK)
d.rounded_rectangle([420, 400, 1020, 1700], radius=60, fill=BRASS, outline=INK, width=12)
d.rectangle([500, 460, 940, 1640], fill=(250, 235, 200), outline=INK, width=6)
for i in range(9):                                                     # spring
    y = 560 + i * 70
    d.line([(560, y), (880, y + 35)], fill=INK, width=14); d.line([(880, y + 35), (560, y + 70)], fill=INK, width=14)
d.rectangle([540, 1230, 900, 1300], fill=RED, outline=INK, width=6)    # disc
d.rectangle([640, 1300, 800, 1640], fill=WATER)
for x in (680, 760):                                                    # pressure arrows
    d.line([(x, 1600), (x, 1340)], fill=WHITE, width=16); d.polygon([(x - 34, 1360), (x + 34, 1360), (x, 1310)], fill=WHITE)
ctext(d, 'SPRING', 1170, 800, F(70), INK); ctext(d, 'PRESSURE', 1170, 1450, F(70), WATER, stroke=3)
save(im, 'valve')
# 4 never plug it: cork in the pipe, tank bulging
im, d = bathroom()
px, py = geyser(d, 200, 560)
d.rectangle([px - 40, py - 40, px + 40, py + 20], fill=(170, 120, 70), outline=INK, width=5)
for a in range(0, 360, 45):
    r1, r2 = 330, 420; cx, cy = 460, 970
    d.line([(cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a))),
            (cx + r2 * math.cos(math.radians(a)), cy + r2 * math.sin(math.radians(a)))], fill=RED, width=12)
d.line([(px - 140, py - 140), (px + 140, py + 120)], fill=RED, width=26); d.line([(px - 140, py + 120), (px + 140, py - 140)], fill=RED, width=26)
ctext(d, 'NEVER PLUG IT', 720, 300, F(120), RED, stroke=6)
worker(im, 1210, G, .95, mood='worried', arm_l=(-1.5, -.4), arm_r=(1.0, -1.2), look=(-1, -.3), sweat=True); save(im, 'plug')
# 5 the free test: bucket under the pipe, lift the lever
im, d = bathroom()
px, py = geyser(d, 160, 560)
d.polygon([(px - 120, G - 330), (px + 120, G - 330), (px + 90, G - 70), (px - 90, G - 70)], fill=(80, 140, 220), outline=INK)
d.line([(px - 120, G - 330), (px + 120, G - 330)], fill=INK, width=10)
drop(d, px, G - 400)
ctext(d, 'LIFT THE LEVER', 720, 260, F(110), INK); ctext(d, 'EVERY 6-12 MONTHS', 720, 400, F(80), GREEN, stroke=3)
worker(im, 1130, G, 1.0, mood='happy', arm_l=(-1.6, -1.6), arm_r=(1.0, -.4), look=(-1, -1)); save(im, 'test')
fs = [Image.open(os.path.join(A, f'b017_{n}.png')).resize((240, 427)) for n in ('hook', 'cut', 'valve', 'plug', 'test')]
c = Image.new('RGB', (1200, 427)); [c.paste(f, (240 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('SHEET', '/tmp/b17.png'))
