"""Code-drawn scenes for b002 (why tower cranes are left free to spin in a storm). Output: hiddenbuild/assets/b002_*.png (1440x2560). No AI images.
Generic hammerhead tower crane, no brand/logo."""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
from ballhead import CW, CH, shaded, shadow, worker, INK

A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
random.seed(11)
YEL = (255, 200, 30); YEL_D = (200, 150, 20)


def grad(top, bot):
    im = Image.new('RGB', (CW, CH)); d = ImageDraw.Draw(im)
    for y in range(CH):
        t = y / CH; d.line([0, y, CW, y], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im


def lattice_v(d, x, y0, y1, w, col=YEL, lw=8):
    d.line([x - w / 2, y0, x - w / 2, y1], fill=col, width=lw + 4); d.line([x + w / 2, y0, x + w / 2, y1], fill=col, width=lw + 4)
    y = y1; s = 1
    while y > y0:
        yn = max(y0, y - w); d.line([x - s * w / 2, y, x + s * w / 2, yn], fill=col, width=lw); y = yn; s = -s


def lattice_h(d, x0, x1, y, h, col=YEL, lw=7):
    if abs(x1 - x0) < 4: return
    d.line([x0, y, x1, y], fill=col, width=lw + 3); d.line([x0, y + h, x1, y + h], fill=col, width=lw + 3)
    step = h * (1 if x1 > x0 else -1); x = x0; s = 1
    while (x1 - x) * (1 if x1 > x0 else -1) > 0:
        xn = x + step
        if (x1 - xn) * (1 if x1 > x0 else -1) < 0: xn = x1
        d.line([x, y + (h if s > 0 else 0), xn, y + (0 if s > 0 else h)], fill=col, width=lw); x = xn; s = -s


def crane(img, mx, ground, top, jl=620, jr=330, f=1.0, tilt=0, rooster=False):
    """Hammerhead tower crane, side view. f = jib foreshortening (1 side-on, ~0.12 end-on). tilt in degrees (drawn on own layer)."""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lattice_v(d, mx, top, ground, 70)
    d.rectangle([mx - 70, ground - 10, mx + 70, ground + 20], fill=(120, 120, 125))
    jy = top - 60
    # slewing ring + cab
    d.rectangle([mx - 50, top - 20, mx + 50, top + 10], fill=(90, 90, 95))
    d.rounded_rectangle([mx + 36, top - 12, mx + 120, top + 70], radius=12, fill=(235, 235, 235), outline=INK, width=5)
    d.rectangle([mx + 52, top + 4, mx + 108, top + 40], fill=(150, 210, 240))
    # jib (left) and counter-jib (right)
    lattice_h(d, mx, mx - jl * f, jy, 46)
    lattice_h(d, mx, mx + jr * f, jy, 40)
    # counterweights
    cw0 = mx + jr * f * 0.6; cw1 = mx + jr * f * 0.95
    if f > 0.3: d.rectangle([cw0, jy + 40, cw1, jy + 130], fill=(150, 150, 155), outline=INK, width=4)
    else: d.rectangle([mx + 10, jy + 40, mx + 60, jy + 130], fill=(150, 150, 155), outline=INK, width=4)
    # trolley + hook
    tx = mx - jl * f * 0.7
    d.rectangle([tx - 22, jy + 44, tx + 22, jy + 66], fill=(90, 90, 95)); d.line([tx, jy + 66, tx, jy + 460], fill=(60, 60, 60), width=4)
    d.polygon([(tx - 16, jy + 460), (tx + 16, jy + 460), (tx + 8, jy + 500), (tx - 8, jy + 500)], fill=(220, 60, 50))
    # red tip light
    d.ellipse([mx - jl * f - 16, jy - 16, mx - jl * f + 16, jy + 16], fill=(255, 70, 60))
    if rooster:  # joke: weathervane rooster on the apex
        rx, ry = mx, jy - 30
        d.line([rx, ry, rx, ry - 110], fill=INK, width=8)
        d.polygon([(rx - 70, ry - 120), (rx + 20, ry - 170), (rx + 60, ry - 150), (rx + 45, ry - 115), (rx + 80, ry - 100), (rx - 10, ry - 95)], fill=(40, 40, 45))
        d.polygon([(rx + 20, ry - 170), (rx + 30, ry - 195), (rx + 45, ry - 168)], fill=(220, 60, 50))
        d.line([rx - 60, ry - 60, rx + 60, ry - 60], fill=INK, width=6)
        for t, (x, y) in (('N', (rx - 12, ry - 92)),):
            pass
    if tilt:
        lay = lay.rotate(tilt, center=(mx, ground), resample=Image.BICUBIC)
    img.paste(lay, (0, 0), lay)


def arrow(d, x0, y0, x1, y1, col=(255, 255, 255), w=22):
    d.line([x0, y0, x1, y1], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0); h = w * 2.6
    d.polygon([(x1 + math.cos(a) * h * 0.6, y1 + math.sin(a) * h * 0.6),
               (x1 + math.cos(a + 2.4) * h, y1 + math.sin(a + 2.4) * h),
               (x1 + math.cos(a - 2.4) * h, y1 + math.sin(a - 2.4) * h)], fill=col)


def dust(im, n=70, col=(255, 230, 180)):
    lay = Image.new('L', im.size, 0); d = ImageDraw.Draw(lay)
    for _ in range(n):
        x, y = random.randint(-200, CW), random.randint(500, 2300); L = random.randint(120, 380)
        d.line([x, y, x + L, y + L * 0.08], fill=random.randint(60, 140), width=random.randint(3, 8))
    im.paste(col, (0, 0), lay.filter(ImageFilter.GaussianBlur(2)))


def ground(d, y=2050):
    d.rectangle([0, y, CW, CH], fill=(196, 160, 110)); d.rectangle([0, y, CW, y + 18], fill=(170, 135, 90))


# ---------- scene A: storm coming, operator walks away from the crane ----------
im = grad((150, 95, 55), (235, 180, 110)); d = ImageDraw.Draw(im)
sun = shaded(260, 260, (255, 235, 200), floor=0.9, gloss=False); im.paste(sun, (1080, 330), sun)
dust(im, 60); d = ImageDraw.Draw(im)
for x, h in ((40, 520), (210, 760), (1180, 640), (1320, 880)):
    d.rectangle([x, 2050 - h, x + 140, 2050], fill=(150, 110, 80))
crane(im, 900, 2050, 1000, jl=760, jr=360)
d = ImageDraw.Draw(im)
# rotation arrow around the top + wind arrows
d.arc([520, 800, 1280, 1160], 200, 340, fill=(255, 255, 255), width=18)
arrow(d, 1240, 900, 1262, 945)
for y in (1250, 1430, 1610):
    arrow(d, 1430, y, 1180, y + 20, col=(255, 245, 225), w=16)
ground(d)
worker(im, 330, 2330, 1.05, mood='smug', arm_l=(-0.9, -0.6), arm_r=(0.7, 0.6), look=(1, -0.5))
# key ring in the raised hand
d = ImageDraw.Draw(im); kx, ky = 330 - 125 - 135, 2330 - 100 * 1.05 - 330 * 1.05 + 95 * 1.05 - 0.6 * 150 * 1.05
d.ellipse([kx - 30, ky - 70, kx + 30, ky - 10], outline=(230, 190, 40), width=10)
d.rectangle([kx - 6, ky - 120, kx + 6, ky - 66], fill=(230, 190, 40)); d.rectangle([kx + 6, ky - 120, kx + 26, ky - 108], fill=(230, 190, 40))
im.save(os.path.join(A, 'b002_storm.png'))

# ---------- scene B: LOCKED crane, side-on to the wind, big push, leaning ----------
im = grad((120, 80, 50), (215, 160, 100)); d = ImageDraw.Draw(im); dust(im, 90); d = ImageDraw.Draw(im)
crane(im, 820, 2050, 820, jl=700, jr=360, tilt=4)
d = ImageDraw.Draw(im)
for k, x in enumerate((180, 340, 500, 660, 1000)):
    arrow(d, x - 60, 1180, x, 860 + (k % 2) * 30, col=(230, 50, 40), w=22)
# top-view inset: wind hits the long jib side-on
cx, cy, r = 1090, 1330, 210
ins = shaded(2 * r, 2 * r, (235, 235, 240), floor=0.85, gloss=False); im.paste(ins, (cx - r, cy - r), ins); d = ImageDraw.Draw(im)
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(230, 50, 40), width=12)
d.line([cx - 150, cy, cx + 80, cy], fill=YEL_D, width=26); d.rectangle([cx + 50, cy - 26, cx + 95, cy + 26], fill=(150, 150, 155))
d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=INK)
for x in (cx - 130, cx - 70, cx - 10, cx + 50):
    arrow(d, x, cy + 170, x, cy + 50, col=(230, 50, 40), w=12)
