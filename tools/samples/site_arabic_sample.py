"""Prototype frame: 'Dubai Site Arabic' word-card Short (format card 2026-12-01, score 7).
Free: PIL + raqm (Arabic shaping) + Noto fonts (OFL, in tools/fonts). 1080x1920.
Translations are DRAFT and must be checked by Mohamed before any upload."""
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
AR = ImageFont.truetype(os.path.join(F, 'NotoSansArabic-Bold.ttf'), 260)
ML = ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), 110)
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
B = lambda s: ImageFont.truetype(LAT, s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (247, 241, 228)); d = ImageDraw.Draw(im)
# top band
d.rectangle([0, 0, W, 300], fill=(0, 115, 47))
d.rectangle([0, 300, W, 318], fill=(206, 17, 38))
def c(y, t, f, fill, **kw):
    w = d.textlength(t, font=f, **kw); d.text(((W - w) / 2, y), t, font=f, fill=fill, **kw)
c(70, 'DUBAI SITE ARABIC', B(78), (255, 255, 255))
c(180, 'word 1 of 30  |  for site engineers & QS', B(38), (230, 245, 235))
# card
d.rounded_rectangle([70, 420, W - 70, 1500], 40, fill=(255, 255, 255), outline=(30, 30, 30), width=6)
c(420, 'حديد', AR, (20, 20, 20), direction='rtl', language='ar')
c(890, 'ha-DEED', B(96), (0, 115, 47))
d.line([180, 1010, W - 180, 1010], fill=(200, 200, 200), width=4)
c(1050, 'കമ്പി', ML, (206, 17, 38), language='ml')
c(1240, 'Steel / rebar', B(70), (40, 40, 40))
c(1350, 'Foreman: "Wain al-hadeed?" = Where is the steel?', B(30), (110, 110, 110))
# footer hook + cta
c(1590, 'Use it on site tomorrow.', B(56), (20, 20, 20))
c(1680, 'Save this. 29 words to go.', B(48), (0, 115, 47))
c(1830, '[DRAFT - translations to be checked]', B(28), (170, 170, 170))
out = os.path.join(D, 'site_arabic_sample_2026-12-01.png'); im.save(out); print(out)
