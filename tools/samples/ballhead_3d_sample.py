"""Prototype frame: 'ball-head 3D cartoon' explainer Short (outlier card O13, 2026-12-02, score 7).
Look copied from the Zack D Films / Zeck Felms / 'Cartoon History' family: ball head with drawn face,
bean body, stick limbs, ONE big word caption, warm 3D-ish shading. Here faked free in PIL (radial shading);
a Blender (pip bpy) version is the upgrade path. Topic is construction so it lives inside Hidden Build.
Story beats used by the outliers: impossible claim -> escalation -> laugh beat -> "You see..." -> flipped last line.
Facts on screen are DRAFT; check before any upload."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os
W, H = 1080, 1920
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(LAT, s)

def shaded_ball(size, base, light=(0.35, 0.3)):
    """Sphere with soft light: fake 3D without a renderer."""
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); px = im.load(); r = size / 2
    lx, ly = light[0] * size, light[1] * size
    for y in range(size):
        for x in range(size):
            dx, dy = x - r, y - r
            if dx * dx + dy * dy > r * r: continue
            dist = math.hypot(x - lx, y - ly) / size
            k = max(0.45, 1.25 - dist * 1.1)
            px[x, y] = tuple(min(255, int(c * k)) for c in base) + (255,)
    return im

# night sky gradient (Dubai summer, 2 a.m. pour)
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y / H; d.line([0, y, W, y], fill=(int(18 + 40 * t), int(24 + 30 * t), int(60 + 30 * t)))
# skyline silhouettes + floodlight
for x0, w, h in [(40, 120, 520), (190, 90, 760), (300, 150, 430), (760, 110, 640), (890, 150, 900)]:
    d.rectangle([x0, 1380 - h, x0 + w, 1380], fill=(30, 34, 58))
glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).polygon([(980, 520), (300, 1400), (1080, 1400)], fill=90)
im.paste((255, 236, 170), (0, 0), glow.filter(ImageFilter.GaussianBlur(40)))
d = ImageDraw.Draw(im)
d.rectangle([0, 1380, W, H], fill=(120, 112, 100))           # ground
d.rectangle([150, 1330, 930, 1400], fill=(170, 170, 165))    # fresh slab edge
# concrete pump boom (simple)
d.line([860, 1300, 700, 760, 380, 700], fill=(240, 170, 30), width=34, joint='curve')
d.line([380, 700, 380, 1250], fill=(70, 70, 70), width=18)
d.ellipse([340, 1240, 420, 1300], fill=(150, 150, 145))
# character: bean body + ball head + stick limbs
body = shaded_ball(300, (250, 140, 40)).resize((260, 360))
im.paste(body, (520, 1010), body)
head = shaded_ball(260, (255, 205, 160)); im.paste(head, (520, 770), head)
hat = shaded_ball(240, (255, 220, 40)).crop((0, 0, 240, 110)); im.paste(hat, (530, 760), hat)
d = ImageDraw.Draw(im)
for (x, y) in [(600, 880), (690, 880)]:                     # eyes
    d.ellipse([x - 20, y - 26, x + 20, y + 26], fill=(255, 255, 255)); d.ellipse([x - 8, y - 6, x + 12, y + 18], fill=(20, 20, 20))
d.arc([600, 930, 700, 990], 200, 340, fill=(60, 20, 20), width=8)   # worried mouth
d.line([540, 1120, 430, 1040], fill=(40, 40, 40), width=16)          # arm pointing at the pour
d.line([770, 1120, 850, 1200], fill=(40, 40, 40), width=16)
d.line([600, 1360, 590, 1400], fill=(40, 40, 40), width=18); d.line([700, 1360, 715, 1400], fill=(40, 40, 40), width=18)
# moon
moon = shaded_ball(140, (245, 245, 225)); im.paste(moon, (120, 260), moon)
d = ImageDraw.Draw(im)
def c(y, t, f, fill, stroke=0):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
c(120, 'Why do Dubai builders', B(60), (255, 255, 255), 4)
c(195, 'pour concrete at 2 A.M.?', B(60), (255, 230, 80), 4)
c(1520, 'HEAT', B(230), (255, 255, 255), 10)                   # one-word caption, the outliers' signature
c(1780, 'Hidden Build  |  prototype, facts DRAFT', B(30), (220, 220, 220))
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ballhead_3d_sample_2026-12-02.png'))
print('ok')
