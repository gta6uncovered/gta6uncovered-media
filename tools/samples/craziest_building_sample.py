"""Prototype cover: "Every Country's Craziest Building, Part N" (night scout 2026-12-15, score 8).
Proof: warhistory.animated (TikTok): first post 30 Nov 2026, ONE numbered series ("Every Country's Craziest Soldier"), 130K-787K plays on
nearly every part; flag + black silhouette with a rim light + part number. Own layout and topic; 100% PIL, no AI image.
Silhouette = simplified Capital Gate, Abu Dhabi (the leaning tower)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math, os
D = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1920
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; B = lambda n: ImageFont.truetype(F, n)
im = Image.new('RGB', (W, H)); px = ImageDraw.Draw(im)
for y0, y1, c in ((0, 640, (0, 122, 61)), (640, 1280, (238, 238, 236)), (1280, 1920, (28, 28, 30))): px.rectangle([0, y0, W, y1], fill=c)
px.rectangle([0, 0, 270, H], fill=(206, 17, 38))
fold = Image.new('L', (W, 1))                                     # cloth folds
for x in range(W): fold.putpixel((x, 0), int(205 + 50*math.sin(x/95 + .8*math.sin(x/210))))
im = ImageChops.multiply(im, Image.merge('RGB', [fold.resize((W, H))]*3))
glow = Image.new('L', (W, H), 130); ImageDraw.Draw(glow).ellipse([120, 620, 1060, 1800], fill=255)
im = ImageChops.multiply(im, Image.merge('RGB', [glow.filter(ImageFilter.GaussianBlur(170))]*3))
m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
L, R = [], []
for i in range(61):                                               # leaning, bulging tower
    t = i/60; y = 1700 - 900*t; lean = 250*t**1.6; w = 105 + 48*math.sin(math.pi*t*.9 + .25)
    L.append((430 + lean - w, y)); R.append((430 + lean + w*(1 - .25*t), y - 46*t))
d.polygon(L + R[::-1], fill=255); d.polygon([(300, 1700), (330, 1600), (800, 1630), (900, 1700)], fill=255)
d.rectangle([0, 1700, W, H], fill=255)
for x, r in ((90, 70), (960, 80), (1040, 60)):                     # palms
    d.line([x, 1700, x+12, 1700-r*3], fill=255, width=12)
    for a in range(0, 360, 45): d.line([x+12, 1700-r*3, x+12+r*math.cos(math.radians(a)), 1700-r*3+r*.55*math.sin(math.radians(a))+18], fill=255, width=9)
rim = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(9)), m)
halo = m.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v*.75))
im.paste((255, 190, 70), (0, 0), halo); im.paste((8, 8, 10), (0, 0), m); im.paste((255, 214, 110), (0, 0), rim)
d = ImageDraw.Draw(im)
# facade diagrid, faint, so it reads as a tower
for i in range(4, 58, 6):
    for a, b in ((L, R), (R, L)): d.line([a[i], b[min(60, i+6)]], fill=(70, 58, 34), width=3)
def T(y, t, n, c): d.text((540, y), t, font=B(n), fill=c, anchor='mm', stroke_width=12, stroke_fill=(10, 10, 12))
T(190, "EVERY COUNTRY'S", 84, (255, 255, 255)); T(300, 'CRAZIEST BUILDING', 88, (255, 205, 40))
tag = Image.new('RGBA', (560, 150), (0, 0, 0, 0)); g = ImageDraw.Draw(tag)
g.rounded_rectangle([6, 6, 553, 143], 16, fill=(255, 205, 40), outline=(10, 10, 12), width=8)
for k, c in enumerate(((0, 122, 61), (255, 255, 255), (0, 0, 0))): g.rectangle([40, 42+k*22, 150, 64+k*22], fill=c)
g.rectangle([40, 42, 70, 108], fill=(206, 17, 38)); g.text((350, 75), 'UAE  PART 1', font=B(50), fill=(10, 10, 12), anchor='mm')
tag = tag.rotate(5, expand=True, resample=Image.BICUBIC); im.paste(tag, (260, 385), tag)
T(1790, 'THEY LEANED IT ON PURPOSE', 54, (255, 255, 255))
d.text((540, 1880), 'PROTOTYPE - simplified silhouette', font=B(26), fill=(170, 170, 170), anchor='mm')
im.save(D + '/craziest_building_sample_2026-12-15.png')
