"""Code-drawn scenes for b004 (why builders flood a brand-new roof on purpose: the flood test). Output: hiddenbuild/assets/b004_*.png (1440x2560).
No AI images, no brand or logo. Generic villa roof, hose, cut-open roof build-up."""
import os, math, random
from PIL import Image, ImageDraw
from ballhead import CW, CH, shaded, shadow, worker, INK

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
random.seed(4)
WATER = (80, 170, 230)


def grad(top, bot):
    im = Image.new('RGB', (CW, CH)); d = ImageDraw.Draw(im)
    for y in range(CH):
        t = y / CH; d.line([0, y, CW, y], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im


def skyline(d, base=1250, col=(200, 205, 215)):
    for x, w, h in ((0, 160, 420), (170, 120, 640), (300, 200, 360), (520, 110, 760), (640, 180, 480), (850, 140, 560),
                    (1000, 220, 300), (1230, 210, 620)):
        d.rectangle([x, base - h, x + w, base], fill=col)
        for yy in range(base - h + 30, base - 20, 60):
            for xx in range(x + 20, x + w - 20, 40): d.rectangle([xx, yy, xx + 16, yy + 26], fill=tuple(int(c * 0.9) for c in col))


def roof_water(im, y0=1350, y1=2050, depth_alpha=170):
    """Top-down-ish flat roof with parapet, filled with water."""
    d = ImageDraw.Draw(im)
    # parapet (perspective trapezoid)
    outer = [(150, y0), (1290, y0), (1420, y1), (20, y1)]
    d.polygon(outer, fill=(235, 225, 205), outline=INK)
    inner = [(210, y0 + 50), (1230, y0 + 50), (1340, y1 - 40), (100, y1 - 40)]
    d.polygon(inner, fill=(190, 185, 175))
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.polygon(inner, fill=WATER + (depth_alpha,))
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im)
    for _ in range(26):  # ripples / highlights
        x = random.randint(200, 1240); y = random.randint(y0 + 90, y1 - 80); w = random.randint(60, 160)
        d.arc([x - w, y - 12, x + w, y + 12], 200, 340, fill=(220, 245, 255), width=6)
    d.line(outer + [outer[0]], fill=INK, width=8)
    # wall below the roof (house body)
    d.rectangle([20, y1, 1420, CH], fill=(245, 236, 215)); d.line([20, y1, 1420, y1], fill=INK, width=8)
    for x in (140, 620, 1100):
        d.rectangle([x, y1 + 140, x + 220, y1 + 420], fill=(150, 205, 235), outline=INK, width=6)
        d.line([x + 110, y1 + 140, x + 110, y1 + 420], fill=INK, width=5)


# ---------- scene A: brand-new villa roof being flooded with a hose; worker proud ----------
im = grad((110, 175, 235), (240, 220, 180)); d = ImageDraw.Draw(im)
sun = shaded(240, 240, (255, 240, 190), floor=0.9, gloss=False); im.paste(sun, (1080, 300), sun); d = ImageDraw.Draw(im)
skyline(d)
roof_water(im)
d = ImageDraw.Draw(im)
# hose from the left with a big water arc
d.line([0, 1500, 300, 1420, 420, 1180], fill=(40, 140, 60), width=34)
pts = [(420 + t * 8, 1180 - 220 * math.sin(math.pi * t / 60) + t * 4) for t in range(0, 61)]
for k in range(3): d.line([(x, y + k * 16) for x, y in pts], fill=(150, 215, 250), width=22 - k * 5)
for _ in range(30):
    x = random.randint(840, 980); y = random.randint(1380, 1480); r = random.randint(6, 14)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(200, 235, 255))
worker(im, 330, 1620, 0.9, mood='smug', arm_l=(-0.6, 0.5), arm_r=(0.6, -0.9), look=(1, 0))
im.save(os.path.join(A, 'b004_flood.png'))

# ---------- scene B: "most boring swimming pool": worker in a float ring in ankle-deep water, ruler showing it's shallow ----------
im = grad((120, 185, 240), (245, 225, 185)); d = ImageDraw.Draw(im)
skyline(d, base=1150)
roof_water(im, y0=1150, y1=2150, depth_alpha=190)
d = ImageDraw.Draw(im)
# float ring
ring = shaded(520, 200, (255, 90, 90)); im.paste(ring, (450, 1720), ring); d = ImageDraw.Draw(im)
d.ellipse([570, 1765, 850, 1875], fill=WATER)
for a in (0, 90, 180, 270):
    t = math.radians(a + 30); d.line([710 + 220 * math.cos(t), 1820 + 80 * math.sin(t), 710 + 260 * math.cos(t), 1820 + 95 * math.sin(t)], fill='white', width=30)
