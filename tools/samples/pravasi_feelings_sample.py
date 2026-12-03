"""Prototype frame: 'Pravasi feelings' sad-cartoon relatable Reel (Discovery 2026-12-03, score 7).
Proof: Oumy Sanctuary (FB creator, 286K followers): sad ball-head cartoon reels 772K reactions / 86K shares and
550K / 68K shares (11-12% share ratio, 2-3x its follower count). Seen in Mohamed's FB Reels feed 3 Dec 2026.
Our angle (original, not a copy): the Gulf expat (pravasi) life -- labour-camp bunk, video call home, salary day,
missing Onam -- one quiet feeling per reel, English + Malayalam line, ends with a question to drive comments/shares.
Free: PIL only (plus Noto Malayalam in tools/fonts). Malayalam wording is DRAFT; Mohamed must check it."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '..', 'fonts')
ML = lambda s: ImageFont.truetype(os.path.join(F, 'NotoSansMalayalam-Bold.ttf'), s)
B = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (14, 22, 44)); d = ImageDraw.Draw(im)

# night room gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(16 + 18 * t), int(24 + 22 * t), int(48 + 30 * t)))

# window with Dubai skyline at night
d.rectangle([600, 360, 1000, 760], fill=(28, 40, 78), outline=(70, 84, 120), width=10)
for x, h in [(620, 220), (680, 300), (730, 180), (790, 360), (812, 390), (850, 250), (910, 200), (950, 280)]:
    d.rectangle([x, 750 - h, x + 40, 750], fill=(20, 28, 54))
    for wy in range(760 - h + 20, 745, 34):
        for wx in (x + 8, x + 24):
            if (wx * 7 + wy) % 5: d.rectangle([wx, wy, wx + 6, wy + 10], fill=(255, 214, 120))
d.polygon([(812, 360), (822, 300), (832, 360)], fill=(20, 28, 54))  # spire
d.line([(800, 360), (800, 760)], fill=(70, 84, 120), width=8)
d.line([(600, 560), (1000, 560)], fill=(70, 84, 120), width=8)

# bunk bed (labour camp)
d.rectangle([60, 820, 1020, 860], fill=(90, 96, 110))         # top bunk
d.rectangle([60, 1290, 1020, 1340], fill=(90, 96, 110))       # bottom bunk frame
for x in (60, 1000): d.rectangle([x, 700, x + 22, 1500], fill=(120, 126, 140))
d.rectangle([84, 1230, 996, 1292], fill=(200, 205, 215))      # mattress
d.ellipse([110, 1160, 330, 1240], fill=(235, 235, 240))       # pillow

# phone glow on face
glow = Image.new('RGB', (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
g.ellipse([300, 900, 760, 1300], fill=(90, 120, 170))
glow = glow.filter(ImageFilter.GaussianBlur(90))
im = Image.blend(im, Image.composite(glow, im, glow.convert('L')), 0.55); d = ImageDraw.Draw(im)

# ball-head character lying on the bed, holding phone up
d.rounded_rectangle([300, 1180, 760, 1260], 40, fill=(70, 110, 160))   # body (blanket)
hx, hy, r = 330, 1090, 120
d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=(242, 236, 228), outline=(40, 40, 50), width=6)
# sad brows, eyes, tear, small smile (smiling for the call)
d.line([(hx - 75, hy - 36), (hx - 20, hy - 58)], fill=(40, 40, 50), width=8)
d.line([(hx + 30, hy - 58), (hx + 85, hy - 36)], fill=(40, 40, 50), width=8)
for ex in (hx - 45, hx + 55):
    d.ellipse([ex - 18, hy - 22, ex + 18, hy + 18], fill=(40, 40, 50))
    d.ellipse([ex - 8, hy - 16, ex + 2, hy - 6], fill=(255, 255, 255))
d.polygon([(hx + 62, hy + 18), (hx + 52, hy + 56), (hx + 72, hy + 56)], fill=(120, 190, 255))
d.ellipse([hx + 50, hy + 46, hx + 74, hy + 70], fill=(120, 190, 255))
d.arc([hx - 40, hy + 20, hx + 40, hy + 70], 20, 160, fill=(40, 40, 50), width=7)
# arm + phone showing "Amma" video call
d.line([(470, 1200), (560, 1040)], fill=(242, 236, 228), width=34)
d.rounded_rectangle([520, 860, 680, 1060], 22, fill=(30, 30, 36))
d.rounded_rectangle([532, 874, 668, 1046], 14, fill=(250, 220, 170))
d.ellipse([570, 900, 630, 960], fill=(120, 80, 60))                  # amma face (simple)
d.text((560, 975), 'Amma', font=B(26), fill=(60, 40, 30))
d.ellipse([582, 1010, 618, 1036], fill=(60, 200, 90))                # call button

def c(y, t, f, fill, **kw):
    w = d.textlength(t, font=f, **kw); d.text(((W - w) / 2, y), t, font=f, fill=fill, **kw)

# top caption (English + Malayalam DRAFT)
c(110, 'Smiling on the video call', B(64), (255, 255, 255))
c(195, "so Amma doesn't worry.", B(64), (255, 255, 255))
c(290, 'അമ്മ വിഷമിക്കാതിരിക്കാൻ ചിരിച്ചുകൊണ്ട്...', ML(40), (255, 214, 120), language='ml')
# bottom question (comment + share driver)
d.rounded_rectangle([90, 1600, 990, 1760], 36, fill=(255, 255, 255))
c(1625, 'Be honest: how many of us', B(48), (20, 28, 54))
c(1690, 'do this every week?', B(48), (20, 28, 54))
d.text((40, 1860), 'PROTOTYPE - Discovery 3 Dec 2026 - wording DRAFT', font=B(24), fill=(150, 160, 190))
out = os.path.join(D, 'pravasi_feelings_sample_2026-12-03.png'); im.save(out); print(out)
