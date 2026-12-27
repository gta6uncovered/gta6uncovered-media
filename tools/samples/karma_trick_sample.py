"""Prototype frame: 'Site Karma' - 2-stickman "he laughed at his trick... then physics won" reels (Discovery 2026-12-27, score 7).
Proof: FB L Stick Pakeer (page id 6159..., 485K followers, reels tab 210M / 8.2M / 817K / 506K):
'He laughed at his friend's upside-down umbrella... karma' (desert, umbrella collects water) 2.8M reactions / 69K shares.
Same night: Stick Man 'paid people to lie in the mud' 405K, The Stickman Way 'build your own ladder' 295K / 30K shares.
TikTok 'stickman karma' = copy wave since Oct (umbrella story copied by 10+ accounts) -> generic karma is saturating.
Our twist: the 'trick' is a REAL engineering habit on a Dubai site, the karma is real physics, the last line teaches it.
Free: PIL frames + any free TTS. Engineering line is general practice; Mohamed checks the wording."""
from PIL import Image, ImageDraw, ImageFont
import os, random
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
INK = (30, 30, 36)
GROUND = 1260
for y in range(H):  # hot sky -> cracked sand
    t = y / GROUND
    col = (int(120 + 90 * t), int(185 + 40 * t), 240) if y < GROUND else (222, 190, 140)
    d.line([(0, y), (W, y)], fill=col)
# sun + heat waves
d.ellipse([800, 330, 1000, 530], fill=(255, 214, 60), outline=(255, 170, 30), width=8)
for i in range(14):
    import math
    a = i * math.pi / 7
    d.line([(900 + 120 * math.cos(a), 430 + 120 * math.sin(a)), (900 + 165 * math.cos(a), 430 + 165 * math.sin(a))], fill=(255, 180, 40), width=10)
d.text((835, 545), '48°C', font=B(64), fill=(200, 40, 30), stroke_width=4, stroke_fill='white')
# far skyline + crane
for x, h in [(30, 300), (130, 430), (230, 260), (560, 380), (660, 520)]:
    d.rectangle([x, GROUND - h, x + 85, GROUND], fill=(190, 200, 215))
d.line([(420, GROUND), (420, 640)], fill=(240, 180, 40), width=14)
d.line([(260, 660), (760, 660)], fill=(240, 180, 40), width=12)
random.seed(3)
for _ in range(40):  # ground cracks
    x, y = random.randint(0, W), random.randint(GROUND + 40, H - 40)
    d.line([(x, y), (x + random.randint(-40, 40), y + random.randint(5, 25))], fill=(180, 145, 100), width=3)

# two slabs
def slab(x0, covered):
    d.polygon([(x0, 1420), (x0 + 400, 1420), (x0 + 450, 1340), (x0 + 50, 1340)], fill=(185, 185, 180), outline=INK)
    d.rectangle([x0, 1420, x0 + 400, 1470], fill=(160, 160, 155), outline=INK, width=3)
    if covered:  # wet hessian, darker + drips
        d.polygon([(x0 - 5, 1424), (x0 + 405, 1424), (x0 + 455, 1336), (x0 + 45, 1336)], fill=(150, 120, 80), outline=INK)
        for i in range(8):
            d.ellipse([x0 + 30 + i * 48, 1476, x0 + 42 + i * 48, 1494], fill=(90, 160, 230))
    else:  # plastic-shrinkage style cracks
        for sx in range(x0 + 70, x0 + 400, 70):
            pts = [(sx, 1345)]
            for k in range(4):
                pts.append((pts[-1][0] + random.randint(-18, 18), pts[-1][1] + 19))
            d.line(pts, fill=INK, width=5)
slab(70, True); slab(570, False)

def stick(cx, top, mood):
    r = 85
    d.ellipse([cx - r, top, cx + r, top + 2 * r], fill='white', outline=INK, width=6)
    d.chord([cx - r - 6, top - 45, cx + r + 6, top + 80], 180, 360, fill=(250, 200, 30), outline=INK, width=5)
    d.rectangle([cx - r - 25, top + 30, cx + r + 25, top + 44], fill=(250, 200, 30), outline=INK, width=4)
    ey = top + 80
    if mood == 'calm':
        d.arc([cx - 50, ey, cx - 15, ey + 25], 200, 340, fill=INK, width=6); d.arc([cx + 15, ey, cx + 50, ey + 25], 200, 340, fill=INK, width=6)
        d.arc([cx - 40, ey + 35, cx + 40, ey + 85], 20, 160, fill=INK, width=6)
    else:  # shocked + sweating
        d.ellipse([cx - 45, ey - 5, cx - 15, ey + 25], fill=INK); d.ellipse([cx + 15, ey - 5, cx + 45, ey + 25], fill=INK)
        d.ellipse([cx - 22, ey + 45, cx + 22, ey + 95], fill=INK)
        for sx, sy in [(cx + r - 5, top + 40), (cx + r + 20, top + 95)]:
            d.polygon([(sx, sy), (sx - 12, sy + 28), (sx + 12, sy + 28)], fill=(90, 170, 240)); d.ellipse([sx - 12, sy + 18, sx + 12, sy + 40], fill=(90, 170, 240))
    nb = top + 2 * r
    d.line([(cx, nb), (cx, nb + 190)], fill=INK, width=9)
    d.line([(cx, nb + 190), (cx - 55, nb + 300)], fill=INK, width=9); d.line([(cx, nb + 190), (cx + 55, nb + 300)], fill=INK, width=9)
    d.polygon([(cx - 45, nb + 20), (cx + 45, nb + 20), (cx + 38, nb + 140), (cx - 38, nb + 140)], fill=(255, 120, 30), outline=INK)
    return nb
nb = stick(270, 760, 'calm')
d.line([(270, nb + 60), (380, nb + 120)], fill=INK, width=9)  # arm holding hose
d.line([(380, nb + 120), (430, nb + 150)], fill=(40, 140, 60), width=14)
for i in range(6):
    d.line([(430, nb + 150), (440 + i * 25, 1330)], fill=(110, 180, 240), width=4)
nb2 = stick(800, 760, 'shock')
d.line([(800, nb2 + 60), (720, nb2 + 10)], fill=INK, width=9); d.line([(800, nb2 + 60), (880, nb2 + 10)], fill=INK, width=9)

def caption(text, y, size, fill='white', box=None):
    f = B(size); lines = text.split('\n')
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=f)
        d.text(((W - w) / 2, y + i * (size + 14)), ln, font=f, fill=fill, stroke_width=7, stroke_fill=INK)
caption('He laughed at him for\nwatering the concrete...', 110, 74, fill=(255, 230, 40))
caption('KARMA:', 1530, 70, fill=(255, 80, 60))
caption('In 48°C sun, bare fresh concrete\nloses its water too fast and cracks.\nKeep it wet. Every time.', 1620, 48)
out = os.path.join(D, 'karma_trick_sample_2026-12-27.png')
im.save(out); print(out)
