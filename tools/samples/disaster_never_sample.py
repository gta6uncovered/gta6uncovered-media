"""Prototype frames from the daily learning run 2026-12-14 (both cards score 7, see IDEAS 'Outliers 2026-12-14').
A) 'Your Fixes vs the Storm' (O33) - proof: Oddly Engineered (@oddlyengineeredanimations, joined 29 Sep 2026):
   40.5K subs, 29.1M views, 83 videos (~350K/video), 'Flat Truck vs Raised Truck Against a Tornado' 1.2M,
   'TIV 2 or Dominator' 1.97M; series built from viewers' comments ('Tornado Truck V8 Built From Your Comments').
   Ours: one Dubai villa, upgraded each episode from comments, tested against a UAE weather event (April-2024-style rain,
   shamal sandstorm, 50 C summer). Real motion later = Blender rigid-body/fluid (pip bpy), free.
B) 'Never ...' design-reason Shorts (O34) - proof: Furhitect (@furhitect, joined 21 Nov 2026, Croatia): 18.1K subs,
   11.8M views on ~40 Shorts in 3 weeks; 'Never Keep a Rabbit in a Hutch' 3.65M, 'Never Put the Door in the Middle of a
   Dog House' 213K. Ours: 'Never ...' + the engineering reason, villa/site mistakes.
All figures on the frames are PLACEHOLDERS / wording to be checked by Mohamed before any upload."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__))
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(F, s)
W, H = 1080, 1920


def iso(d, OX, OY, S):
    def P(x, y, z=0):
        return (OX + (x - y) * S * 0.866, OY + (x + y) * S * 0.5 - z * S)

    def poly(pts, fill, ol=(40, 44, 52), w=3):
        d.polygon([P(*p) for p in pts], fill=fill, outline=ol)
        d.line([P(*p) for p in pts + [pts[0]]], fill=ol, width=w)

    def shade(c, k):
        return tuple(max(0, min(255, int(v * k))) for v in c)

    def box(x0, y0, z0, x1, y1, z1, col, ol=(40, 44, 52)):
        poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], shade(col, 0.78), ol)
        poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], shade(col, 0.62), ol)
        poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], col, ol)
    return P, poly, box


def center(d, y, txt, size, fill, stroke=0, sf=(0, 0, 0)):
    f = B(size)
    w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf)


# ---------- A: Your Fixes vs the Storm ----------
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = min(1, y / 1100)
    d.line([0, y, W, y], fill=(int(40 + 50 * t), int(48 + 50 * t), int(62 + 50 * t)))
for i in range(60):  # rain streaks
    x = (i * 97) % W; y0 = (i * 211) % 1100 + 150
    d.line([x, y0, x - 18, y0 + 70], fill=(150, 175, 200), width=3)
P, poly, box = iso(d, 540, 900, 40)
poly([(-6, -6, 0), (10, -6, 0), (10, 10, 0), (-6, 10, 0)], (95, 130, 160))            # flooded street level
box(-3, -3, 0, 7, 7, 0.9, (205, 200, 190))                                              # raised plinth (fix #1)
d.line([P(-3, 7, 0.45), P(7, 7, 0.45), P(7, -3, 0.45)], fill=(60, 150, 230), width=6)        # flood line on plinth
d.text(P(7.3, 7, 0.6), 'water +450 mm', font=B(34), fill=(160, 210, 255))
box(-2, -2, 0.9, 6, 6, 4.2, (244, 236, 220))                                            # villa
box(-2.3, -2.3, 4.2, 6.3, 6.3, 4.6, (200, 190, 175))                                    # roof slab + parapet
center(d, 120, 'YOUR FIXES', 96, (255, 214, 0), 5)
center(d, 230, 'vs A DUBAI RAINSTORM', 70, 'white', 5)
d.rounded_rectangle([70, 1310, 1010, 1640], 30, fill=(20, 24, 30))
d.text((110, 1340), 'VILLA V3  (built from your comments)', font=B(40), fill=(255, 214, 0))
d.text((110, 1410), '#1  plinth raised 600 mm', font=B(44), fill='white')
d.text((110, 1475), '#2  roof drains doubled', font=B(44), fill='white')
d.text((110, 1540), '#3  ?  -> comment your fix', font=B(44), fill=(120, 220, 140))
center(d, 1700, 'SURVIVES?', 110, (255, 80, 70), 6)
center(d, 1850, 'PROTOTYPE - figures are placeholders', 30, (170, 170, 170))
im.save(os.path.join(D, 'your_fixes_storm_sample_2026-12-14.png'))

# ---------- B: Never ... ----------
im = Image.new('RGB', (W, H), (246, 240, 228)); d = ImageDraw.Draw(im)
center(d, 110, 'NEVER', 190, (220, 40, 40), 6, (90, 0, 0))
center(d, 330, 'put the AC unit in a', 64, (30, 30, 30))
center(d, 410, 'closed courtyard', 64, (30, 30, 30))
P, poly, box = iso(d, 540, 1000, 38)
poly([(-7, -7, 0), (9, -7, 0), (9, 9, 0), (-7, 9, 0)], (226, 200, 150))
box(-5, -5, 0, 7, -2, 3.5, (244, 236, 220))   # back wing
box(-5, -2, 0, -2, 7, 3.5, (244, 236, 220))   # left wing
box(4, -2, 0, 7, 7, 3.5, (236, 228, 212))     # right wing (closes the courtyard)
box(0, 2, 0, 2, 3.2, 1.1, (150, 155, 165))    # condenser in the courtyard
cx, cy = P(1, 2.6, 1.5)
for k in range(4):  # hot air loop
    r = 50 + k * 38
    d.arc([cx - r, cy - r - 60, cx + r, cy + r - 60], 200, 340, fill=(230, 80, 40), width=8)
d.text((cx + 120, cy - 260), 'hot air comes\nback in', font=B(40), fill=(200, 50, 30))
d.rounded_rectangle([70, 1420, 1010, 1700], 30, fill=(30, 34, 40))
d.text((110, 1450), 'WHY: it breathes its own exhaust', font=B(42), fill=(255, 214, 0))
d.text((110, 1520), 'hotter intake -> works harder', font=B(42), fill='white')
d.text((110, 1590), '-> bigger bill. Genius or mistake?', font=B(42), fill='white')
center(d, 1800, 'PROTOTYPE - claim to be checked by Mohamed', 30, (120, 120, 120))
im.save(os.path.join(D, 'never_sample_2026-12-14.png'))
print('ok')
