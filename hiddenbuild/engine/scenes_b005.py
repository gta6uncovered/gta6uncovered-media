"""Code-drawn scenes for b005 (why tilers leave soft gaps in your floor on purpose: movement joints / tile tenting).
Output: hiddenbuild/assets/b005_*.png (1440x2560). No AI images, no brand or logo. Generic sunny terrace, cut-open floor, tented tiles."""
import os, math, random
from PIL import Image, ImageDraw
from ballhead import CW, CH, shaded, shadow, worker, INK

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
random.seed(5)
TILE = (232, 214, 186); TILE2 = (222, 200, 170); GROUT = (150, 140, 130); SEAL = (40, 40, 48); HOT = (235, 70, 40)


def grad(top, bot):
    im = Image.new('RGB', (CW, CH)); d = ImageDraw.Draw(im)
    for y in range(CH):
        t = y / CH; d.line([0, y, CW, y], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im


def sun(im, x, y, r=260):
    s = shaded(r, r, (255, 225, 120), floor=0.9, gloss=False); im.paste(s, (x, y), s)
    d = ImageDraw.Draw(im)
    for k in range(12):
        a = math.radians(k * 30); cx, cy = x + r / 2, y + r / 2
        d.line([cx + math.cos(a) * r * 0.65, cy + math.sin(a) * r * 0.65, cx + math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85], fill=(255, 210, 90), width=14)


def persp_floor(im, y0=1250, y1=CH, cols=8, rows=9, joint_col=4, joint_row=5):
    """Perspective tiled terrace; one black soft joint line across each way."""
    d = ImageDraw.Draw(im)
    top_l, top_r, bot_l, bot_r = 360, 1080, -500, 1940
    def P(u, v):  # u 0..1 across, v 0..1 depth (0 far, 1 near)
        vv = v ** 1.6
        xl = top_l + (bot_l - top_l) * vv; xr = top_r + (bot_r - top_r) * vv
        return (xl + (xr - xl) * u, y0 + (y1 - y0) * vv)
    for i in range(cols):
        for j in range(rows):
            q = [P(i / cols, j / rows), P((i + 1) / cols, j / rows), P((i + 1) / cols, (j + 1) / rows), P(i / cols, (j + 1) / rows)]
            d.polygon(q, fill=TILE if (i + j) % 2 else TILE2, outline=GROUT)
    for i in range(cols + 1):
        d.line([P(i / cols, 0), P(i / cols, 1)], fill=GROUT, width=4)
    # the soft joints (thick black)
    d.line([P(joint_col / cols, 0), P(joint_col / cols, 1)], fill=SEAL, width=26)
    d.line([P(0, joint_row / rows), P(1, joint_row / rows)], fill=SEAL, width=22)
    return P


def tile_row(d, y, x0=0, x1=CW, n=9, h=70, tent_at=None, lift=0):
    """Side view of a row of tiles on adhesive; optionally tented (two tiles lifting into a peak)."""
    w = (x1 - x0) / n
    for k in range(n):
        xa, xb = x0 + k * w + 6, x0 + (k + 1) * w - 6
        if tent_at is not None and k in (tent_at - 1, tent_at):
            # rotated tile: hinge at outer edge, peak at the shared joint
            if k == tent_at - 1:
                pts = [(xa, y), (xb + 6, y - lift), (xb + 6, y - lift - h), (xa, y - h)]
            else:
                pts = [(xa - 6, y - lift), (xb, y), (xb, y - h), (xa - 6, y - lift - h)]
            d.polygon(pts, fill=TILE, outline=INK)
            d.line([pts[0], pts[1]], fill=INK, width=6)
        else:
            d.rectangle([xa, y - h, xb, y], fill=TILE, outline=INK, width=6)
            d.line([xa + 12, y - h + 14, xb - 40, y - h + 14], fill=(250, 240, 222), width=6)


# ---------- scene A: sunny terrace, black soft joints across the new floor; worker smug with a sealant gun ----------
im = grad((100, 170, 235), (250, 225, 180)); d = ImageDraw.Draw(im)
sun(im, 1060, 260)
d = ImageDraw.Draw(im)
# villa wall + window behind the terrace
d.rectangle([0, 820, CW, 1250], fill=(245, 236, 215)); d.line([0, 1250, CW, 1250], fill=INK, width=8)
for x in (120, 860):
    d.rectangle([x, 900, x + 420, 1180], fill=(150, 205, 235), outline=INK, width=6); d.line([x + 210, 900, x + 210, 1180], fill=INK, width=5)
persp_floor(im)
d = ImageDraw.Draw(im)
# arrows to the joints
for (ax, ay, bx, by) in ((1200, 1560, 905, 1700),):
    d.line([ax, ay, bx, by], fill=(255, 205, 60), width=16)
    d.polygon([(bx, by), (bx + 60, by - 10), (bx + 25, by - 55)], fill=(255, 205, 60))
worker(im, 430, 2250, 0.95, mood='smug', arm_l=(-0.8, 0.3), arm_r=(0.9, -0.4), look=(1, 0.3))
d = ImageDraw.Draw(im)
# sealant gun in the right hand
hx, hy = 430 + (250 * 0.95 / 2 - 20 * 0.95) + 0.9 * 150 * 0.95, 2250 - 100 * 0.95 - 330 * 0.95 + 95 * 0.95 - 0.4 * 150 * 0.95
d.rounded_rectangle([hx - 10, hy - 40, hx + 190, hy + 10], radius=12, fill=(220, 60, 50), outline=INK, width=5)
d.rectangle([hx + 190, hy - 26, hx + 260, hy - 4], fill=SEAL)
im.save(os.path.join(A, 'b005_terrace.png'))

# ---------- scene B: CUT-OPEN floor in the sun: tiles + adhesive + screed + slab; thermometer; tiles growing (arrows) ----------
im = grad((120, 180, 240), (255, 220, 170)); d = ImageDraw.Draw(im)
sun(im, 160, 220, 300)
d = ImageDraw.Draw(im)
for k in range(5):  # heat waves
    x = 300 + k * 220
    d.line([(x + 20 * math.sin(t / 8), 700 + t * 6) for t in range(0, 60)], fill=(255, 150, 90), width=8)
y = 1180
tile_row(d, y)
layers = [((215, 215, 210), 50, 'adhesive'), ((200, 190, 175), 160, 'screed'), ((170, 168, 162), 300, 'slab')]
yy = y
for col, h, name in layers:
    d.rectangle([0, yy, CW, yy + h], fill=col); d.line([0, yy, CW, yy], fill=INK, width=6)
    if name == 'slab':
        for _ in range(140):
            px, py, r = random.randint(0, CW), random.randint(yy + 10, yy + h - 10), random.randint(3, 8)
            d.ellipse([px - r, py - r, px + r, py + r], fill=(135, 132, 126))
    yy += h
d.line([0, yy, CW, yy], fill=INK, width=8)
# growth arrows on top of the tiles (red, outward)
for (x, s) in ((260, -1), (1180, 1)):
    d.line([x, 1060, x + s * 170, 1060], fill=HOT, width=20)
    d.polygon([(x + s * 210, 1060), (x + s * 160, 1025), (x + s * 160, 1095)], fill=HOT)
d.line([720, 1060, 560, 1060], fill=HOT, width=20); d.polygon([(520, 1060), (570, 1025), (570, 1095)], fill=HOT)
d.line([720, 1060, 880, 1060], fill=HOT, width=20); d.polygon([(920, 1060), (870, 1025), (870, 1095)], fill=HOT)
# big thermometer on the right
tx = 1200
d.rounded_rectangle([tx - 40, 300, tx + 40, 860], radius=40, fill='white', outline=INK, width=8)
d.ellipse([tx - 80, 820, tx + 80, 980], fill=HOT, outline=INK, width=8)
d.rectangle([tx - 18, 380, tx + 18, 860], fill=HOT)
for k in range(8): d.line([tx + 40, 360 + k * 60, tx + 70, 360 + k * 60], fill=INK, width=6)
# room below / worker sweating, looking at the floor
d.rectangle([0, yy, CW, CH], fill=(245, 236, 215))
worker(im, 720, 2420, 0.95, mood='worried', arm_l=(-0.9, -0.6), arm_r=(0.9, -0.6), look=(0, -1), sweat=True)
im.save(os.path.join(A, 'b005_cut.png'))

# ---------- scene C: no gap -> two tiles pop up like a tent, cracks flying; worker shocked ----------
im = grad((110, 170, 235), (250, 222, 178)); d = ImageDraw.Draw(im)
sun(im, 1080, 240)
d = ImageDraw.Draw(im)
d.rectangle([0, 1500, CW, CH], fill=(200, 190, 175)); d.line([0, 1500, CW, 1500], fill=INK, width=8)
tile_row(d, 1500, n=7, h=80, tent_at=4, lift=330)
d = ImageDraw.Draw(im)
# hollow under the tent
w = CW / 7
d.polygon([(3 * w, 1500), (4 * w, 1500 - 330 + 40), (5 * w, 1500)], fill=(70, 60, 55))
tile_row(d, 1500, n=7, h=80, tent_at=4, lift=330)
d = ImageDraw.Draw(im)
# crack bits + "pop" star
cx_, cy_ = 4 * w, 1500 - 330 - 80
for k in range(10):
    a = math.radians(k * 36 + 10); r1, r2 = 90, 190
    d.line([cx_ + math.cos(a) * r1, cy_ + math.sin(a) * r1 * 0.8, cx_ + math.cos(a) * r2, cy_ + math.sin(a) * r2 * 0.8], fill=(255, 205, 60), width=14)
for _ in range(14):
    x = cx_ + random.randint(-260, 260); y = cy_ + random.randint(-260, 60); s = random.randint(14, 30)
    d.polygon([(x, y), (x + s, y + s // 2), (x + s // 3, y + s)], fill=TILE, outline=INK)
# zigzag crack on the neighbour tile
d.line([(2 * w + 30, 1440), (2 * w + 80, 1470), (2 * w + 120, 1435), (2 * w + 170, 1480)], fill=INK, width=6)
# red push arrows from both sides
for (x, s) in ((180, 1), (CW - 180, -1)):
    d.line([x, 1380, x + s * 220, 1380], fill=HOT, width=22)
    d.polygon([(x + s * 270, 1380), (x + s * 210, 1340), (x + s * 210, 1420)], fill=HOT)
worker(im, 380, 2320, 0.95, mood='shock', arm_l=(-0.9, -0.9), arm_r=(0.9, -0.9), look=(1, -1), sweat=True)
d = ImageDraw.Draw(im)
# repair bill paper in the other corner
d.rounded_rectangle([880, 1850, 1300, 2350], radius=20, fill='white', outline=INK, width=8)
for k in range(6): d.line([930, 1930 + k * 60, 1250 - (k % 2) * 80, 1930 + k * 60], fill=(160, 160, 170), width=10)
d.line([930, 2290, 1250, 2290], fill=HOT, width=16)
im.save(os.path.join(A, 'b005_tent.png'))
print('scenes ok')