worker(im, 710, 1880, 0.85, mood='worried', arm_l=(-1.0, -0.2), arm_r=(1.0, -0.2), look=(0.6, 0.4))
d = ImageDraw.Draw(im)
# sunglasses over the eyes (joke)
hs = 300 * 0.85; by = 1880 - 100 * 0.85 - 330 * 0.85; hy0 = by - hs * 0.86; ey = hy0 + hs * 0.5
for ex in (710 - hs * 0.16, 710 + hs * 0.16): d.rounded_rectangle([ex - 38, ey - 26, ex + 38, ey + 30], radius=14, fill=INK)
d.line([710 - hs * 0.16 + 38, ey - 10, 710 + hs * 0.16 - 38, ey - 10], fill=INK, width=8)
# ruler stuck in the water: only the first small mark is wet
rx = 1130
d.rectangle([rx, 1440, rx + 70, 1990], fill=(255, 215, 60), outline=INK, width=6)
for k in range(12):
    yy = 1980 - k * 45; d.line([rx, yy, rx + (40 if k % 2 else 60), yy], fill=INK, width=5)
lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([rx - 30, 1925, rx + 100, 1990], fill=WATER + (170,))
im.paste(lay, (0, 0), lay)
im.save(os.path.join(A, 'b004_pool.png'))

# ---------- scene C: CUT-OPEN roof build-up with water on top; room below; worker with a torch spots a drip ----------
im = grad((60, 70, 90), (40, 45, 60)); d = ImageDraw.Draw(im)
# water layer
d.rectangle([0, 520, CW, 700], fill=WATER)
for x in range(0, CW, 180): d.arc([x, 500, x + 180, 560], 0, 180, fill=(210, 240, 255), width=8)
# layers top -> bottom: tiles, screed, insulation, membrane, concrete slab
layers = [((235, 225, 205), 60, 'tiles'), ((200, 190, 175), 110, 'screed'), ((250, 245, 150), 110, 'insulation'),
          ((30, 30, 35), 40, 'membrane'), ((170, 168, 162), 260, 'slab')]
y = 700
for col, h, name in layers:
    d.rectangle([0, y, CW, y + h], fill=col); d.line([0, y, CW, y], fill=INK, width=6)
    if name == 'tiles':
        for x in range(0, CW, 160): d.line([x, y, x, y + h], fill=INK, width=4)
    if name == 'insulation':
        for x in range(0, CW, 60): d.line([x, y + 10, x + 30, y + h - 10], fill=(220, 210, 100), width=6)
    if name == 'slab':
        for x in range(60, CW, 140):
            for yy in (y + 60, y + h - 60): d.ellipse([x - 16, yy - 16, x + 16, yy + 16], fill=(150, 80, 40), outline=INK, width=4)
        for _ in range(160):
            px, py, r = random.randint(0, CW), random.randint(y + 10, y + h - 10), random.randint(3, 8)
            d.ellipse([px - r, py - r, px + r, py + r], fill=(135, 132, 126))
    y += h
d.line([0, y, CW, y], fill=INK, width=8)
# membrane highlight band (the hidden hero) with a pulse outline
d.rectangle([0, 980, CW, 1020], outline=(255, 205, 60), width=8)
# tear in the membrane + water path down to the ceiling
tx = 980
d.polygon([(tx - 40, 980), (tx + 40, 980), (tx + 10, 1020), (tx - 10, 1020)], fill=WATER)
d.line([tx, 700, tx - 20, 860, tx + 10, 980], fill=WATER, width=14)
d.line([tx, 1020, tx + 15, 1160, tx - 5, 1280], fill=WATER, width=14)
# room below: ceiling paint, wet stain, drip
d.rectangle([0, 1280, CW, CH], fill=(245, 238, 222)); d.line([0, 1280, CW, 1280], fill=INK, width=8)
stain = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(stain).ellipse([tx - 150, 1270, tx + 150, 1350], fill=(150, 130, 90, 140))
im.paste(stain, (0, 0), stain); d = ImageDraw.Draw(im)
d.polygon([(tx, 1360), (tx - 22, 1410), (tx + 22, 1410)], fill=(110, 190, 245)); d.ellipse([tx - 22, 1390, tx + 22, 1435], fill=(110, 190, 245))
d.ellipse([tx - 190, 1230, tx + 190, 1480], outline=(230, 50, 40), width=12)
# torch beam from the worker
beam = Image.new('RGBA', im.size, (0, 0, 0, 0))
ImageDraw.Draw(beam).polygon([(560, 1930), (tx - 160, 1300), (tx + 160, 1330)], fill=(255, 250, 190, 110))
im.paste(beam, (0, 0), beam); d = ImageDraw.Draw(im)
d.rectangle([0, 2300, CW, CH], fill=(200, 180, 150))
worker(im, 430, 2360, 0.95, mood='shock', arm_l=(-0.7, 0.4), arm_r=(0.8, -0.9), look=(1, -1), sweat=True)
d = ImageDraw.Draw(im)
d.rounded_rectangle([520, 1890, 640, 1960], radius=12, fill=(60, 60, 70), outline=INK, width=5)
im.save(os.path.join(A, 'b004_cut.png'))
print('scenes ok')
