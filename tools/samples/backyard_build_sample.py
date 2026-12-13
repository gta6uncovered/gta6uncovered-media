"""Prototype frame: 'Backyard Build' - 3D isometric "How A [plain thing] In Your [villa/plot] Becomes A [dream build].."
Shorts, with OUR twist: a QS cost tag (night discovery scout 2026-12-13, score 8).
Proof: The Building Box (TikTok @thebuildingbox, first video 18 Oct 2026 = 8 weeks old): 66K followers, 4.1M likes,
top 'How An Active Volcano Turns Into A Lava River In Your Backyard..' 22.5M views, hill->swimming cave 7.4M,
glass bridge 6.5M, kiddie pool on a cliff 6.3M, alligator moat 4M. Funnels viewers to its own app (thebuildingbox.app).
Free: PIL fake-3D isometric now; the real Short = Blender (pip bpy) or Claude-written Three.js rendered with Playwright
(Futurepedia 20 Nov: "Claude can make real 3D animations now"), one shot per build step + ffmpeg, captions, no voice needed.
The AED figure below is a PLACEHOLDER - Mohamed's own rate goes there before any upload."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(F, s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (150, 200, 235)); d = ImageDraw.Draw(im)
for y in range(0, H):  # sky gradient
    t = min(1, y / 900); d.line([0, y, W, y], fill=(int(120 + 80 * t), int(180 + 40 * t), int(235 + 10 * t)))

OX, OY, S = 540, 760, 34  # isometric origin and unit size
def P(x, y, z=0):
    return (OX + (x - y) * S * 0.866, OY + (x + y) * S * 0.5 - z * S)
def poly(pts, fill, ol=(40, 44, 52), w=3):
    d.polygon([P(*p) for p in pts], fill=fill, outline=ol); d.line([P(*p) for p in pts + [pts[0]]], fill=ol, width=w)
def shade(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def box(x0, y0, z0, x1, y1, z1, col):
    poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], shade(col, 0.78))  # front-left face
    poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], shade(col, 0.62))  # front-right face
    poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], col)                # top

SAND, GRASS, WALL, POOL, DECK = (226, 200, 150), (110, 170, 90), (244, 236, 220), (60, 170, 220), (190, 150, 110)
box(0, 0, -3, 16, 14, 0, (170, 130, 90))          # plot slab with soil sides
poly([(0, 0, 0), (16, 0, 0), (16, 14, 0), (0, 14, 0)], SAND)
poly([(0, 0, 0), (16, 0, 0), (16, 3, 0), (0, 3, 0)], GRASS)
box(1, 0.5, 0, 7, 5, 5, WALL)                       # villa block
for wx in (2, 4.5):
    poly([(wx, 5, 1.5), (wx + 1.5, 5, 1.5), (wx + 1.5, 5, 3.2), (wx, 5, 3.2)], (140, 190, 225))
box(0.6, 0.1, 5, 7.4, 5.4, 5.5, (200, 190, 175))   # roof slab
# the 'hole' that becomes a sunken pool: deck rim, water inset, cut-away pit wall
poly([(8.5, 7.5, 0), (16, 7.5, 0), (16, 14, 0), (8.5, 14, 0)], DECK)     # deck reaches the cut edges
# cut-away: the soil faces open to show the pool shell below ground (sunken, not raised)
poly([(9.5, 14, -0.2), (16, 14, -0.2), (16, 14, -2.6), (9.5, 14, -2.6)], (40, 120, 170))
poly([(16, 8.5, -0.2), (16, 14, -0.2), (16, 14, -2.6), (16, 8.5, -2.6)], (30, 100, 150))
d.line([P(9.5, 14, -2.6), P(16, 14, -2.6), P(16, 8.5, -2.6)], fill=(200, 200, 200), width=10)  # concrete shell
poly([(9.5, 8.5, -0.2), (16, 8.5, -0.2), (16, 14, -0.2), (9.5, 14, -0.2)], POOL)
for i in range(4):                                   # water ripples
    a, b = P(10.2 + i * 1.3, 9.4 + i * 1.0, -0.2), P(11.2 + i * 1.3, 10.0 + i * 1.0, -0.2)
    d.line([a, b], fill=(200, 235, 250), width=4)
# palm
tx, ty = P(3, 11, 0); d.line([tx, ty, tx + 18, ty - 210], fill=(120, 90, 60), width=16)
for dx, dy in ((-100, 20), (100, 30), (-60, -40), (70, -45)):
    d.line([tx + 18, ty - 210, tx + 18 + dx, ty - 210 + dy], fill=(70, 150, 70), width=14)
# little worker in a hard hat
hx, hy = P(12, 5, 0.3)
d.line([hx, hy, hx, hy - 70], fill=(30, 30, 30), width=8)
d.ellipse([hx - 16, hy - 106, hx + 16, hy - 74], fill=(230, 190, 150), outline=(30, 30, 30), width=3)
d.pieslice([hx - 20, hy - 116, hx + 20, hy - 84], 180, 360, fill=(255, 200, 40))
d.rectangle([hx - 14, hy - 70, hx + 14, hy - 30], fill=(255, 140, 40))

def center(y, t, f, fill=(255, 255, 255), bg=None, pad=16):
    w = d.textlength(t, font=f); x = (W - w) / 2
    if bg:
        bb = d.textbbox((x, y), t, font=f); d.rounded_rectangle([bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad], 18, fill=bg)
    d.text((x, y), t, font=f, fill=fill, stroke_width=0 if bg else 6, stroke_fill=(0, 0, 0))
center(120, "How A Sandy Corner", B(70))
center(210, "Of Your Villa Plot", B(70))
center(300, "Becomes A Sunken Pool..", B(70))
center(1330, "becomes", B(96))                      # one-word kinetic caption, like the original
center(1560, "QS COST: AED ??,??? (placeholder)", B(46), fill=(25, 28, 34), bg=(255, 205, 50))
center(1660, "step 4/7: waterproofing + tiling", B(40), fill=(255, 255, 255), bg=(30, 34, 42))
center(1840, "PROTOTYPE - Hidden Build 'Backyard Build'", B(28), fill=(255, 255, 255), bg=(30, 34, 42), pad=10)
out = os.path.join(D, 'backyard_build_sample_2026-12-13.png'); im.save(out); print(out)
