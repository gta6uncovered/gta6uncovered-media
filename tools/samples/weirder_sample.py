"""FREE prototype (PIL): 'Why This X Does a Weird Thing' engineering Short, cover frame. Card O44, 22 Dec 2026.
Shell copied from Kinetic Studios (75-90 s 3D Shorts, one weird feature + the engineering reason); topic and drawing are ours.
Fact on screen: tower cranes are left free to slew ('weathervane') out of service so the jib turns with the wind instead of
taking it side-on. Mohamed checks the wording before any use."""
import os, math
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); W, HH = 1080, 1920
FD = os.path.join(H, '../fonts')
cands = [os.path.join(FD, f) for f in sorted(os.listdir(FD))] if os.path.isdir(FD) else []
FONT = next((p for p in cands if p.endswith('.ttf') and ('Anton' in p or 'Black' in p or 'Bold' in p) and 'mal' not in p.lower() and 'arab' not in p.lower()),
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
F = lambda s: ImageFont.truetype(FONT, s)
img = Image.new('RGB', (W, HH)); d = ImageDraw.Draw(img)
for y in range(HH):  # dusk sky
    t = y / HH; d.line((0, y, W, y), fill=(int(18 + 40 * t), int(26 + 50 * t), int(48 + 60 * t)))
# skyline silhouette
xs = 0
import random; r = random.Random(7)
while xs < W:
    w = r.randint(50, 120); h = r.randint(150, 520)
    d.rectangle((xs, 1500 - h, xs + w, 1920), fill=(12, 16, 28))
    for wy in range(1500 - h + 20, 1500, 34):
        for wx in range(xs + 10, xs + w - 10, 22):
            if r.random() < .25: d.rectangle((wx, wy, wx + 8, wy + 12), fill=(230, 190, 110))
    xs += w + r.randint(4, 20)
d.polygon([(860, 1500), (880, 760), (900, 1500)], fill=(12, 16, 28))  # needle tower
d.rectangle((0, 1500, W, HH), fill=(14, 18, 30))
# tower crane (lattice)
mx, top, base = 470, 640, 1520
for x0 in (mx - 34, mx + 34): d.line((x0, top, x0, base), fill=(250, 196, 40), width=9)
for y in range(top, base, 60):
    d.line((mx - 34, y, mx + 34, y + 60), fill=(220, 170, 30), width=5); d.line((mx + 34, y, mx - 34, y + 60), fill=(220, 170, 30), width=5)
d.rectangle((mx - 52, top - 40, mx + 52, top + 10), fill=(60, 64, 70))           # slewing unit
d.polygon([(mx, top - 190), (mx - 20, top - 40), (mx + 20, top - 40)], fill=(250, 196, 40))  # tower head
jl, jr, jy = mx - 200, mx + 520, top - 40                                           # jib + counter-jib
d.rectangle((mx, jy - 30, jr, jy), fill=(250, 196, 40)); d.rectangle((jl, jy - 30, mx, jy), fill=(250, 196, 40))
for x in range(mx, jr, 44): d.line((x, jy - 30, x + 44, jy), fill=(200, 150, 20), width=4)
d.rectangle((jl, jy, jl + 90, jy + 70), fill=(110, 112, 118))                        # counterweight
d.line((mx, top - 190, jr - 10, jy - 30), fill=(230, 230, 230), width=3); d.line((mx, top - 190, jl + 10, jy - 30), fill=(230, 230, 230), width=3)
d.line((jr - 120, jy, jr - 120, jy + 260), fill=(200, 200, 200), width=3); d.rectangle((jr - 140, jy + 260, jr - 100, jy + 300), fill=(250, 196, 40))
# wind arrows
for i, y in enumerate((470, 560, 1000, 1100)):
    x = 60 + (i % 2) * 40; d.line((x, y, x + 230, y), fill=(150, 220, 255), width=10)
    d.polygon([(x + 230, y - 22), (x + 275, y), (x + 230, y + 22)], fill=(150, 220, 255))
d.text((70, 380), 'WIND', font=F(56), fill=(150, 220, 255))
# slew arc
bb = (mx - 260, top - 150, mx + 260, top + 70)
for a in range(200, 330, 8): d.arc(bb, a, a + 5, fill=(255, 255, 255), width=8)
ax, ay = mx + 260 * math.cos(math.radians(330)), (top - 40) + 110 * math.sin(math.radians(330))
d.polygon([(ax - 6, ay - 34), (ax + 34, ay + 4), (ax - 16, ay + 22)], fill=(255, 255, 255))
d.rounded_rectangle((mx + 60, top + 40, mx + 500, top + 140), 18, fill=(200, 40, 40))
d.text((mx + 95, top + 58), 'BRAKE: OFF', font=F(56), fill=(255, 255, 255))
# title (2 lines, one gold word) + payoff tag
def ctext(y, s, f, fill):
    w = d.textlength(s, font=f); d.text(((W - w) / 2 + 4, y + 4), s, font=f, fill=(0, 0, 0)); d.text(((W - w) / 2, y), s, font=f, fill=fill)
ctext(90, 'Why Dubai cranes are left', F(70), (255, 255, 255))
ctext(180, 'FREE TO SPIN', F(110), (255, 205, 60))
ctext(1590, 'Fighting the wind breaks the crane.', F(50), (255, 255, 255))
ctext(1660, 'Turning with it saves it.', F(50), (255, 255, 255))
ctext(1830, 'Hidden Build  |  checked by a site QS', F(36), (180, 190, 205))
out = os.path.join(H, 'weirder_sample_2026-12-22.png'); img.save(out); print(out)
