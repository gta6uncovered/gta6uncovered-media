"""Code-drawn scenes for b003 (why builders make concrete cubes just to crush them). Output: hiddenbuild/assets/b003_*.png (1440x2560). No AI images.
Generic site / lab / compression machine, no brand or logo."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, shaded, shadow, worker, INK

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
random.seed(3)
GREY = (168, 166, 160)


def grad(top, bot):
    im = Image.new('RGB', (CW, CH)); d = ImageDraw.Draw(im)
    for y in range(CH):
        t = y / CH; d.line([0, y, CW, y], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im


def cube(img, x, y, s, col=GREY, cracks=0, alpha=255):
    """Isometric concrete cube, centre-bottom at (x, y), edge ~s px. cracks = number of crack lines."""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    h = s * 0.5
    top = [(x - s, y - s - h), (x, y - s - 2 * h), (x + s, y - s - h), (x, y - s)]
    left = [(x - s, y - s - h), (x, y - s), (x, y), (x - s, y - h)]
    right = [(x, y - s), (x + s, y - s - h), (x + s, y - h), (x, y)]
    sh = lambda c, k: tuple(int(v * k) for v in c) + (alpha,)
    d.polygon(top, fill=sh(col, 1.12)); d.polygon(left, fill=sh(col, 0.92)); d.polygon(right, fill=sh(col, 0.72))
    for poly in (top, left, right): d.line(poly + [poly[0]], fill=INK + (alpha,), width=max(3, int(s * 0.03)))
    # speckle (aggregate)
    for _ in range(int(s * 0.6)):
        px, py = random.uniform(x - s * 0.9, x + s * 0.9), random.uniform(y - s * 1.3, y - h * 0.3)
        r = random.uniform(2, s * 0.03)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(120, 118, 112, int(alpha * 0.6)))
    for k in range(cracks):
        sx = x + random.uniform(-s * 0.8, s * 0.8); sy = y - s - h * 0.5 + random.uniform(-10, 10)
        pts = [(sx, sy)]
        for _ in range(6):
            sx += random.uniform(-s * 0.12, s * 0.12); sy += s * 0.2; pts.append((sx, sy))
        d.line(pts, fill=INK + (alpha,), width=max(4, int(s * 0.04)))
    img.paste(lay, (0, 0), lay)


def arrow(d, x0, y0, x1, y1, col=(255, 255, 255), w=22):
    d.line([x0, y0, x1, y1], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0); hh = w * 2.6
    d.polygon([(x1 + math.cos(a) * hh * 0.6, y1 + math.sin(a) * hh * 0.6),
               (x1 + math.cos(a + 2.4) * hh, y1 + math.sin(a + 2.4) * hh),
               (x1 + math.cos(a - 2.4) * hh, y1 + math.sin(a - 2.4) * hh)], fill=col)


def ground(d, y=2050, col=(196, 160, 110)):
    d.rectangle([0, y, CW, CH], fill=col); d.rectangle([0, y, CW, y + 18], fill=tuple(int(c * 0.87) for c in col))


# ---------- scene A: site, mixer truck behind, worker with a hammer smashing a little cube ----------
im = grad((110, 170, 230), (235, 215, 175)); d = ImageDraw.Draw(im)
sun = shaded(240, 240, (255, 240, 190), floor=0.9, gloss=False); im.paste(sun, (1100, 330), sun); d = ImageDraw.Draw(im)
for x, h in ((30, 700), (200, 980), (1210, 820)):  # half-built frames
    d.rectangle([x, 2050 - h, x + 180, 2050], fill=(175, 170, 165), outline=(140, 135, 130), width=6)
    for yy in range(2050 - h, 2050, 140): d.line([x, yy, x + 180, yy], fill=(140, 135, 130), width=10)
# mixer truck (generic)
tx, ty = 760, 1720
d.rounded_rectangle([tx + 280, ty - 220, tx + 520, ty + 40], radius=26, fill=(240, 240, 240), outline=INK, width=6)
d.rectangle([tx + 330, ty - 180, tx + 480, ty - 90], fill=(150, 210, 240), outline=INK, width=5)
d.rectangle([tx - 260, ty - 10, tx + 520, ty + 60], fill=(90, 90, 95))
drum = shaded(560, 340, (230, 120, 40)); drum = drum.rotate(-12, expand=True, resample=Image.BICUBIC)
im.paste(drum, (tx - 300, ty - 380), drum); d = ImageDraw.Draw(im)
for k in range(4): d.arc([tx - 260 + k * 110, ty - 330, tx - 120 + k * 110, ty - 40], 250, 290, fill=(150, 70, 20), width=14)
for wx in (tx - 170, tx + 40, tx + 420):
    w = shaded(150, 150, (50, 50, 55), floor=0.6); im.paste(w, (wx - 75, ty + 10), w)
d = ImageDraw.Draw(im)
ground(d)
# table + smashed cube with flying bits
d.rectangle([780, 1960, 1260, 1995], fill=(130, 90, 60)); d.rectangle([800, 1995, 830, 2140], fill=(110, 75, 50)); d.rectangle([1210, 1995, 1240, 2140], fill=(110, 75, 50))
cube(im, 1020, 1960, 120, cracks=4)
d = ImageDraw.Draw(im)
for _ in range(14):
    a = random.uniform(-2.8, -0.3); r = random.uniform(180, 330); bx, by = 1020 + math.cos(a) * r, 1800 + math.sin(a) * r
    q = random.uniform(16, 34); d.polygon([(bx - q, by), (bx, by - q), (bx + q * 0.8, by + q * 0.3)], fill=(150, 148, 142), outline=INK)
for a in (-2.4, -1.9, -1.2, -0.7):
    d.line([1020 + math.cos(a) * 120, 1790 + math.sin(a) * 120, 1020 + math.cos(a) * 200, 1790 + math.sin(a) * 200], fill=(255, 255, 255), width=12)
worker(im, 470, 2330, 1.05, mood='smug', arm_l=(-0.6, 0.6), arm_r=(0.9, -0.8), look=(1, 0))
d = ImageDraw.Draw(im)
hx, hy = 470 + 105 + 135, 2330 - 100 * 1.05 - 330 * 1.05 + 95 * 1.05 - 0.8 * 158  # raised hand
d.line([hx, hy, hx + 140, hy - 200], fill=(140, 95, 55), width=26)
d.rounded_rectangle([hx + 70, hy - 300, hx + 230, hy - 200], radius=14, fill=(90, 90, 100), outline=INK, width=6)
im.save(os.path.join(A, 'b003_smash.png'))

# ---------- scene B: lab "spa" - cubes in a water tank for 28 days, rubber duck, calendar ----------
im = grad((215, 235, 240), (175, 205, 215)); d = ImageDraw.Draw(im)
for x in range(0, CW, 160): d.line([x, 0, x, 1500], fill=(200, 222, 228), width=4)  # tiles
for y in range(0, 1500, 160): d.line([0, y, CW, y], fill=(200, 222, 228), width=4)
# calendar
d.rounded_rectangle([960, 560, 1340, 960], radius=20, fill='white', outline=INK, width=6)
d.rectangle([960, 560, 1340, 660], fill=(230, 60, 50)); d.ellipse([1010, 540, 1040, 580], fill=INK); d.ellipse([1260, 540, 1290, 580], fill=INK)
for r in range(3):
    for c in range(5):
        x0, y0 = 990 + c * 68, 690 + r * 85
        d.rectangle([x0, y0, x0 + 50, y0 + 60], outline=(180, 180, 180), width=3)
        d.line([x0 + 6, y0 + 8, x0 + 44, y0 + 52], fill=(230, 60, 50), width=6); d.line([x0 + 44, y0 + 8, x0 + 6, y0 + 52], fill=(230, 60, 50), width=6)
# tank
tx0, tx1, ty0, ty1 = 120, 1320, 1250, 1980
d.rectangle([tx0 - 20, ty0 - 20, tx1 + 20, ty1 + 20], fill=(90, 100, 110))
d.rectangle([tx0, ty0 + 70, tx1, ty1], fill=(150, 205, 235))
for k, x in enumerate(range(260, 1260, 250)):
    for j, yy in enumerate((1690, 1930)):
        cube(im, x + (j * 60), yy, 80)
wat = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(wat).rectangle([tx0, ty0 + 70, tx1, ty1], fill=(60, 150, 225, 90))
im.paste(wat, (0, 0), wat); d = ImageDraw.Draw(im)
d.line([tx0, ty0 + 70, tx1, ty0 + 70], fill=(220, 245, 255), width=8)
for _ in range(40):
    bx, by, r = random.randint(tx0 + 30, tx1 - 30), random.randint(ty0 + 100, ty1 - 30), random.randint(6, 16)
    d.ellipse([bx - r, by - r, bx + r, by + r], outline=(230, 250, 255), width=4)
# rubber duck (joke)
dk = shaded(170, 120, (255, 215, 40)); im.paste(dk, (880, ty0 - 10), dk)
dh = shaded(100, 100, (255, 215, 40)); im.paste(dh, (960, ty0 - 80), dh); d = ImageDraw.Draw(im)
d.polygon([(1055, ty0 - 40), (1105, ty0 - 28), (1055, ty0 - 15)], fill=(255, 130, 30)); d.ellipse([1010, ty0 - 60, 1028, ty0 - 42], fill=INK)
# thermometer
d.rounded_rectangle([1360, 1120, 1400, 1500], radius=20, fill='white', outline=INK, width=5)
d.ellipse([1345, 1470, 1415, 1540], fill=(230, 60, 50), outline=INK, width=5); d.rectangle([1372, 1300, 1388, 1480], fill=(230, 60, 50))
d.rectangle([0, 2000, CW, CH], fill=(150, 160, 165))
worker(im, 380, 2380, 1.0, mood='happy', arm_l=(-0.8, 0.3), arm_r=(0.9, -0.5), look=(1, -0.3))
d = ImageDraw.Draw(im)  # towel over the arm
d.rounded_rectangle([470, 2010, 640, 2080], radius=16, fill=(255, 255, 255), outline=INK, width=5)
im.save(os.path.join(A, 'b003_spa.png'))

# ---------- scene C: CUT-OPEN compression machine crushing the cube, big gauge, shocked worker ----------
im = grad((40, 45, 60), (95, 100, 120)); d = ImageDraw.Draw(im)
fx0, fx1 = 260, 1180
d.rectangle([fx0, 520, fx0 + 110, 2040], fill=(70, 120, 190), outline=INK, width=8)
d.rectangle([fx1 - 110, 520, fx1, 2040], fill=(70, 120, 190), outline=INK, width=8)
d.rectangle([fx0, 520, fx1, 700], fill=(70, 120, 190), outline=INK, width=8)
d.rectangle([fx0, 1780, fx1, 2040], fill=(70, 120, 190), outline=INK, width=8)
# piston + upper platen pressing down
cx = (fx0 + fx1) // 2
d.rectangle([cx - 90, 700, cx + 90, 1040], fill=(190, 195, 205), outline=INK, width=6)
d.rectangle([cx - 230, 1040, cx + 230, 1110], fill=(150, 155, 165), outline=INK, width=6)
d.rectangle([cx - 230, 1700, cx + 230, 1780], fill=(150, 155, 165), outline=INK, width=6)
# cube front view, cracked (hourglass failure)
d.rectangle([cx - 200, 1110, cx + 200, 1700], fill=GREY, outline=INK, width=8)
for _ in range(120):
    px, py, r = random.randint(cx - 190, cx + 190), random.randint(1120, 1690), random.randint(3, 9)
    d.ellipse([px - r, py - r, px + r, py + r], fill=(130, 128, 122))
d.polygon([(cx - 200, 1110), (cx - 60, 1405), (cx - 200, 1700)], fill=(95, 92, 88))
d.polygon([(cx + 200, 1110), (cx + 60, 1405), (cx + 200, 1700)], fill=(95, 92, 88))
for pts in (((cx - 120, 1130), (cx - 70, 1280), (cx - 110, 1400), (cx - 60, 1560), (cx - 100, 1690)),
            ((cx + 110, 1130), (cx + 60, 1300), (cx + 100, 1420), (cx + 70, 1680))):
    d.line(pts, fill=INK, width=8)
for k in range(5):
    q = 22 + k * 4; bx, by = cx + (-1) ** k * (240 + k * 25), 1300 + k * 70
    d.polygon([(bx - q, by), (bx, by - q), (bx + q, by + q * 0.4)], fill=(150, 148, 142), outline=INK)
for x in (cx - 160, cx, cx + 160): arrow(d, x, 560, x, 690, col=(255, 90, 60), w=20)
# big gauge (no number on it; card shows the number)
gx, gy, gr = 1180, 420, 170
g = shaded(2 * gr, 2 * gr, (245, 245, 240), floor=0.85, gloss=False); im.paste(g, (gx - gr, gy - gr), g); d = ImageDraw.Draw(im)
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=INK, width=10)
for a in range(150, 391, 20):
    t = math.radians(a); d.line([gx + math.cos(t) * 120, gy + math.sin(t) * 120, gx + math.cos(t) * 150, gy + math.sin(t) * 150], fill=INK, width=6)
d.arc([gx - 135, gy - 135, gx + 135, gy + 135], 330, 390, fill=(230, 50, 40), width=22)
t = math.radians(375); d.line([gx, gy, gx + math.cos(t) * 130, gy + math.sin(t) * 130], fill=(230, 50, 40), width=12)
d.ellipse([gx - 20, gy - 20, gx + 20, gy + 20], fill=INK)
d.line([gx - 40, gy + gr, fx1 - 60, 520], fill=INK, width=8)
d.rectangle([0, 2040, CW, CH], fill=(120, 125, 135))
worker(im, 1180, 2400, 0.95, mood='shock', arm_l=(-0.8, -1.0), arm_r=(0.8, -1.0), look=(-0.8, -0.6), sweat=True)
im.save(os.path.join(A, 'b003_press.png'))
print('scenes ok')
