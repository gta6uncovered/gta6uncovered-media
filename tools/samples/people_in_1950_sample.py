"""Prototype frame: 'People in 1950 Dubai vs Me in 2026' - old-world ingenuity ball-head cartoon (Discovery 2026-12-29, score 7).
Proof: FB Lop Toons (page id 6158..., 237K followers, reels tab 35M / 13M / 9.4M / 3.9M / 1.6M):
'People in 1894' (candle + safety-pin alarm clock, ball-head sleeper) 792K reactions / 16K shares.
Copy wave already: TikTok 'people in 1894' = 4+ re-uploads 19-28 Dec; FB re-uploads 16 h and 2 d old.
Our twist: the old trick is REAL Gulf / Kerala building engineering (barjeel wind tower, coral-stone walls,
clay water pot, roof sleeping), drawn by code. Free: PIL frames + any free TTS."""
from PIL import Image, ImageDraw, ImageFont
import os, math
D = os.path.dirname(os.path.abspath(__file__))
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (20, 20, 24)); d = ImageDraw.Draw(im)
INK = (35, 30, 28)
MID = 1000  # split line


def label(text, y, fill=(255, 255, 255)):
    f = B(70)
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill, stroke_width=6, stroke_fill=INK)


def ball_head(cx, cy, r, asleep=True, eyes_open=False):
    """Ball-head lying in bed: head circle + simple face."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 252, 240), outline=INK, width=6)
    if eyes_open:  # wide awake, red eyes
        for ex in (cx - r * .35, cx + r * .35):
            d.ellipse([ex - 18, cy - 22, ex + 18, cy + 14], fill='white', outline=INK, width=4)
            d.ellipse([ex - 7, cy - 8, ex + 7, cy + 6], fill=INK)
        for ex in (cx - r * .35, cx + r * .35):
            d.arc([ex - 26, cy + 10, ex + 26, cy + 40], 200, 340, fill=(150, 70, 160), width=5)  # eye bags
        d.line([(cx - 25, cy + r * .5), (cx + 25, cy + r * .5)], fill=INK, width=5)
    else:  # peaceful sleep
        for ex in (cx - r * .35, cx + r * .35):
            d.arc([ex - 20, cy - 10, ex + 20, cy + 14], 20, 160, fill=INK, width=5)
        d.arc([cx - 22, cy + r * .35, cx + 22, cy + r * .6], 20, 160, fill=INK, width=5)
        for i, (zx, zy, s) in enumerate([(cx + r + 10, cy - r, 44), (cx + r + 60, cy - r - 60, 56), (cx + r + 120, cy - r - 130, 70)]):
            d.text((zx, zy), 'z', font=B(s), fill=(255, 255, 255), stroke_width=3, stroke_fill=INK)


# ---------- TOP: 1950 Dubai rooftop under a wind tower ----------
for y in range(MID):  # warm dusk sky
    t = y / MID
    d.line([(0, y), (W, y)], fill=(int(255 - 60 * t), int(170 - 40 * t), int(90 + 60 * t)))
d.ellipse([90, 150, 230, 290], fill=(255, 238, 190))  # moon
# coral-stone house + barjeel (wind tower)
STONE = (226, 200, 160)
d.rectangle([0, 640, W, MID], fill=STONE, outline=INK, width=6)
for yy in range(680, MID, 60):  # stone courses
    for xx in range((yy // 60 % 2) * 60, W, 120):
        d.rectangle([xx, yy, xx + 120, yy + 60], outline=(196, 168, 128), width=3)
tx0, tx1 = 640, 900
d.rectangle([tx0, 260, tx1, 640], fill=STONE, outline=INK, width=6)
for i in range(4):  # open vents on each face
    x = tx0 + 20 + i * 60
    d.rectangle([x, 300, x + 40, 470], fill=(90, 70, 55), outline=INK, width=4)
d.polygon([(tx0 - 20, 260), (tx1 + 20, 260), (tx1, 230), (tx0, 230)], fill=(200, 172, 130), outline=INK)
# cool air arrows: wind in at the top, down the tower, over the sleeper
BLUE = (90, 200, 255)
for k, y0 in enumerate((180, 215)):
    d.line([(380, y0), (tx0 + 40, y0 + 120)], fill=BLUE, width=12)
for x in (700, 780, 860):
    d.line([(x, 480), (x, 600)], fill=BLUE, width=12)
    d.polygon([(x - 18, 595), (x + 18, 595), (x, 625)], fill=BLUE)
d.line([(640, 560), (580, 560)], fill=BLUE, width=12)
d.polygon([(585, 540), (585, 580), (550, 560)], fill=BLUE)
# wooden bed (charpai) + sleeper
d.rectangle([120, 580, 540, 620], fill=(150, 95, 50), outline=INK, width=5)
for x in (140, 510):
    d.rectangle([x, 620, x + 22, 640], fill=(130, 80, 40), outline=INK, width=4)
d.rounded_rectangle([210, 540, 540, 590], radius=25, fill=(240, 240, 235), outline=INK, width=5)  # sheet
ball_head(185, 535, 62)
d.text((40, 700), 'Day: 45°C', font=B(46), fill=(200, 40, 30), stroke_width=4, stroke_fill='white')
label('People in 1950 Dubai', 40)

# ---------- BOTTOM: me in 2026, AC on, wide awake ----------
d.rectangle([0, MID, W, H], fill=(46, 52, 78))
d.line([(0, MID), (W, MID)], fill=(255, 255, 255), width=10)
# split AC unit
d.rounded_rectangle([560, MID + 190, 1020, MID + 330], radius=24, fill=(245, 245, 245), outline=INK, width=6)
d.text((600, MID + 215), '18°C', font=B(64), fill=(40, 140, 230))
for x in (620, 760, 900):
    d.line([(x, MID + 345), (x - 30, MID + 430)], fill=BLUE, width=8)
# phone glow + bed
d.rectangle([80, MID + 640, 720, MID + 700], fill=(90, 90, 120), outline=INK, width=5)
d.rounded_rectangle([220, MID + 590, 720, MID + 650], radius=25, fill=(120, 150, 210), outline=INK, width=5)
ball_head(170, MID + 570, 66, eyes_open=True)
d.rounded_rectangle([280, MID + 440, 360, MID + 570], radius=12, fill=(20, 20, 20), outline=(255, 255, 255), width=4)
d.text((290, MID + 470), '3:07', font=B(26), fill=(255, 255, 255))
d.text((560, MID + 460), 'Bill: AED 1,240', font=B(48), fill=(255, 210, 80), stroke_width=4, stroke_fill=INK)
label('Me in 2026', MID + 40)
f = B(40)
t = 'How a tower with no motor cooled a house'
d.text(((W - d.textlength(t, font=f)) / 2, H - 110), t, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=INK)

out = os.path.join(D, 'people_in_1950_sample_2026-12-29.png')
im.save(out)
print(out)
