"""Code-drawn scenes for b011 (your AC makes WATER from air: condensate). Outdoor wall + car, cut-open indoor unit,
sweating cold can, bucket + plants. Output: hiddenbuild/assets/b011_*.png (1440x2560). No AI images, no brand or logo."""
import os, math
from PIL import Image, ImageDraw
from ballhead import CW, CH, worker, INK
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
SKY = (150, 205, 240); SAND = (226, 196, 140); WALL = (236, 214, 176); ROOM = (246, 238, 222)
BLUE = (70, 150, 235); COLD = (120, 200, 255); WARM = (255, 140, 70); GROUND = 2150


def drop(d, x, y, s=1.0, col=BLUE):
    r = 22 * s
    d.polygon([(x, y - 2.2 * r), (x - r, y), (x + r, y)], fill=col)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=INK, width=max(3, int(5 * s)))


def outdoor_unit(d, x, y):
    d.rectangle([x - 20, y + 300, x + 420, y + 320], fill=(120, 120, 125), outline=INK, width=6)         # bracket
    d.rounded_rectangle([x, y, x + 400, y + 300], radius=18, fill=(230, 232, 235), outline=INK, width=10)
    d.ellipse([x + 60, y + 40, x + 280, y + 260], fill=(190, 195, 200), outline=INK, width=8)             # fan grille
    for k in range(4):
        a = k * math.pi / 2 + .4; d.line([(x + 170, y + 150), (x + 170 + 95 * math.cos(a), y + 150 + 95 * math.sin(a))], fill=INK, width=10)


def car(d, x, y):
    d.rounded_rectangle([x, y - 170, x + 620, y - 40], radius=40, fill=(200, 60, 60), outline=INK, width=10)
    d.polygon([(x + 120, y - 170), (x + 190, y - 290), (x + 430, y - 290), (x + 500, y - 170)], fill=(200, 60, 60), outline=INK, width=10)
    d.polygon([(x + 160, y - 175), (x + 210, y - 260), (x + 300, y - 260), (x + 300, y - 175)], fill=(170, 215, 240), outline=INK, width=7)
    d.polygon([(x + 320, y - 175), (x + 320, y - 260), (x + 410, y - 260), (x + 460, y - 175)], fill=(170, 215, 240), outline=INK, width=7)
    for wx in (x + 130, x + 490):
        d.ellipse([wx - 70, y - 110, wx + 70, y + 30], fill=(50, 50, 55), outline=INK, width=8)
        d.ellipse([wx - 30, y - 70, wx + 30, y - 10], fill=(170, 170, 175))


def coil(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=COLD, outline=INK, width=8)
    for x in range(x0 + 20, x1, 30): d.line([x, y0 + 8, x, y1 - 8], fill=(60, 120, 200), width=5)


def arrow(d, a, b, col, w=16):
    d.line([a, b], fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6): d.line([b, (b[0] + 50 * math.cos(ang + s), b[1] + 50 * math.sin(ang + s))], fill=col, width=w)


def save(im, n): im.save(os.path.join(A, f'b011_{n}.png'))


def street():
    im = Image.new('RGB', (CW, CH), SKY); d = ImageDraw.Draw(im)
    d.rectangle([0, 300, 820, GROUND], fill=WALL, outline=INK, width=10)                                  # building wall
    for wy in (480, 1000):
        d.rectangle([180, wy, 520, wy + 300], fill=(170, 215, 240), outline=INK, width=9)
    d.rectangle([0, GROUND, CW, CH], fill=SAND); d.line([0, GROUND, CW, GROUND], fill=INK, width=9)
    return im, d


