"""Prototype frame: Malayalam 'how it's built' explainer Short (Outliers 2026-12-01, score 7).
Proof: factory digest Malayalam ('how it's made', 661K subs, 223M views) has stalled (0 uploads in 28 days, Nov 2026).
Our angle: Dubai/Kerala construction explained in Malayalam by a QS. Free: PIL + raqm + Noto Malayalam (tools/fonts).
Malayalam wording is DRAFT; Mohamed must check it. Cost figure is a PLACEHOLDER."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
ML = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), s)
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(LAT, s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (236, 242, 248)); d = ImageDraw.Draw(im)

def c(y, t, f, fill, **kw):
    w = d.textlength(t, font=f, **kw); d.text(((W - w) / 2, y), t, font=f, fill=fill, **kw)

# hook band (Malayalam)
d.rectangle([0, 0, W, 330], fill=(18, 38, 66))
c(60, 'ബുർജ് ഖലീഫയുടെ', ML(84), (255, 210, 60), language='ml')
c(180, 'അടിത്തറ എത്ര ആഴത്തിൽ?', ML(62), (255, 255, 255), language='ml')

# isometric-ish cutaway: ground, pile cap, piles
gy = 900
d.rectangle([0, 560, W, gy], fill=(205, 228, 245))                    # sky
d.polygon([(460, gy), (620, gy), (560, 420), (520, 420)], fill=(150, 160, 175))  # tower stub
d.rectangle([520, 380, 560, 430], fill=(120, 130, 145))
for i, col in enumerate([(181, 140, 96), (160, 120, 80), (140, 102, 66)]):  # soil layers
    d.rectangle([0, gy + i * 230, W, gy + (i + 1) * 230], fill=col)
d.rectangle([250, gy, 830, gy + 110], fill=(170, 170, 170), outline=(60, 60, 60), width=4)  # raft
for x in range(290, 800, 85):                                              # piles
    d.rectangle([x, gy + 110, x + 34, gy + 640], fill=(200, 200, 200), outline=(60, 60, 60), width=3)
# dimension line
d.line([900, gy, 900, gy + 640], fill=(255, 255, 255), width=5)
for yy in (gy, gy + 640):
    d.line([875, yy, 925, yy], fill=(255, 255, 255), width=5)
d.text((815, gy + 280), '~50 m', font=B(44), fill=(255, 255, 255))
d.text((300, gy + 30), 'RAFT', font=B(40), fill=(40, 40, 40))
d.text((60, gy + 560), '192 piles', font=B(40), fill=(255, 255, 255))

# Malayalam explanation + QS number
c(1600, 'ഭൂമിക്കടിയിൽ ഒരു "കാട്" - 192 തൂണുകൾ', ML(46), (18, 38, 66), language='ml')
c(1690, 'QS math: piles alone = AED ??M (placeholder)', B(40), (200, 40, 40))
c(1770, 'ഭാഗം 1', ML(40), (80, 80, 80), language='ml')
c(1850, '[DRAFT - Malayalam + numbers to be checked]', B(26), (150, 150, 150))
out = os.path.join(D, 'malayalam_howbuilt_sample_2026-12-01.png'); im.save(out); print(out)
