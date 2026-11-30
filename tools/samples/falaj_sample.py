# Prototype frame (Discovery 2026-11-30): "This 3,000-year-old UAE canal still waters Al Ain. No pump. No power."
# Format seen tonight: ancient-engineering isometric/diorama explainers (Forgotten Roots 2,500-yr aquaculture: 13.9K reactions,
# 2.7K shares = 19%; Lazy.Motion "Why these 1,300 year old rice terraces never run dry" 13.7K). Our twist: UAE falaj + QS "OUR MATH"
# cost card. 100% free: PIL only. All cost numbers are PLACEHOLDERS until Mohamed gives real rates.
import os, random
from PIL import Image, ImageDraw, ImageFont
random.seed(11)
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'ab.ttf')
img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img)
for y in range(H):  # warm desert sky
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(250 - 40 * t), int(205 - 50 * t), int(150 - 40 * t)))

ox, oy, s = W // 2, 800, 0.58
def iso(x, y, z): return (ox + (x - y) * 52 * s, oy + (x + y) * 30 * s - z * 60 * s)
def shade(c, f): return tuple(max(0, min(255, int(v * f))) for v in c)
def box(x0, y0, z0, dx, dy, dz, col, outline=(70, 50, 30)):
    A = iso(x0, y0 + dy, z0 + dz); B = iso(x0 + dx, y0 + dy, z0 + dz); C = iso(x0 + dx, y0, z0 + dz); D = iso(x0, y0, z0 + dz)
    A0 = iso(x0, y0 + dy, z0); B0 = iso(x0 + dx, y0 + dy, z0); C0 = iso(x0 + dx, y0, z0)
    d.polygon([A, B, B0, A0], fill=shade(col, 0.80), outline=outline)
    d.polygon([B, C, C0, B0], fill=shade(col, 0.64), outline=outline)
    d.polygon([A, B, C, D], fill=col, outline=outline)

L = 8
# ground block: desert sand over gravel aquifer (cutaway)
box(-L, -L, -7.5, 2 * L, 2 * L, 2.5, (120, 105, 90))    # rock
box(-L, -L, -5.0, 2 * L, 2 * L, 2.0, (150, 140, 120))   # gravel aquifer
box(-L, -L, -3.0, 2 * L, 2 * L, 3.0, (222, 184, 128))   # sand
# water table line in the aquifer (front face)
d.line([iso(-L, L, -4.2), iso(L, L, -3.4)], fill=(60, 140, 210), width=6)
for _ in range(2600):  # sand speckle
    x = random.randint(20, W - 21); y = random.randint(oy - 120, min(H - 1, oy + 640))
    r, g, b = img.getpixel((x, y))
    if 170 < r < 235 and b < 140: d.point((x, y), fill=(185, 145, 95))
# underground tunnel (qanat) sloping gently from the aquifer to the oasis: drawn on the front cut face
pts = [iso(-L + 0.4 + i * 1.0, L, -4.1 + i * 0.27) for i in range(15)]
d.line(pts, fill=(70, 55, 40), width=40); d.line(pts, fill=(80, 165, 230), width=22)
# vertical access shafts with mounds on top (the "doughnut" spoil heaps you see from the air)
for i in range(1, 13, 3):
    x = -L + 0.4 + i * 1.0; z = -4.1 + i * 0.27
    d.line([iso(x, L, z), iso(x, L, 0)], fill=(60, 45, 30), width=16)
    box(x - 0.45, L - 0.9, 0, 0.9, 0.9, 0.25, (205, 165, 110))
    box(x - 0.2, L - 0.65, 0.25, 0.4, 0.4, 0.02, (40, 30, 20))
# surface channel + date palms at the oasis end
box(L - 4.5, -L, 0, 0.8, 2 * L, 0.15, (185, 175, 160))
box(L - 4.35, -L, 0.15, 0.5, 2 * L, 0.02, (90, 170, 230))
def palm(x, y):
    bx, by = iso(x, y, 0); tx, ty = iso(x, y, 3.2)
    d.line([(bx, by), (tx, ty)], fill=(120, 85, 50), width=12)
    for a in range(8):
        import math
        ang = a * math.pi / 4
        d.line([(tx, ty), (tx + 70 * math.cos(ang), ty + 34 * math.sin(ang) + 18)], fill=(60, 130, 60), width=10)
for (x, y) in [(L - 2.5, -5), (L - 1.5, -2), (L - 2.8, 1), (L - 1.2, 4)]: palm(x, y)

# on-screen text (one big word per beat + hook bar)
f_big = ImageFont.truetype(FONT, 118); f_mid = ImageFont.truetype(FONT, 54); f_sm = ImageFont.truetype(FONT, 38)
def ctext(y, t, f, fill, stroke=6):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=(20, 20, 20))
ctext(110, "3,000 YEARS OLD.", f_mid, (255, 255, 255), 4)
ctext(180, "NO PUMP.", f_big, (255, 230, 90))
ctext(320, "Al Ain's falaj still runs on gravity", f_sm, (255, 255, 255), 3)
# label on the tunnel
d.text((iso(-L + 3, L, -3.2)[0] - 40, iso(-L + 3, L, -3.2)[1] + 30), "slope 1 : 1000", font=f_sm, fill=(255, 255, 255), stroke_width=3, stroke_fill=(20, 20, 20))
# OUR MATH card (QS edge) - PLACEHOLDER numbers
cy = 1500
d.rounded_rectangle([60, cy, W - 60, cy + 330], 28, fill=(25, 30, 40))
d.text((100, cy + 30), "OUR MATH  (QS estimate)", font=f_mid, fill=(255, 210, 80))
d.text((100, cy + 115), "Dig this 5 km tunnel by hand today:", font=f_sm, fill=(230, 230, 230))
d.text((100, cy + 170), "AED X,XXX,XXX  (placeholder)", font=f_mid, fill=(255, 255, 255))
d.text((100, cy + 255), "Running cost per year: AED 0", font=f_sm, fill=(140, 220, 140))
out = os.path.join(HERE, 'falaj_sample_2026-11-30.png'); img.save(out); print(out)
