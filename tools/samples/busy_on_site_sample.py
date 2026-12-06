"""Prototype frame: 'How to Look Busy on Site' - stickman worker comedy on a shaded, pseudo-3D site background
(Discovery 2026-12-06, score 7).
Proof: FB page Stick Mash, 'How to Look Busy at Work' (stickman in hard hat + orange vest walking through a realistic
3D-rendered factory, black caption box at the top): 374.7K reactions / 10.4K comments / 29K shares (7.7%), posted
12 Sep 2026, still being pushed in Reels on 6 Dec (~3 months). The upgrade over our flat Site Jokes (4 Dec) is the
DEPTH: a flat stickman over a lit, perspective background reads as 'premium' and still costs nothing.
Our angle (original character, not a copy): a site engineer on a Dubai job, gags from real site life
('carry a drawing and walk fast', 'point at the slab and frown', 'phone on ear near the consultant').
Free: PIL now; later Blender (pip bpy) for the background plate, PIL/Remotion for the stickman. Malayalam line is a DRAFT."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, random
random.seed(6)
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
ML = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), s, layout_engine=ImageFont.Layout.RAQM)
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
HZ = 860            # horizon
VX = 540            # vanishing point x
INK = (30, 30, 34)

im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
# hazy Dubai sky
for y in range(HZ):
    t = y / HZ
    d.line([(0, y), (W, y)], fill=(int(170 + 60 * t), int(195 + 40 * t), int(225 + 20 * t)))
# far skyline (blurred later)
sky = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s = ImageDraw.Draw(sky)
for x, h, w in [(20, 300, 70), (110, 420, 60), (190, 260, 80), (640, 380, 70), (730, 560, 50), (800, 330, 90), (920, 450, 60)]:
    s.rectangle([x, HZ - h, x + w, HZ], fill=(150, 170, 195, 255))
s.polygon([(455, HZ), (470, HZ - 640), (478, HZ - 700), (486, HZ - 640), (500, HZ)], fill=(140, 160, 190, 255))  # tall tower
im.paste(sky.filter(ImageFilter.GaussianBlur(3)), (0, 0), sky.filter(ImageFilter.GaussianBlur(3)))
d = ImageDraw.Draw(im)
# tower crane
d.line([(820, HZ), (820, 250)], fill=(225, 170, 40), width=14)
d.line([(560, 270), (1080, 270)], fill=(225, 170, 40), width=12)
d.line([(700, 270), (700, 470)], fill=INK, width=3)

# concrete slab floor in perspective with sun-to-shade gradient
for y in range(HZ, H):
    t = (y - HZ) / (H - HZ)
    c = int(165 + 45 * t)
    d.line([(0, y), (W, y)], fill=(c, c - 6, c - 18))
# expansion joints converging to the vanishing point
for x in range(-1400, 2600, 260):
    d.line([(VX, HZ), (x, H)], fill=(140, 134, 120), width=3)
for k in range(1, 9):
    y = HZ + int((H - HZ) * (k / 9) ** 1.8)
    d.line([(0, y), (W, y)], fill=(150, 144, 130), width=2)

def box3d(x0, y0, w, h, depth, face, top, side):
    """Simple lit block: front face, top face, side face toward the vanishing point."""
    dx = (VX - (x0 + w / 2)) * depth; dy = (HZ - y0) * depth
    d.polygon([(x0, y0), (x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + dx, y0 + dy)], fill=top)
    if x0 + w < VX:
        d.polygon([(x0 + w, y0), (x0 + w, y0 + h), (x0 + w + dx, y0 + h + dy), (x0 + w + dx, y0 + dy)], fill=side)
    else:
        d.polygon([(x0, y0), (x0, y0 + h), (x0 + dx, y0 + h + dy), (x0 + dx, y0 + dy)], fill=side)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=face)

# columns + blockwork pallets + rebar bundles (left and right, receding)
for i, (x, y, sc) in enumerate([(-40, 700, 1.0), (150, 780, 0.6), (270, 820, 0.38)]):
    box3d(x, y - int(560 * sc), int(120 * sc), int(700 * sc), 0.18, (190, 188, 182), (215, 213, 207), (150, 148, 142))
for x, y, sc in [(860, 1200, 1.0), (720, 1010, 0.6)]:
    for r in range(4):
        for c in range(3):
            bx = x + int(c * 70 * sc) - int(r * 6 * sc); by = y - int(r * 44 * sc)
            box3d(bx, by, int(66 * sc), int(40 * sc), 0.06, (205, 205, 198), (228, 228, 222), (160, 160, 152))
    d.rectangle([x - int(10 * sc), y + int(40 * sc), x + int(220 * sc), y + int(60 * sc)], fill=(150, 110, 70))   # pallet
for k in range(9):   # rebar bundle on the left
    y = 1500 + k * 7
    d.line([(40, y), (420, y - 120)], fill=(120, 70, 50), width=6)

# soft shadow under the character
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([340, 1515, 740, 1590], fill=(0, 0, 0, 90))
im.paste(sh.filter(ImageFilter.GaussianBlur(14)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(im)

# the stickman: white head, hard hat, orange vest, rolled drawing, walking fast
cx, top, r = 540, 860, 110
d.ellipse([cx - r, top, cx + r, top + 2 * r], fill=(255, 255, 255), outline=INK, width=7)
d.chord([cx - r - 8, top - 60, cx + r + 8, top + 105], 180, 360, fill=(250, 200, 30), outline=INK, width=6)
d.rounded_rectangle([cx - r - 36, top + 36, cx + r + 36, top + 54], 8, fill=(250, 200, 30), outline=INK, width=5)
ey = top + 118
for ex in (cx - 30, cx + 40):      # eyes glancing sideways (checking who's watching)
    d.ellipse([ex - 20, ey - 24, ex + 20, ey + 24], fill=(255, 255, 255), outline=INK, width=4)
    d.ellipse([ex + 2, ey - 8, ex + 18, ey + 10], fill=INK)
d.line([(cx - 20, ey + 60), (cx + 26, ey + 56)], fill=INK, width=7)
neck = top + 2 * r
d.line([(cx, neck), (cx, neck + 300)], fill=INK, width=13)
d.rounded_rectangle([cx - 70, neck + 30, cx + 70, neck + 250], 22, fill=(245, 120, 30), outline=INK, width=6)
for yy in (neck + 120, neck + 180):
    d.line([(cx - 70, yy), (cx + 70, yy)], fill=(230, 230, 225), width=14)
d.line([(cx, neck + 90), (cx + 120, neck + 170)], fill=INK, width=13)          # arm holding drawing
d.line([(cx + 120, neck + 170), (cx + 150, neck + 110)], fill=INK, width=13)
d.rounded_rectangle([cx + 110, neck + 10, cx + 250, neck + 70], 26, fill=(235, 240, 250), outline=INK, width=5)   # rolled drawing
d.line([(cx + 140, neck + 40), (cx + 225, neck + 40)], fill=(70, 110, 200), width=4)
d.line([(cx, neck + 90), (cx - 120, neck + 220)], fill=INK, width=13)          # swinging arm
d.line([(cx, neck + 300), (cx - 120, neck + 460)], fill=INK, width=13)         # long stride
d.line([(cx, neck + 300), (cx + 110, neck + 450)], fill=INK, width=13)
d.ellipse([cx - 160, neck + 440, cx - 90, neck + 480], fill=INK)
d.ellipse([cx + 90, neck + 430, cx + 160, neck + 470], fill=INK)
for k in range(3):                 # speed lines
    y = neck + 150 + k * 60
    d.line([(cx - 260 - k * 20, y), (cx - 170, y)], fill=(255, 255, 255), width=6)

# top caption box (the format's signature)
cap = 'How to Look Busy on Site'
f = B(64); bw = d.textlength(cap, font=f)
d.rectangle([(W - bw) / 2 - 30, 150, (W + bw) / 2 + 30, 250], fill=(12, 12, 12))
d.text((W / 2, 200), cap, font=f, fill=(255, 255, 255), anchor='mm')
ml = 'സൈറ്റിൽ ബിസി ആയി കാണാൻ'
d.text((W / 2, 300), ml, font=ML(46), fill=(20, 20, 20), anchor='mm', stroke_width=6, stroke_fill=(255, 255, 255))
# step label (the series beat)
d.rounded_rectangle([60, 1750, 1020, 1860], 24, fill=(255, 255, 255), outline=INK, width=5)
d.text((W / 2, 1805), 'STEP 1: carry a drawing. Walk fast. Never stop.', font=B(34), fill=INK, anchor='mm')
d.text((W - 20, H - 12), 'prototype - Malayalam line is a draft', font=B(20), fill=(90, 90, 90), anchor='rd')

out = os.path.join(D, 'busy_on_site_sample_2026-12-06.png')
im.save(out); print(out)
