# Prototype frame (Outliers 2026-11-30): narrated MONEY "video essay" (long-form, 16:9).
# Format proof: Casual Finance (@CasuallyFinance, ~1.3 yr old, 433K subs, 32.9M views, 218 videos, avg ~151K, ~12:46 long;
# top: "The New American Housing Crisis Has Landed" 2.4M) - OutlierKit page updated 7 Nov 2026.
# Our twist: a QS prices it. "Dubai's property boom: what it COSTS to build vs what you PAY" - cost-to-build vs sale price bars.
# 100% free: PIL only, 0 credits. ALL NUMBERS ARE PLACEHOLDERS until Mohamed gives real AED rates.
import os
from PIL import Image, ImageDraw, ImageFont
W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'ab.ttf')
f = lambda s: ImageFont.truetype(FONT, s)
img = Image.new('RGB', (W, H), (14, 16, 22)); d = ImageDraw.Draw(img)
for x in range(0, W, 80): d.line([(x, 0), (x, H)], fill=(22, 25, 33))
for y in range(0, H, 80): d.line([(0, y), (W, y)], fill=(22, 25, 33))

d.text((90, 70), "DUBAI'S PROPERTY BOOM", font=f(96), fill=(245, 245, 245))
d.text((90, 180), "...it's worse than you think.", font=f(60), fill=(255, 196, 60))

# bar chart: AED per sq ft (PLACEHOLDERS)
rows = [("Cost to BUILD (QS estimate)", 450, (90, 200, 120)),
        ("Average PRICE you pay", 1650, (235, 70, 70))]
base_y, maxv, maxw = 420, 1800, 1250
for i, (label, v, col) in enumerate(rows):
    y = base_y + i * 230
    d.text((90, y - 70), label, font=f(48), fill=(210, 210, 210))
    w = int(maxw * v / maxv)
    d.rounded_rectangle([90, y, 90 + w, y + 110], radius=14, fill=col)
    d.text((110 + w, y + 18), f"AED {v:,}/sqft", font=f(64), fill=(245, 245, 245))

d.rounded_rectangle([90, 880, 1340, 990], radius=16, fill=(255, 196, 60))
d.text((120, 895), "WHERE DOES AED 1,200/sqft GO?", font=f(64), fill=(14, 16, 22))
d.text((1390, 890), "OUR MATH", font=f(44), fill=(170, 170, 170))
d.text((1390, 945), "a QS prices it", font=f(36), fill=(170, 170, 170))
d.text((90, 1020), "PLACEHOLDER NUMBERS - not real rates", font=f(30), fill=(235, 70, 70))
out = os.path.join(HERE, 'money_essay_sample_2026-11-30.png')
img.save(out); print(out)
