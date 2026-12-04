"""Code-drawn scenes for b001 (ice in Dubai concrete). Output: hiddenbuild/assets/b001_*.png (1440x2560). No AI images."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, shaded, shadow, worker, ice_cube, limb, INK

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
random.seed(7)


def grad(top, bot):
    im = Image.new('RGB', (CW, CH)); d = ImageDraw.Draw(im)
    for y in range(CH):
        t = y / CH; d.line([0, y, CW, y], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im


def stars(d, n=90):
    for _ in range(n):
        x, y, r = random.randint(0, CW), random.randint(0, 1100), random.choice([2, 2, 3, 4])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 240, 255))


def skyline(d, base, col, seed=3):
    rnd = random.Random(seed); x = -20
    while x < CW:
        w = rnd.randint(90, 200); h = rnd.randint(250, 900)
        d.rectangle([x, base - h, x + w, base], fill=col)
        for wy in range(base - h + 30, base - 20, 60):
            for wx in range(x + 18, x + w - 20, 40):
                if rnd.random() < 0.22: d.rectangle([wx, wy, wx + 14, wy + 22], fill=(255, 220, 130))
        x += w + rnd.randint(10, 40)


def mixer_truck(img, x, y, s=1.0, drum=(235, 235, 240)):
    """x,y = rear wheel ground point; truck faces left."""
    d = ImageDraw.Draw(img)
    shadow(img, x - 200 * s, y + 6, 760 * s, 60 * s)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 640 * s, y - 330 * s, x - 430 * s, y - 70 * s], radius=int(30 * s), fill=(220, 60, 50))  # cab
    d.rounded_rectangle([x - 610 * s, y - 300 * s, x - 470 * s, y - 190 * s], radius=int(16 * s), fill=(150, 210, 240))  # window
    d.rectangle([x - 440 * s, y - 120 * s, x + 120 * s, y - 70 * s], fill=(70, 70, 75))  # chassis
    dr = shaded(int(560 * s), int(330 * s), drum)
    dr = dr.rotate(-12, resample=Image.BICUBIC, expand=True)
    img.paste(dr, (int(x - 430 * s), int(y - 470 * s)), dr)
    d = ImageDraw.Draw(img)
    for k in range(4):
        xx = x - 330 * s + k * 120 * s
        d.arc([xx - 70 * s, y - 440 * s, xx + 70 * s, y - 120 * s], 250, 290, fill=(200, 60, 50), width=int(14 * s))
    for wx in (x - 540 * s, x - 120 * s, x + 40 * s):
        w = shaded(int(130 * s), int(130 * s), (50, 50, 55), gloss=False)
        img.paste(w, (int(wx - 65 * s), int(y - 120 * s)), w)
        d.ellipse([wx - 28 * s, y - 83 * s, wx + 28 * s, y - 27 * s], fill=(170, 170, 175))
    return d


def clock(img, cx, cy, r, hh=2, mm=0, face=(250, 250, 245)):
    c = shaded(2 * r, 2 * r, face, floor=0.75); img.paste(c, (cx - r, cy - r), c); d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=14)
    for i in range(12):
        a = math.radians(i * 30); d.line([cx + math.sin(a) * r * 0.78, cy - math.cos(a) * r * 0.78, cx + math.sin(a) * r * 0.9, cy - math.cos(a) * r * 0.9], fill=INK, width=10)
    ah = math.radians((hh % 12) * 30 + mm * 0.5); am = math.radians(mm * 6)
    d.line([cx, cy, cx + math.sin(ah) * r * 0.5, cy - math.cos(ah) * r * 0.5], fill=INK, width=20)
    d.line([cx, cy, cx + math.sin(am) * r * 0.75, cy - math.cos(am) * r * 0.75], fill=INK, width=12)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(220, 60, 50))


# ---------- scene A: 2 a.m. pour with ice ----------
im = grad((10, 16, 48), (52, 58, 96)); d = ImageDraw.Draw(im); stars(d)
moon = shaded(220, 220, (245, 245, 220), floor=0.8); im.paste(moon, (140, 260), moon)
skyline(d, 1700, (26, 30, 56))
glow = Image.new('L', (CW, CH), 0); ImageDraw.Draw(glow).polygon([(1350, 650), (250, 2000), (1440, 2000)], fill=80)
im.paste((255, 236, 170), (0, 0), glow.filter(ImageFilter.GaussianBlur(50)))
d = ImageDraw.Draw(im)
d.rectangle([1330, 600, 1350, 1700], fill=(60, 60, 70)); d.rectangle([1270, 590, 1410, 650], fill=(255, 245, 200))
d.rectangle([0, 1700, CW, CH], fill=(118, 108, 96))
d.polygon([(0, 1960), (CW, 1900), (CW, 2010), (0, 2060)], fill=(165, 165, 160))  # fresh slab
mixer_truck(im, 1080, 1960, 0.95)
d = ImageDraw.Draw(im)
# chute from drum rear (right side) down to slab
d.line([1160, 1610, 1290, 1800], fill=(90, 90, 95), width=40)
d.polygon([(1255, 1790), (1330, 1790), (1350, 1940), (1230, 1940)], fill=(150, 150, 150))
for k in range(16):
    ice_cube(im, 1240 + random.randint(-90, 120), 1700 + random.randint(-60, 260), random.randint(55, 85), random.randint(-30, 30))
clock(im, 1080, 980, 150, 2, 0)
worker(im, 290, 2000, 1.05, mood='smug', arm_l=(-0.6, -0.9), arm_r=(1.0, -0.5))
im.save(os.path.join(A, 'b001_night.png'))

# ---------- scene B: Burj-style supertall under construction at night (generic silhouette, not a logo) ----------
im = grad((8, 12, 40), (40, 48, 88)); d = ImageDraw.Draw(im); stars(d, 140)
skyline(d, 2000, (24, 28, 52), seed=9)
cx = 720; base = 2000; top = 260
for i, (w, h) in enumerate([(430, 0.30), (360, 0.48), (300, 0.63), (230, 0.76), (160, 0.86), (100, 0.94), (50, 1.0)]):
    y0 = base; y1 = base - (base - top) * h
    d.rectangle([cx - w / 2, y1, cx + w / 2, y0], fill=(78, 88, 120))
    d.rectangle([cx - w / 2, y1, cx - w / 2 + w * 0.18, y0], fill=(110, 122, 160))
    for fy in range(int(y1) + 20, int(y0), 46): d.line([cx - w / 2 + 6, fy, cx + w / 2 - 6, fy], fill=(60, 68, 96), width=3)
d.rectangle([cx - 8, 80, cx + 8, top], fill=(78, 88, 120))
# tower crane on top
d.line([cx + 30, 220, cx + 30, 420], fill=(255, 200, 30), width=16); d.line([cx - 220, 230, cx + 330, 230], fill=(255, 200, 30), width=16)
d.line([cx + 300, 230, cx + 300, 420], fill=(200, 200, 200), width=4); d.rectangle([cx - 230, 230, cx - 160, 290], fill=(120, 120, 130))
for k in range(6):  # red aviation lights
    yy = 300 + k * 280; d.ellipse([cx - 10, yy, cx + 10, yy + 20], fill=(255, 70, 60))
# pump line up the face
d.line([cx + 120, base, cx + 120, 700], fill=(255, 140, 30), width=12)
d.rectangle([0, 2000, CW, CH], fill=(110, 100, 90))
worker(im, 1120, 2380, 0.95, mood='shock', arm_l=(-0.7, -1.0), arm_r=(0.8, 0.3), look=(-0.6, -1))
im.save(os.path.join(A, 'b001_tower.png'))

# ---------- scene C: noon heat, cracked slab ----------
im = grad((255, 150, 60), (255, 220, 140)); d = ImageDraw.Draw(im)
sun = shaded(620, 620, (255, 250, 200), floor=1.0, gloss=False); glow = Image.new('L', (CW, CH), 0)
ImageDraw.Draw(glow).ellipse([720, -60, 1520, 740], fill=170); im.paste((255, 255, 200), (0, 0), glow.filter(ImageFilter.GaussianBlur(80)))
im.paste(sun, (820, 40), sun); d = ImageDraw.Draw(im)
for k in range(5):  # heat shimmer
    y = 1450 + k * 70; d.arc([100 + k * 40, y, 600 + k * 40, y + 60], 200, 340, fill=(255, 245, 210), width=8)
d.rectangle([0, 1750, CW, CH], fill=(200, 170, 120))
d.polygon([(0, 1900), (CW, 1820), (CW, 2160), (0, 2260)], fill=(185, 185, 178))
for k in range(9):  # cracks
    x = 120 + k * 150; y = 1950 + random.randint(-40, 120)
    pts = [(x, y)]
    for j in range(5): pts.append((pts[-1][0] + random.randint(-40, 60), pts[-1][1] + random.randint(10, 40)))
    d.line(pts, fill=(70, 65, 60), width=7)
# thermometer
tx, ty = 230, 600
d.rounded_rectangle([tx - 50, ty, tx + 50, ty + 900], radius=50, fill=(250, 250, 250), outline=INK, width=10)
d.rectangle([tx - 22, ty + 60, tx + 22, ty + 860], fill=(230, 40, 40))
b = shaded(190, 190, (230, 40, 40)); im.paste(b, (tx - 95, ty + 800), b); d = ImageDraw.Draw(im)
for k in range(10): d.line([tx + 50, ty + 80 + k * 75, tx + 90, ty + 80 + k * 75], fill=INK, width=8)
worker(im, 860, 2150, 1.2, mood='worried', sweat=True, arm_l=(-1.0, 0.3), arm_r=(0.9, -0.8))
im.save(os.path.join(A, 'b001_heat.png'))
print('scenes ok')
