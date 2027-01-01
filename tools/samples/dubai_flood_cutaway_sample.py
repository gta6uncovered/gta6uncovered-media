"""Prototype frame: 'Where does the water go when a Dubai street floods?' (Discovery 2027-01-01, score 8).
Proof (TikTok, read in Chrome 1 Jan 2027): Hidden By Design (@1hidden_by_design) - first video 25 Oct 2026,
only 10 videos, ~25M plays, 68.1K followers; 'Where Does the Water Go When Your Street Floods?' 11.1M plays,
two more at 5.6M and 5.2M. It STOPPED posting on 9 Nov and now sells a how-I-make-these guide (payhip) = the seat is open.
Same search: buildfromzero3d 'How a hole on a beach becomes a tsunami tower' 619K likes, Mildly Elsewhere dry dock 415K.
Ours: the same 3D-look cutaway, but Dubai streets, with the QS number (what the pipe costs per metre).
Free: PIL only (isometric-ish flat cutaway). Numbers are placeholders; Mohamed checks them before any real reel."""
from PIL import Image, ImageDraw, ImageFont
import os, random
random.seed(11)
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
INK = (25, 28, 36)
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)

ROAD = 760  # road surface line
# sky: storm over Dubai
for y in range(ROAD):
    t = y / ROAD
    d.line([(0, y), (W, y)], fill=(int(60 + 70 * t), int(70 + 70 * t), int(95 + 60 * t)))
# skyline silhouettes (generic towers, one tall spire)
x = 0
while x < W:
    w = random.randint(60, 120); h = random.randint(160, 380)
    d.rectangle([x, ROAD - 120 - h, x + w, ROAD - 120], fill=(48, 52, 66))
    for wy in range(ROAD - 110 - h, ROAD - 130, 28):
        for wx in range(x + 10, x + w - 10, 22):
            if random.random() < 0.35:
                d.rectangle([wx, wy, wx + 8, wy + 12], fill=(230, 200, 120))
    x += w + random.randint(8, 24)
d.polygon([(760, ROAD - 120), (800, ROAD - 120), (784, 90)], fill=(58, 62, 78))  # spire tower
# rain
for _ in range(300):
    rx, ry = random.randint(0, W), random.randint(0, ROAD - 10)
    d.line([(rx, ry), (rx - 9, ry + 30)], fill=(185, 205, 230), width=2)
# pavement + road with flood water
d.rectangle([0, ROAD - 120, W, ROAD], fill=(120, 120, 126))
d.rectangle([0, ROAD - 60, W, ROAD], fill=(70, 120, 170))  # standing water
for i in range(14):
    wx = random.randint(0, W)
    d.arc([wx - 40, ROAD - 58, wx + 40, ROAD - 30], 200, 340, fill=(160, 200, 235), width=3)
# gully grate in the road
GX = 540
d.rectangle([GX - 60, ROAD - 8, GX + 60, ROAD + 8], fill=(40, 40, 44))
for gx in range(GX - 55, GX + 56, 14):
    d.line([(gx, ROAD - 8), (gx, ROAD + 8)], fill=(150, 150, 150), width=3)

# ground cutaway
d.rectangle([0, ROAD + 8, W, 1080], fill=(196, 170, 120))   # sand fill
for _ in range(600):
    sx, sy = random.randint(0, W), random.randint(ROAD + 12, 1075)
    d.ellipse([sx, sy, sx + 4, sy + 4], fill=(176, 150, 100))
d.rectangle([0, 1080, W, 1500], fill=(168, 140, 100))        # dense sand
d.rectangle([0, 1500, W, H], fill=(140, 120, 95))
# gully pot + connection pipe
d.rectangle([GX - 55, ROAD + 8, GX + 55, 1000], fill=(150, 150, 155), outline=INK, width=4)
d.rectangle([GX - 40, ROAD + 8, GX + 40, 985], fill=(80, 130, 180))
d.rectangle([GX + 55, 940, 900, 980], fill=(150, 150, 155), outline=INK, width=4)
d.rectangle([GX + 55, 948, 900, 972], fill=(80, 130, 180))
# manhole + main storm pipe
d.rectangle([880, 820, 980, 1330], fill=(160, 160, 165), outline=INK, width=4)
d.rectangle([0, 1240, W, 1400], fill=(165, 165, 170), outline=INK, width=5)  # big storm main
d.rectangle([0, 1262, W, 1378], fill=(70, 125, 180))
for ax in range(80, W, 160):  # flow arrows
    d.polygon([(ax, 1300), (ax + 70, 1320), (ax, 1340)], fill='white')
# arrows: water path
d.line([(GX, ROAD - 40), (GX, ROAD + 120)], fill='white', width=8)
d.polygon([(GX - 22, ROAD + 110), (GX + 22, ROAD + 110), (GX, ROAD + 150)], fill='white')

# labels
def tag(txt, x, y, s=34):
    d.text((x, y), txt, font=B(s), fill='white', anchor='mm', stroke_width=4, stroke_fill=INK)
tag('GULLY', GX - 160, 900)
tag('STORM MAIN  1.2 m PIPE', W // 2, 1460, 38)
tag('SAND', 160, 1150)
# hook (frame 1 text) + QS number
d.rounded_rectangle([50, 130, W - 50, 360], 30, fill=(255, 255, 255))
d.text((W // 2, 195), 'WHERE DOES THE WATER GO', font=B(58), fill=INK, anchor='mm')
d.text((W // 2, 280), 'when a Dubai street floods?', font=B(50), fill=(200, 60, 40), anchor='mm')
d.rounded_rectangle([140, 1600, W - 140, 1760], 26, fill=(255, 214, 0))
d.text((W // 2, 1650), 'THIS PIPE: ~AED 4,000 / METRE', font=B(44), fill=INK, anchor='mm')
d.text((W // 2, 1715), '(placeholder - QS to confirm)', font=B(30), fill=INK, anchor='mm')
d.text((W // 2, 1860), 'Hidden Build', font=B(36), fill='white', anchor='mm')

out = os.path.join(D, 'dubai_flood_cutaway_sample_2027-01-01.png')
im.save(out); print(out)
