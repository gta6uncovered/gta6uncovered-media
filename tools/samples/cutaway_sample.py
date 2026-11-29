# Prototype frame (Discovery 2026-11-29): "Where does the water go when a Dubai street floods?"
# Isometric 3D-style soil cutaway, one big word on screen (the BuildingBox / Hidden By Design format). 100% free: PIL only.
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
random.seed(7)
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'ab.ttf')
img = Image.new('RGB', (W, H))
d = ImageDraw.Draw(img)
# sky gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(120 + 90 * t), int(170 + 60 * t), int(220 + 20 * t)))

# isometric helpers
ox, oy, s = W // 2, 820, 0.68
def iso(x, y, z):  # x right-down, y left-down, z up (metres-ish units)
    return (ox + (x - y) * 52 * s, oy + (x + y) * 30 * s - z * 60 * s)
def shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in c)
def box(x0, y0, z0, dx, dy, dz, col, outline=(40, 40, 40)):
    A = iso(x0, y0 + dy, z0 + dz); B = iso(x0 + dx, y0 + dy, z0 + dz); C = iso(x0 + dx, y0, z0 + dz); D = iso(x0, y0, z0 + dz)
    A0 = iso(x0, y0 + dy, z0); B0 = iso(x0 + dx, y0 + dy, z0); C0 = iso(x0 + dx, y0, z0)
    d.polygon([A, B, B0, A0], fill=shade(col, 0.78), outline=outline)   # front-left face
    d.polygon([B, C, C0, B0], fill=shade(col, 0.62), outline=outline)   # front-right face
    d.polygon([A, B, C, D], fill=col, outline=outline)                  # top

# ground block: soil layers (cutaway)
L = 7
box(-L, -L, -6.0, 2 * L, 2 * L, 2.2, (150, 110, 70))   # deep sand/clay
box(-L, -L, -3.8, 2 * L, 2 * L, 2.6, (196, 160, 110))  # compacted fill
box(-L, -L, -1.2, 2 * L, 2 * L, 0.9, (130, 130, 130))  # sub-base
box(-L, -L, -0.3, 2 * L, 2 * L, 0.3, (55, 55, 60))     # asphalt
# sand speckle on the soil faces
for _ in range(2500):
    x = random.randint(20, W - 21); y = random.randint(oy - 100, min(H - 1, oy + 600))
    if img.getpixel((x, y))[0] in range(110, 200) and img.getpixel((x, y))[2] < 120:
        d.point((x, y), fill=(120, 90, 55))
# kerbs + pavement
box(-L, -L, 0, 2 * L, 1.6, 0.35, (210, 205, 195))
box(-L, L - 1.6, 0, 2 * L, 1.6, 0.35, (210, 205, 195))
# lane markings
for i in range(-6, 7, 3):
    a, b, c, e = iso(i, -0.15, 0.01), iso(i + 1.4, -0.15, 0.01), iso(i + 1.4, 0.15, 0.01), iso(i, 0.15, 0.01)
    d.polygon([a, b, c, e], fill=(245, 245, 240))
# flood water sheet on the road
water = Image.new('RGBA', (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(water)
wd.polygon([iso(-L, -L + 1.6, 0.05), iso(L, -L + 1.6, 0.05), iso(L, L - 1.6, 0.05), iso(-L, L - 1.6, 0.05)], fill=(70, 150, 220, 140))
img.paste(water, (0, 0), water)
# gully inlet + storm pipe going down (shown "through" the cut face)
gx, gy = 3.0, L - 1.7
box(gx, gy, -0.05, 1.0, 0.6, 0.1, (30, 30, 30))
for k in range(0, 12, 2):  # grate bars
    a = iso(gx + k / 12, gy, 0.06); b = iso(gx + k / 12, gy + 0.6, 0.06); d.line([a, b], fill=(110, 110, 110), width=3)
pipe_top, pipe_bot = iso(gx + 0.5, L, -0.3), iso(gx + 0.5, L, -2.7)
d.line([pipe_top, pipe_bot], fill=(60, 60, 70), width=46)
d.line([pipe_top, pipe_bot], fill=(90, 170, 235), width=30)
# main storm drain (big concrete pipe) along the front cut face
p1, p2 = iso(-L + 1.2, L, -3.0), iso(L - 0.6, L, -3.0)
d.line([p1, p2], fill=(80, 80, 85), width=84)
d.line([p1, p2], fill=(150, 150, 155), width=70)
d.line([p1, p2], fill=(70, 150, 220), width=40)
# arrows showing flow
f_small = ImageFont.truetype(FONT, 46)
def arrow(p, q, col=(255, 255, 255)):
    d.line([p, q], fill=col, width=10)
    import math
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    for da in (2.6, -2.6):
        d.line([q, (q[0] + 34 * math.cos(ang + da), q[1] + 34 * math.sin(ang + da))], fill=col, width=10)
arrow(iso(0, L - 2.0, 0.4), iso(gx + 0.2, L - 1.8, 0.4))
arrow(iso(gx + 0.5, L, -0.6), iso(gx + 0.5, L, -2.5))
arrow(iso(-4, L, -3.0), iso(1, L, -3.0))
# rain
for _ in range(260):
    x = random.randint(0, W); y = random.randint(0, 700)
    d.line([(x, y), (x - 8, y + 34)], fill=(235, 245, 255), width=2)
# labels
def label(p, txt):
    tw = d.textlength(txt, font=f_small)
    d.rounded_rectangle([p[0] - 14, p[1] - 8, p[0] + tw + 14, p[1] + 58], 14, fill=(20, 20, 25))
    d.text(p, txt, font=f_small, fill=(255, 255, 255))
label((40, 1380), "STORM DRAIN  1.2 m")
label((560, 960), "GULLY")
label((40, 1470), "OUR MATH: AED ~3,000 / m")
# hook + one big word (format signature)
f_hook = ImageFont.truetype(FONT, 66); f_big = ImageFont.truetype(FONT, 190)
for i, line in enumerate(["Where does the water GO", "when a Dubai street floods?"]):
    tw = d.textlength(line, font=f_hook)
    d.text(((W - tw) / 2 + 4, 120 + i * 84 + 4), line, font=f_hook, fill=(0, 0, 0))
    d.text(((W - tw) / 2, 120 + i * 84), line, font=f_hook, fill=(255, 255, 255))
word = "DRAIN"
tw = d.textlength(word, font=f_big)
d.text(((W - tw) / 2 + 6, 1600 + 6), word, font=f_big, fill=(0, 0, 0))
d.text(((W - tw) / 2, 1600), word, font=f_big, fill=(255, 214, 0))
out = os.path.join(HERE, 'cutaway_sample_2026-11-29.png')
img.save(out); print(out)