# lock symbol on the slewing ring
lx, ly = 760, 650
d.arc([lx - 40, ly - 80, lx + 40, ly], 180, 360, fill=INK, width=14)
d.rounded_rectangle([lx - 55, ly - 40, lx + 55, ly + 50], radius=10, fill=(230, 50, 40), outline=INK, width=6)
ground(d)
worker(im, 1060, 2350, 1.05, mood='shock', arm_l=(-0.8, -1.0), arm_r=(0.8, -1.0), look=(-0.4, -1))
im.save(os.path.join(A, 'b002_locked.png'))

# ---------- scene C: FREE crane at night, jib turned downwind (end-on), small push, rooster joke + brake cut-open ----------
im = grad((12, 18, 52), (60, 60, 100)); d = ImageDraw.Draw(im)
for _ in range(80):
    x, y, r = random.randint(0, CW), random.randint(0, 1000), random.choice([2, 2, 3])
    d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 240, 255))
moon = shaded(200, 200, (245, 245, 220), floor=0.8); im.paste(moon, (150, 330), moon); dust(im, 40, (200, 200, 230)); d = ImageDraw.Draw(im)
crane(im, 720, 2050, 820, jl=700, jr=360, f=0.13, rooster=True)
d = ImageDraw.Draw(im)
arrow(d, 1430, 900, 1230, 900, col=(120, 220, 120), w=14)
# cut-open inset of the slewing brake (hidden part): circle with brake pads apart
cx, cy, r = 1090, 1340, 230
ins = shaded(2 * r, 2 * r, (235, 235, 240), floor=0.85, gloss=False); im.paste(ins, (cx - r, cy - r), ins); d = ImageDraw.Draw(im)
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=YEL, width=12)
d.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], fill=(110, 110, 120), outline=INK, width=8)  # slew ring
for a in range(0, 360, 20):
    t = math.radians(a); d.line([cx + math.cos(t) * 110, cy + math.sin(t) * 110, cx + math.cos(t) * 135, cy + math.sin(t) * 135], fill=INK, width=8)
d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(70, 70, 75))
# brake pads pulled away (open)
d.rounded_rectangle([cx - 210, cy - 40, cx - 165, cy + 40], radius=8, fill=(120, 220, 120), outline=INK, width=5)
d.rounded_rectangle([cx + 165, cy - 40, cx + 210, cy + 40], radius=8, fill=(120, 220, 120), outline=INK, width=5)
arrow(d, cx - 150, cy, cx - 205, cy, col=INK, w=8); arrow(d, cx + 150, cy, cx + 205, cy, col=INK, w=8)
d.line([720, 790, cx - 150, cy - 170], fill=YEL, width=6)
ground(d)
worker(im, 330, 2330, 1.05, mood='happy', arm_l=(-0.9, 0.4), arm_r=(0.9, -0.9), look=(0.6, -1))
im.save(os.path.join(A, 'b002_free.png'))
print('scenes ok')
