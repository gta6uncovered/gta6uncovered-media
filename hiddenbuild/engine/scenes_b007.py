"""Code-drawn scenes for b007 (why a water heater's safety valve drips, and why you never plug it).
Output: hiddenbuild/assets/b007_*.png (1440x2560). No AI images, no brand or logo."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, worker, INK
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
WATER = (70, 160, 230); HOT = (240, 110, 70); STEEL = (190, 198, 208); RED = (225, 50, 40)
FLOOR = 1960; VX = 800  # valve x


def arrow(d, a, b, col=RED, w=24):
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); c, s = math.cos(ang), math.sin(ang)
    d.line([a, (b[0] - 36 * c, b[1] - 36 * s)], fill=col, width=w)
    d.polygon([b, (b[0] - 56 * c + 40 * s, b[1] - 56 * s - 40 * c), (b[0] - 56 * c - 40 * s, b[1] - 56 * s + 40 * c)], fill=col)


def room():
    im = Image.new('RGB', (CW, CH), (206, 230, 234)); d = ImageDraw.Draw(im)
    for x in range(0, CW, 180):
        for y in range(0, FLOOR, 180): d.rectangle([x, y, x + 174, y + 174], fill=(218, 238, 241))
    d.rectangle([0, FLOOR, CW, CH], fill=(214, 202, 184)); d.line([0, FLOOR, CW, FLOOR], fill=INK, width=9)
    for x in range(-600, CW + 600, 240): d.line([(720 + (x - 720) * .75, FLOOR), (720 + (x - 720) * 1.5, CH)], fill=(192, 178, 158), width=5)
    for y in (2080, 2260): d.line([0, y, CW, y], fill=(192, 178, 158), width=5)
    return im


def drop(d, x, y, s=1.0):
    d.polygon([(x, y - 46 * s), (x - 21 * s, y + 2), (x + 21 * s, y + 2)], fill=WATER); d.ellipse([x - 23 * s, y - 14 * s, x + 23 * s, y + 32 * s], fill=WATER)


def pipes(d):
    for x, c in ((1060, (90, 150, 220)), (1180, RED)):
        d.rectangle([x - 22, 1440, x + 22, FLOOR], fill=INK); d.rectangle([x - 14, 1440, x + 14, FLOOR], fill=c)


def tank(im, bulge=0, arrows=False):
    d = ImageDraw.Draw(im); b = bulge
    d.rounded_rectangle([590 - b, 700 - b // 2, 1290 + b, 1480 + b // 3], radius=150 + b, fill=(250, 251, 253), outline=INK, width=11)
    d.rounded_rectangle([645 - b, 755 - b // 2, 1235 + b, 1425 + b // 3], radius=110 + b, fill=STEEL, outline=INK, width=7)
    x0, y0, x1, y1 = 668 - b, 778 - b // 2, 1212 + b, 1402 + b // 3
    g = Image.new('RGB', (x1 - x0, y1 - y0)); gd = ImageDraw.Draw(g)
    for y in range(g.size[1]):
        k = y / g.size[1]; gd.line([0, y, g.size[0], y], fill=tuple(int(HOT[i] * (1 - k) + WATER[i] * k) for i in range(3)) if not arrows else tuple(int(HOT[i] * (1 - k * .5) + RED[i] * k * .5) for i in range(3)))
    m = Image.new('L', g.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=92 + b, fill=255)
    im.paste(g, (x0, y0), m); d = ImageDraw.Draw(im)
    random.seed(7)
    for _ in range(16 if not arrows else 34):
        x, y, r = random.randint(x0 + 70, x1 - 70), random.randint(y0 + 70, y1 - 170), random.randint(7, 17); d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 235, 225), width=5)
    pts = [(940 + 120 * math.sin(t / 5) * 1.3, 1380 - t * 5) for t in range(0, 44)]
    d.line(pts, fill=INK, width=30, joint='curve'); d.line(pts, fill=(255, 190, 60), width=18, joint='curve')  # heating coil
    if arrows:
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (-.75, -.8), (.75, -.8), (-.75, .75), (.75, .75)):
            arrow(d, (cx + dx * 120, cy + dy * 130), (cx + dx * 262, cy + dy * 290), (255, 245, 240), 26)


def valve(d, cork=False, tube=False):
    d.rectangle([VX - 26, 1470, VX + 26, 1560], fill=(214, 168, 70), outline=INK, width=7)
    d.rounded_rectangle([VX - 62, 1540, VX + 62, 1640], radius=20, fill=(230, 184, 80), outline=INK, width=8)
    d.rounded_rectangle([VX + 55, 1562, VX + 150, 1592], radius=12, fill=RED, outline=INK, width=6)  # test lever
    d.rectangle([VX - 24, 1632, VX + 24, 1690], fill=(214, 168, 70), outline=INK, width=7)
    if cork: d.polygon([(VX - 34, 1680), (VX + 34, 1680), (VX + 48, 1760), (VX - 48, 1760)], fill=(176, 120, 70), outline=INK); d.line([VX - 48, 1760, VX + 48, 1760], fill=INK, width=8)
    if tube:
        p = [(VX, 1690), (VX, 1800), (VX - 10, 1850), (VX - 60, FLOOR + 60)]
        d.line(p, fill=INK, width=58, joint='curve'); d.line(p, fill=(150, 215, 235), width=42, joint='curve')
        d.ellipse([VX - 190, FLOOR + 40, VX + 60, FLOOR + 110], fill=(120, 125, 132), outline=INK, width=8)
        for k in range(5): d.line([VX - 150 + k * 42, FLOOR + 58, VX - 150 + k * 42, FLOOR + 94], fill=INK, width=9)
        d.line([(VX - 12, 1850), (VX - 60, FLOOR + 62)], fill=(150, 215, 235), width=42)


def bucket(d):
    d.polygon([(VX - 105, 1845), (VX + 105, 1845), (VX + 78, 2010), (VX - 78, 2010)], fill=(80, 130, 210), outline=INK)
    d.line([(VX - 105, 1845), (VX - 78, 2010), (VX + 78, 2010), (VX + 105, 1845)], fill=INK, width=8, joint='curve'); d.ellipse([VX - 105, 1825, VX + 105, 1868], fill=WATER, outline=INK, width=8)


def save(im, n): im.save(os.path.join(A, f'b007_{n}.png'))


# 1 the drip (tank cut open)
im = room(); d = ImageDraw.Draw(im); pipes(d); tank(im); d = ImageDraw.Draw(im); valve(d); bucket(d)
drop(d, VX, 1745); drop(d, VX, 1812, .6)
arrow(d, (560, 1600), (715, 1680), (255, 195, 30), 26)
worker(im, 290, 2030, .95, mood='worried', arm_l=(-.5, .9), arm_r=(.7, -.7), look=(1, -.2)); save(im, 'drip')
# 2 plugged: tank bulges
im = room(); d = ImageDraw.Draw(im); pipes(d); tank(im, 44, True); d = ImageDraw.Draw(im); valve(d, cork=True)
worker(im, 290, 2030, .95, mood='smug', arm_l=(-.6, -.6), arm_r=(1.1, -.35), look=(1, -.3)); save(im, 'plug')
# 3 worst case: burst with red ripples (F12)
im = room(); cx, cy = 900, 1080
lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
for r, a in ((1150, 60), (900, 95), (680, 140)): ld.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED + (a + 60,), width=44, fill=RED + (a // 3,))
im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im); pipes(d)
random.seed(3)
def star(n, r0, r1, col):
    p = []
    for k in range(n * 2):
        r = (r1 if k % 2 == 0 else r0) * random.uniform(.9, 1.1); t = math.pi * k / n; p.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    d.polygon(p, fill=col); d.line(p + [p[0]], fill=INK, width=10, joint='curve')
star(15, 370, 560, (255, 120, 30)); star(13, 250, 400, (255, 205, 60)); star(11, 130, 230, (255, 250, 235))
for k in range(13):
    t = k * 2 * math.pi / 13 + .2; r = random.randint(560, 720); x, y = cx + r * math.cos(t), cy + r * math.sin(t); s = random.randint(45, 85)
    p = [(x + s * random.uniform(.7, 1.2) * math.cos(q + t), y + s * random.uniform(.7, 1.2) * math.sin(q + t)) for q in (0, 1.4, 2.6, 4.2, 5.3)]
    d.polygon(p, fill=(245, 247, 250) if k % 2 else STEEL); d.line(p + [p[0]], fill=INK, width=8)
worker(im, 270, 2030, .95, mood='shock', arm_l=(-.6, -.9), arm_r=(.6, -.9), look=(1, -1), sweat=True); save(im, 'burst')
# 4 the right way: tube to the floor drain
im = room(); d = ImageDraw.Draw(im); pipes(d); tank(im); d = ImageDraw.Draw(im); valve(d, tube=True)
worker(im, 290, 2030, .95, mood='happy', arm_l=(-.5, -.8), arm_r=(1, -.4), look=(1, -.2)); save(im, 'tube')
fs = [Image.open(os.path.join(A, f'b007_{n}.png')).resize((360, 640)) for n in ('drip', 'plug', 'burst', 'tube')]
c = Image.new('RGB', (1440, 640)); [c.paste(f, (360 * i, 0)) for i, f in enumerate(fs)]; c.save('/tmp/b7.png')
