# Prototype frame (free, PIL): "Build to Sleep" - 2-3 h calm long-form construction history for sleep.
# 1920x1080 night palette, soft chalk drawing of a tower rising in stages, slow-pan-friendly wide canvas.
# Run: python3 -I tools/samples/sleep_build_sample.py tools/fonts tools/samples/sleep_build_sample_2026-12-05.png
import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

fonts, out = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
random.seed(7)
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
# night gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(10 + 12 * t), int(16 + 18 * t), int(38 + 22 * t)))
# stars
for _ in range(160):
    x, y = random.randint(0, W), random.randint(0, int(H * 0.55))
    b = random.randint(90, 200)
    d.point((x, y), fill=(b, b, min(255, b + 30)))
# moon
d.ellipse([1560, 110, 1680, 230], fill=(228, 222, 196))
d.ellipse([1590, 100, 1710, 220], fill=(18, 26, 52))

chalk = (214, 220, 232)
dim = (120, 132, 160)
ground = 900
d.line([(0, ground), (W, ground)], fill=dim, width=3)
# desert dunes
for i in range(0, W, 240):
    d.arc([i - 60, ground - 40, i + 300, ground + 60], 200, 340, fill=dim, width=2)

# tower stages: 1 foundation piles, 2 core, 3 finished silhouette (ghost)
cx = 960
# piles
for k in range(-5, 6):
    x = cx + k * 26
    d.line([(x, ground), (x, ground + 90)], fill=dim, width=3)
d.rectangle([cx - 160, ground - 18, cx + 160, ground], outline=chalk, width=3)
# ghost of finished tower (dotted)
tiers = [(150, 0), (120, 150), (95, 300), (70, 430)]  # ghost stops below the title block
prev = None
for half, h in tiers:
    y = ground - 18 - h
    for x0 in (cx - half, cx + half):
        for yy in range(y - 150, y, 14):
            d.line([(x0, yy), (x0, yy + 6)], fill=dim, width=2)
# built part (solid chalk, lower 3 tiers) with floor lines
built = ground - 18 - 300
d.rectangle([cx - 150, built, cx + 150, ground - 18], outline=chalk, width=3)
for yy in range(built + 20, ground - 18, 20):
    d.line([(cx - 146, yy), (cx + 146, yy)], fill=(150, 160, 185), width=1)
# crane
cy = built - 120
d.line([(cx + 40, built), (cx + 40, cy)], fill=chalk, width=4)
d.line([(cx - 260, cy), (cx + 200, cy)], fill=chalk, width=4)
for x in range(cx - 260, cx + 200, 30):
    d.line([(x, cy), (x + 15, cy + 12), (x + 30, cy)], fill=chalk, width=1)
d.line([(cx - 200, cy), (cx - 200, cy + 160)], fill=chalk, width=2)
d.rectangle([cx - 222, cy + 160, cx - 178, cy + 184], outline=chalk, width=2)
# warm window glow on site cabin
d.rectangle([cx + 330, ground - 60, cx + 470, ground], outline=chalk, width=2)
d.rectangle([cx + 350, ground - 45, cx + 390, ground - 20], fill=(240, 190, 90))

img = img.filter(ImageFilter.GaussianBlur(0.6))
d = ImageDraw.Draw(img)
ft = ImageFont.truetype(f"{fonts}/ab.ttf", 64)
fs = ImageFont.truetype(f"{fonts}/ab.ttf", 34)
fm = ImageFont.truetype(f"{fonts}/NotoSansMalayalam-Bold.ttf", 30)
d.text((90, 90), "Fall asleep to the ENTIRE story", font=ft, fill=(236, 232, 214))
d.text((90, 170), "of how Dubai was built", font=ft, fill=(236, 232, 214))
d.text((90, 262), "1833 fishing village  ->  2010 tallest tower   |   2 h 30 min   |   calm voice, no music drops",
       font=fs, fill=(160, 172, 200))
d.text((90, 318), "ഉറങ്ങാൻ ഒരു കഥ: ദുബായ് എങ്ങനെ പണിതു", font=fm, fill=(160, 172, 200))
d.text((900, 324), "(Malayalam line = draft)", font=ImageFont.truetype(f"{fonts}/ab.ttf", 22), fill=(110, 120, 150))
d.text((90, 1012), "Chapter 9 of 14  -  Foundations in the sand: 192 piles, 43 m long (verify)", font=fs, fill=(200, 206, 222))
d.text((1480, 1030), "prototype, schematic only", font=ImageFont.truetype(f"{fonts}/ab.ttf", 22), fill=(110, 120, 150))
img.save(out)
print("saved", out)