# 1 hook: wall AC unit drips onto a car, worker below looks up, shocked
im, d = street(); outdoor_unit(d, 700, 900); d.line([(1000, 1220), (1000, 1300)], fill=(240, 240, 240), width=16)
d.line([(1000, 1220), (1000, 1300)], fill=INK, width=4)
for i, y in enumerate((1380, 1500, 1620, 1740)): drop(d, 1000, y, 1.0 - .1 * i)
car(d, 760, GROUND)
worker(im, 420, GROUND, .8, mood='shock', arm_l=(-.6, -.9), arm_r=(.8, -.7), look=(1, -.8)); save(im, 'drip')
# 2 cut-open indoor unit: warm humid air in -> cold coil -> drops -> tray -> pipe outside
im = Image.new('RGB', (CW, CH), ROOM); d = ImageDraw.Draw(im)
d.rounded_rectangle([140, 620, 1300, 1260], radius=40, fill=(245, 246, 248), outline=INK, width=12)      # unit shell (cut)
coil(d, 300, 720, 1140, 980)
for x in range(320, 1140, 110):                                                                          # warm humid air in
    arrow(d, (x + 40, 420), (x, 690), WARM, 14)
    for k in range(3): d.ellipse([x + 15 + k * 22, 470 + k * 60, x + 29 + k * 22, 484 + k * 60], fill=(255, 180, 120))
for x in range(340, 1140, 120): drop(d, x, 1060, .8)
d.rectangle([260, 1150, 1180, 1220], fill=(200, 205, 210), outline=INK, width=8)                       # drip tray
d.rectangle([1180, 1180, 1300, 1215], fill=(200, 200, 200), outline=INK, width=6)
d.line([(1300, 1198), (1440, 1198)], fill=(220, 220, 220), width=30); d.line([(1300, 1182), (1440, 1182)], fill=INK, width=5)
d.line([(1300, 1214), (1440, 1214)], fill=INK, width=5)
for x in range(340, 1140, 160): arrow(d, (x, 1280), (x, 1480), (90, 170, 255), 14)                     # cool air out
worker(im, 720, 2300, .85, mood='happy', arm_l=(-.9, -.6), arm_r=(.9, -.6), look=(0, -1)); save(im, 'cut')
# 3 cold can sweating (no label/brand): same trick
im = Image.new('RGB', (CW, CH), (255, 214, 170)); d = ImageDraw.Draw(im)
d.rounded_rectangle([520, 700, 920, 1400], radius=60, fill=(150, 210, 240), outline=INK, width=12)
d.ellipse([520, 660, 920, 760], fill=(200, 205, 210), outline=INK, width=10)
for (x, y, s) in ((600, 900, .8), (780, 980, .7), (660, 1120, .9), (840, 1200, .6), (580, 1300, .7), (760, 1330, .8)): drop(d, x, y, s, (220, 240, 255))
for (x, y) in ((620, 1500), (800, 1560)): drop(d, x, y, .9)
worker(im, 720, 2350, .85, mood='smug', arm_l=(-.8, -.5), arm_r=(.8, -.5), look=(0, -1)); save(im, 'can')
# 4 bucket under the drain pipe + plants: free water
im, d = street(); outdoor_unit(d, 700, 900); d.line([(1000, 1220), (1000, 1880)], fill=(240, 240, 240), width=18)
d.line([(991, 1220), (991, 1880)], fill=INK, width=4); d.line([(1009, 1220), (1009, 1880)], fill=INK, width=4)
d.polygon([(880, 1900), (1120, 1900), (1090, GROUND), (910, GROUND)], fill=(80, 140, 220), outline=INK, width=10)
d.rectangle([895, 1925, 1105, 1950], fill=COLD)
for px in (1180, 1300):
    d.polygon([(px - 60, 2050), (px + 60, 2050), (px + 45, GROUND), (px - 45, GROUND)], fill=(190, 110, 70), outline=INK, width=8)
    for a in (-.6, 0, .6): d.line([(px, 2050), (px + 110 * math.sin(a), 2050 - 140 * math.cos(a))], fill=(60, 160, 70), width=16)
worker(im, 420, GROUND, .8, mood='happy', arm_l=(-.6, .6), arm_r=(.9, -.2), look=(1, 0)); save(im, 'bucket')
fs = [Image.open(os.path.join(A, f'b011_{n}.png')).resize((540, 960)) for n in ('drip', 'cut', 'can', 'bucket')]
c = Image.new('RGB', (2160, 960)); [c.paste(f, (540 * i, 0)) for i, f in enumerate(fs)]
c.save(os.environ.get('B11SHEET', '/tmp/claude-0/b11.png'))
