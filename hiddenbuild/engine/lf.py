"""Hidden Build LONG-FORM engine (16:9, 1920x1080). Code-drawn 'ink explainer' scenes, Kokoro voice, subtitles, chapter cards.
Usage: python3 lf.py scripts/lf001_x.py [--preview SECONDS]   (preview renders only stills for a contact sheet)
No AI images needed -> unlimited, $0.
"""
import sys, os, re, math, random, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
W, H, FPS = 1920, 1080, 30
GF = '/usr/share/fonts/truetype/google-fonts/'
F_B = GF + 'Poppins-Bold.ttf'; F_M = GF + 'Poppins-Medium.ttf'; F_AB = os.path.join(ROOT, '..', 'tools', 'fonts', 'ab.ttf')
spec = importlib.util.spec_from_file_location('ep', sys.argv[1]); ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
NAME = os.path.splitext(os.path.basename(sys.argv[1]))[0]
OUT = os.path.join(ROOT, 'out', NAME); os.makedirs(OUT, exist_ok=True)
PREVIEW = '--preview' in sys.argv
def fnt(p, s, _c={}):
    if (p, s) not in _c: _c[(p, s)] = ImageFont.truetype(p, s)
    return _c[(p, s)]
INK = (38, 34, 30); PAPER = (246, 238, 220); SAND = (232, 204, 150); SAND2 = (214, 180, 120); ROCK = (176, 146, 112); ROCK2 = (150, 120, 92)
WATER = (64, 150, 224); WATER2 = (40, 110, 190); GREEN = (96, 160, 80); GOLD = (255, 196, 0); SKY1 = (150, 205, 240); SKY2 = (236, 244, 248)
# ---------------- voice ----------------
from kokoro_onnx import Kokoro
KK = os.environ.get('KK', '/tmp/kk'); k = Kokoro(KK + '/kokoro-v1.0.onnx', KK + '/voices-v1.0.bin')
VOICE = getattr(ep, 'VOICE', 'bm_george'); SPEED = getattr(ep, 'SPEED', 1.0)
PAD = getattr(ep, 'PAD', 0.18); t = 0.4; segs = []; audio = []; sr = 24000
audio.append(np.zeros(int(0.6 * sr), dtype=np.float32))
for i, b in enumerate(ep.BEATS):
    a, sr = k.create(b['text'], voice=VOICE, speed=SPEED, lang=('en-gb' if VOICE.startswith('b') else 'en-us')); d = len(a) / sr
    extra = 0.5 if b.get('ch') else 0.0
    segs.append(dict(b=b, t0=t, t1=t + d + PAD + extra, d=d))
    audio.append(a.astype(np.float32)); audio.append(np.zeros(int((PAD + extra) * sr), dtype=np.float32)); t += d + PAD + extra
TOTAL = t + 1.5; audio.append(np.zeros(int(1.5 * sr), dtype=np.float32))
vo = np.concatenate(audio); sf.write(OUT + '/vo.wav', vo, sr)
# scene runs (consecutive beats with same scene share a clock) + param interpolation
run0 = 0; prev = None
for i, s in enumerate(segs):
    if s['b']['scene'] != (segs[i - 1]['b']['scene'] if i else None): run0 = s['t0']; prev = None
    s['run0'] = run0; s['pp'] = prev if prev is not None else s['b'].get('p', {}); prev = s['b'].get('p', {})
chapter = ''
for s in segs:
    if s['b'].get('ch') is not None: chapter = s['b']['ch']
    s['chap'] = chapter
# subtitles: split each beat into chunks of <= 2 lines (approx 70 chars), timed by length
def chunks(text):
    words = text.split(); out = []; cur = ''
    for w in words:
        if len(cur) + len(w) + 1 > 78 and cur: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out
for s in segs:
    cs = chunks(s['b']['text']); tot = sum(len(c) for c in cs); c0 = s['t0']; s['subs'] = []
    for c in cs: dd = s['d'] * len(c) / tot; s['subs'].append((c, c0, c0 + dd)); c0 += dd
# ---------------- drawing helpers ----------------
def ease(x): x = max(0.0, min(1.0, x)); return 0.5 - 0.5 * math.cos(math.pi * x)
def grad(c1, c2, h=H):
    a = np.linspace(0, 1, h)[:, None, None]; arr = (np.array(c1)[None, None] * (1 - a) + np.array(c2)[None, None] * a)
    return Image.fromarray(np.repeat(arr, W, axis=1).astype(np.uint8))
BG_DAY = grad(SKY1, SKY2); BG_NIGHT = grad((10, 16, 40), (40, 48, 90)); BG_PAPER = Image.new('RGB', (W, H), PAPER)
def lerp(a, b, p): return a + (b - a) * p
def stick(d, x, y, s=170, phase=0.0, col=INK, wrap=(240, 240, 235), arm=None, look=1, carry=None):
    """stick person standing on (x,y). phase drives walking. arm: angle override (radians) for working arm."""
    lw = max(4, int(s / 26)); hy = y - s * 0.86; r = s * 0.13
    d.ellipse((x - r, hy - r, x + r, hy + r), fill=(250, 226, 190), outline=col, width=lw)
    d.chord((x - r * 1.08, hy - r * 1.15, x + r * 1.08, hy + r * 0.35), 180, 360, fill=wrap, outline=col, width=lw)  # head wrap
    d.ellipse((x + look * r * 0.35 - 4, hy - 4, x + look * r * 0.35 + 4, hy + 4), fill=col)
    neck = y - s * 0.72; hip = y - s * 0.36
    d.line((x, neck, x, hip), fill=col, width=lw)
    sw = math.sin(phase) * 0.45
    for sgn in (1, -1):
        a = sgn * sw; d.line((x, hip, x + math.sin(a) * s * 0.36, y - (1 - math.cos(a)) * 6), fill=col, width=lw)
    for sgn in (1, -1):
        a = (arm if (arm is not None and sgn == 1) else -sgn * sw * 0.8 + (0.25 if sgn == 1 else -0.25))
        ex, ey = x + math.sin(a) * s * 0.32 * sgn if arm is None or sgn != 1 else x + math.cos(a) * s * 0.32, neck + 8 + (math.cos(a) * s * 0.32 if arm is None or sgn != 1 else -math.sin(a) * s * 0.32)
        d.line((x, neck + 8, ex, ey), fill=col, width=lw)
        if carry and sgn == 1: carry(d, ex, ey)
def pot(d, x, y): d.ellipse((x - 22, y - 10, x + 22, y + 34), fill=(190, 110, 60), outline=INK, width=4); d.rectangle((x - 9, y - 18, x + 9, y - 6), fill=(190, 110, 60), outline=INK, width=3)
def palm(d, x, y, s=1.0):
    d.line((x, y, x + 10 * s, y - 150 * s), fill=(120, 84, 50), width=int(14 * s))
    tx, ty = x + 10 * s, y - 150 * s
    for a in range(0, 360, 50):
        r = math.radians(a + 20); d.line((tx, ty, tx + math.cos(r) * 80 * s, ty + abs(math.sin(r)) * 30 * s - 25 * s), fill=GREEN, width=int(12 * s))
def house(d, x, y, w=120, h=90):
    d.rectangle((x, y - h, x + w, y), fill=(222, 196, 160), outline=INK, width=4); d.rectangle((x + w * 0.4, y - h * 0.55, x + w * 0.6, y), fill=(120, 84, 50), outline=INK, width=3)
    for i in range(4): d.rectangle((x + i * w / 4 + 4, y - h - 12, x + i * w / 4 + w / 8 + 4, y - h), fill=(222, 196, 160), outline=INK, width=3)
def label(d, x, y, s, size=40, col=INK, bg=None, anchor='mm'):
    f = fnt(F_B, size)
    if bg:
        bb = d.textbbox((x, y), s, font=f, anchor=anchor); d.rounded_rectangle((bb[0] - 16, bb[1] - 10, bb[2] + 16, bb[3] + 10), radius=12, fill=bg, outline=INK, width=3)
    d.text((x, y), s, font=f, fill=col, anchor=anchor)
def arrow(d, x0, y0, x1, y1, col=INK, w=5):
    d.line((x0, y0, x1, y1), fill=col, width=w); a = math.atan2(y1 - y0, x1 - x0)
    for s in (2.6, -2.6): d.line((x1, y1, x1 + math.cos(a + s) * 22, y1 + math.sin(a + s) * 22), fill=col, width=w)
# ---------------- scenes ----------------
def dunes(d, base=760):
    d.polygon([(0, base)] + [(x, base - 60 * math.sin(x / 300) - 30 * math.sin(x / 113)) for x in range(0, W + 40, 40)] + [(W, H), (0, H)], fill=SAND, outline=INK)
    d.polygon([(0, base + 90)] + [(x, base + 90 - 40 * math.sin(x / 250 + 1)) for x in range(0, W + 40, 40)] + [(W, H), (0, H)], fill=SAND2)
def sc_sun(im, d, lt, p, pp):
    cx, cy = 1500, 230; rot = lt * 0.4
    for i in range(12):
        a = rot + i * math.pi / 6; d.line((cx + math.cos(a) * 130, cy + math.sin(a) * 130, cx + math.cos(a) * 185, cy + math.sin(a) * 185), fill=(255, 170, 0), width=10)
    d.ellipse((cx - 105, cy - 105, cx + 105, cy + 105), fill=(255, 205, 60), outline=INK, width=5)
    dunes(d)
    for i in range(5):
        x = 300 + i * 280; yy = 560 + 10 * math.sin(lt * 3 + i)
        d.line([(x + 18 * math.sin(lt * 4 + j / 3 + i), yy - j * 12) for j in range(8)], fill=(255, 150, 60), width=4)
    x = 200 + (lt * 70) % 1700; stick(d, x, 790, 200, lt * 6, carry=pot)
    if lt > 1.5: label(d, 260, 160, '50°C+', 64, (200, 40, 30), (255, 250, 240))
    for i in range(3): d.ellipse((x + 34 + i * 6, 640 + (lt * 120 + i * 30) % 60, x + 44 + i * 6, 656 + (lt * 120 + i * 30) % 60), fill=(120, 190, 240))
def surface(x): return 470 + (x - 380) * 0.27 if x >= 380 else 470 - (380 - x) * 1.45
def ground(d, aq=1.0):
    pts = [(x, surface(x)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=SAND, outline=INK)
    d.polygon([(x, surface(x) + 120) for x in range(0, W + 20, 20)] + [(W, H), (0, H)], fill=ROCK)
    for x in range(30, W, 140):
        for j in range(2): d.ellipse((x + j * 60, surface(x) + 200 + j * 70, x + j * 60 + 18, surface(x) + 212 + j * 70), fill=ROCK2)
    if aq > 0:  # aquifer lens under the mountain
        top = 740 - 40 * aq
        d.polygon([(0, top - 60), (250, top - 20), (520, top + 10), (700, 820), (520, 840), (0, 840)], fill=(110, 170, 225), outline=WATER2)
        for i in range(30):
            rx, ry = random.Random(i).randint(10, 600), random.Random(i * 7).randint(int(top), 830); d.ellipse((rx, ry, rx + 10, ry + 8), fill=(70, 130, 190))
        label(d, 230, 800, 'AQUIFER (wet gravel)', 30, (255, 255, 255))
def sc_rain(im, d, lt, p, pp):
    d.polygon([(0, 470), (160, 120), (300, 260), (380, 470)], fill=ROCK2, outline=INK)
    for i in range(3):
        cx = 120 + i * 150 + 30 * math.sin(lt + i); d.ellipse((cx - 110, 60, cx + 110, 150), fill=(120, 130, 145), outline=INK, width=4)
    for i in range(60):
        rx = 20 + (i * 37) % 560; ry = 160 + ((lt * 600 + i * 53) % 330); d.line((rx, ry, rx - 8, ry + 26), fill=WATER, width=4)
    fill = ease((lt) / 4) if p.get('fill') and not pp.get('fill') else (1.0 if p.get('fill') else 0.25)
    ground(d, fill)
    for i in range(14):  # seeping drops
        rx = 60 + i * 38; ry = 480 + ((lt * 90 + i * 40) % 250); d.ellipse((rx, ry, rx + 12, ry + 16), fill=WATER, outline=WATER2)
    house(d, 1560, surface(1560)); palm(d, 1720, surface(1720)); label(d, 1650, surface(1650) - 180, 'VILLAGE', 36, INK, (255, 250, 240))
    if lt > 2: arrow(d, 700, 300, 1450, 300, INK); label(d, 1075, 255, 'kilometres away', 34)
SHX = list(range(520, 1600, 110))
def tunnel_y(x): return lerp(780, 800, (x - 380) / (1600 - 380))
def sc_xsec(im, d, lt, p, pp):
    d.polygon([(0, 470), (160, 120), (300, 260), (380, 470)], fill=ROCK2, outline=INK)
    ground(d, 1.0)
    b0, b1 = pp.get('build', p.get('build', 0)), p.get('build', 0); bld = lerp(b0, b1, ease(lt / 3.0))
    # mother well
    if bld > 0:
        wy = lerp(surface(380), 800, min(1, bld / 0.15)); d.rectangle((362, surface(380), 398, wy), fill=(90, 70, 50), outline=INK, width=4)
        if bld >= 0.15: d.rectangle((364, 760, 396, 800), fill=WATER)
        if p.get('glow'): label(d, 380, 380, 'UMM AL FALAJ', 34, INK, (255, 250, 240)); label(d, 380, 425, '"the mother well"', 26)
    # tunnel
    if bld > 0.15:
        tx = lerp(380, 1600, min(1, (bld - 0.15) / 0.7)); d.line([(x, tunnel_y(x)) for x in range(380, int(tx) + 1, 10)], fill=(90, 70, 50), width=26)
        if p.get('flow'):
            d.line([(x, tunnel_y(x)) for x in range(380, int(tx) + 1, 10)], fill=WATER, width=14)
            for i in range(40):
                x = 380 + ((lt * 120 + i * 31) % (tx - 380)); d.ellipse((x - 5, tunnel_y(x) - 5, x + 5, tunnel_y(x) + 5), fill=(220, 240, 255))
    # shafts
    if p.get('shafts') or bld > 0.7:
        for x in SHX:
            if x < lerp(380, 1600, min(1, (bld - 0.15) / 0.7)):
                d.line((x, surface(x), x, tunnel_y(x)), fill=(90, 70, 50), width=12)
                d.chord((x - 34, surface(x) - 22, x + 34, surface(x) + 22), 180, 360, fill=SAND2, outline=INK, width=3)
    # village + outlet
    if p.get('village') or bld >= 1:
        for i, hx in enumerate((1640, 1780)): house(d, hx, surface(hx) + 4, 110, 80)
        palm(d, 1560, surface(1560)); palm(d, 1890, surface(1890), 0.8)
        if p.get('flow'):
            d.polygon([(1600, surface(1600) + 2), (1920, surface(1920) + 2), (1920, surface(1920) + 18), (1600, surface(1600) + 18)], fill=WATER)
            for i in range(5): d.rectangle((1610 + i * 60, surface(1610 + i * 60) + 24, 1650 + i * 60, surface(1610 + i * 60) + 40), fill=GREEN)
    if bld > 0.3 and lt > 1: label(d, 980, 690, 'gentle slope - gravity does the work', 30, INK, (255, 250, 240))
def sc_dig1(im, d, lt, p, pp):
    dunes(d, 820)
    d.rectangle((700, 760, 820, 830), fill=(150, 120, 92), outline=INK, width=5); d.line((680, 600, 840, 600), fill=INK, width=8)
    d.line((690, 600, 700, 760), fill=INK, width=8); d.line((830, 600, 820, 760), fill=INK, width=8)
    ph = (lt * 1.2) % 2; by = 760 - 140 * (ph if ph < 1 else 2 - ph)
    d.line((760, 600, 760, by), fill=(120, 90, 60), width=4); d.rectangle((740, by, 780, by + 40), fill=(120, 84, 50), outline=INK, width=3)
    stick(d, 920, 830, 220, 0, arm=math.radians(110 + 20 * math.sin(lt * 4)), look=-1)
    for i in range(3): d.ellipse((960 + i * 8, 620 + (lt * 100 + i * 20) % 50, 970 + i * 8, 636 + (lt * 100 + i * 20) % 50), fill=(120, 190, 240))
    label(d, 1400, 300, 'x 1,000 buckets a day?', 52, (200, 40, 30), (255, 250, 240))
def sc_slope(im, d, lt, p, pp):
    im.paste(BG_PAPER); d.rectangle((0, 300, W, 800), fill=ROCK)
    pts_top = [(x, 470 + x * 0.06) for x in range(0, W + 20, 20)]; pts_bot = [(x, 610 + x * 0.06) for x in range(W + 20, -20, -20)]
    d.polygon(pts_top + pts_bot, fill=(90, 70, 50), outline=INK)
    d.polygon([(x, 560 + x * 0.06) for x in range(0, W + 20, 20)] + pts_bot, fill=WATER)
    for i in range(50):
        x = (lt * 220 + i * 41) % W; d.ellipse((x - 6, 585 + x * 0.06 - 6, x + 6, 585 + x * 0.06 + 6), fill=(220, 240, 255))
    d.line((200, 840, 1700, 840), fill=INK, width=4); d.line((200, 840, 1700, 900), fill=(200, 40, 30), width=5)
    label(d, 950, 250, 'tiny slope: just enough for gravity', 40, INK, (255, 250, 240))
    if lt > 3: label(d, 450, 140, 'too steep = erosion', 34, (200, 40, 30), (255, 250, 240)); label(d, 1450, 140, 'too flat = still water', 34, (200, 40, 30), (255, 250, 240))
def sc_sight(im, d, lt, p, pp):
    dunes(d, 800)
    xs = [300, 900, 1500]
    for x in xs: d.line((x, 520, x, 820), fill=(120, 84, 50), width=10); d.ellipse((x - 14, 506, x + 14, 534), fill=(200, 40, 30), outline=INK, width=3)
    d.line((300, 540, 1500, 560), fill=INK, width=3)
    stick(d, 220, 830, 200, 0, look=1, arm=math.radians(20))
    d.line((210, 650, 300, 540), fill=(200, 40, 30), width=2)
    for i, x in enumerate(xs[:-1]):
        if lt > 1 + i: label(d, (x + xs[i + 1]) / 2, 900, '≈ level check', 30, INK, (255, 250, 240))
    label(d, 960, 180, 'AREEF = master builder', 44, INK, (255, 250, 240))
def sc_dig2(im, d, lt, p, pp):
    im.paste(BG_DAY); d.rectangle((0, 420, W, H), fill=SAND); d.rectangle((0, 520, W, H), fill=ROCK); d.line((0, 420, W, 420), fill=INK, width=4)
    shafts = [360, 960, 1560]; prog = ease(lt / 12)
    for x in shafts:
        d.rectangle((x - 28, 420, x + 28, 840), fill=(90, 70, 50), outline=INK, width=4); d.chord((x - 70, 390, x + 70, 450), 180, 360, fill=SAND2, outline=INK, width=4)
        d.line((x - 60, 330, x + 60, 330), fill=INK, width=8); d.line((x - 50, 330, x - 60, 420), fill=INK, width=6); d.line((x + 50, 330, x + 60, 420), fill=INK, width=6)
        reach = 300 * prog; d.rectangle((x - reach, 780, x + reach, 850), fill=(90, 70, 50))
    for i, x in enumerate(shafts):
        ph = (lt * 0.5 + i * 0.3) % 2; by = 800 - 380 * (ph if ph < 1 else 2 - ph)
        d.line((x, 330, x, by), fill=(120, 90, 60), width=4); d.polygon([(x - 22, by), (x + 22, by), (x + 16, by + 34), (x - 16, by + 34)], fill=(160, 110, 60), outline=INK)
        stick(d, x + 120, 420, 150, 0, arm=math.radians(100 + 15 * math.sin(lt * 3 + i)), look=-1)
        wx = x + 60 + 100 * prog; stick(d, wx, 848, 70, 0, arm=math.radians(40 + 50 * abs(math.sin(lt * 5 + i))))
    label(d, 960, 160, 'shafts every ~15–20 m', 46, INK, (255, 250, 240))
    if prog > 0.95: label(d, 960, 240, 'teams meet underground', 36, INK, (255, 250, 240))
def sc_share(im, d, lt, p, pp):
    im.paste(BG_DAY); d.rectangle((0, 520, W, H), fill=SAND); d.line((0, 520, W, 520), fill=INK, width=4)
    d.rectangle((0, 600, W, 640), fill=WATER, outline=INK)
    for i in range(6):
        x = 150 + i * 300; on = int(lt / 2.5) % 6 == i
        d.rectangle((x, 640, x + 30, 690), fill=WATER if on else (120, 84, 50), outline=INK, width=3)
        d.rectangle((x - 80, 700, x + 110, 1000), fill=(110, 175, 90) if on else (170, 165, 100), outline=INK, width=4)
        if on: d.rectangle((x + 5, 690, x + 25, 760), fill=WATER)
        palm(d, x + 10, 520, 0.8)
    for i in range(3): house(d, 600 + i * 380, 520, 130, 90)
def sc_sundial(im, d, lt, p, pp):
    dunes(d, 820); cx, cy = 960, 860
    sun_a = lerp(math.radians(200), math.radians(340), (lt % 12) / 12)
    sx, sy = cx + math.cos(sun_a) * 700, 600 + math.sin(sun_a) * 450; d.ellipse((sx - 60, sy - 60, sx + 60, sy + 60), fill=GOLD, outline=INK, width=4)
    for i in range(7): x = 560 + i * 130; d.line((x, cy - 10, x, cy + 30), fill=INK, width=6)
    sh = cx - (sx - cx) * 0.8; d.line((cx, cy, sh, cy + 12), fill=(80, 70, 60), width=16)
    d.line((cx, cy, cx, 470), fill=(120, 84, 50), width=18)
    label(d, 960, 380, 'LAMAD (sundial pole)', 34, INK, (255, 250, 240)); label(d, 1560, 180, '1 athar ≈ 30 minutes', 46, INK, (255, 250, 240))
    stick(d, 380, 880, 180, 0, look=1)
def sc_stars(im, d, lt, p, pp):
    im.paste(BG_NIGHT)
    for i in range(140):
        r = random.Random(i); x, y = r.randint(0, W), r.randint(0, 700); tw = 2 + 2 * abs(math.sin(lt * 2 + i)); d.ellipse((x - tw, y - tw, x + tw, y + tw), fill=(255, 255, 230))
    sy = 700 - 60 * lt % 600; d.ellipse((1200 - 14, sy - 14, 1200 + 14, sy + 14), fill=(255, 240, 150)); d.line((1200, sy - 30, 1200, sy + 30), fill=(255, 240, 150), width=3); d.line((1170, sy, 1230, sy), fill=(255, 240, 150), width=3)
    d.polygon([(0, 760), (400, 640), (800, 720), (1200, 620), (1600, 700), (W, 650), (W, H), (0, H)], fill=(30, 30, 40))
    stick(d, 700, 940, 200, 0, col=(230, 230, 230), wrap=(200, 200, 200), look=1)
    label(d, 960, 120, 'night shifts timed by the stars', 44, (255, 255, 255))
def sc_compare(im, d, lt, p, pp):
    d.rectangle((0, 700, W, H), fill=SAND); d.line((960, 0, 960, H), fill=INK, width=6)
    for i in range(6):
        x = 60 + i * 140; d.rectangle((x, 380, x + 40, 700), fill=(200, 190, 175), outline=INK, width=3); d.arc((x + 40, 380, x + 140, 520), 180, 360, fill=INK, width=4)
    d.rectangle((40, 340, 920, 380), fill=(200, 190, 175), outline=INK, width=3); d.rectangle((40, 330, 920, 345), fill=WATER)
    label(d, 480, 160, 'ROME: above ground', 46, INK, (255, 250, 240))
    d.rectangle((960, 700, W, H), fill=ROCK); d.line((1000, 900, 1880, 930), fill=(90, 70, 50), width=30); d.line((1000, 900, 1880, 930), fill=WATER, width=16)
    for x in range(1080, 1880, 160): d.line((x, 700, x, 902 + (x - 1000) * 0.034), fill=(90, 70, 50), width=10)
    label(d, 1440, 160, 'OMAN: hidden underground', 46, INK, (255, 250, 240))
    if lt > 2: label(d, 1440, 560, 'no sun  ·  no floods  ·  less evaporation', 32)
def sc_today(im, d, lt, p, pp):
    im.paste(BG_PAPER)
    stats = [('3,000+', 'aflaj still working in Oman'), ('30–50%', "of Oman's water (UNESCO)"), ('5', 'aflaj are World Heritage')]
    for i, (big, small) in enumerate(stats):
        a = ease((lt - i * 0.8) / 0.8)
        if a <= 0: continue
        y = 140 + i * 230 + (1 - a) * 40
        d.rounded_rectangle((300, y, 1620, y + 190), radius=30, fill=(255, 250, 240), outline=INK, width=5)
        d.text((360, y + 95), big, font=fnt(F_AB, 100), fill=WATER2, anchor='lm'); d.text((860, y + 95), small, font=fnt(F_B, 44), fill=INK, anchor='lm')
def sc_end(im, d, lt, p, pp):
    im.paste(BG_PAPER); label(d, 960, 330, 'If your city lost power tomorrow,', 64); label(d, 960, 430, 'how would YOU get water?', 72, WATER2)
    a = ease(lt / 1.2); d.rounded_rectangle((760, 620, 1160, 720), radius=24, fill=(220, 30, 30) if a > 0.5 else (240, 240, 240), outline=INK, width=4)
    label(d, 960, 670, 'SUBSCRIBE', 44, (255, 255, 255) if a > 0.5 else INK)
def sc_types(im, d, lt, p, pp):
    im.paste(BG_PAPER)
    names = [('DAOUDI', 'deep mother well at the\nfoot of the mountains'), ('GHAILI', 'water from a wadi near the\nsurface, flow changes with rain'), ('AINI', 'water from a natural\nspring')]
    for i, (n, t) in enumerate(names):
        a = ease((lt - i * 1.2) / 0.6)
        if a <= 0: continue
        x = 120 + i * 580; y = 170 + (1 - a) * 40
        d.rounded_rectangle((x, y, x + 520, y + 640), radius=30, fill=(255, 250, 240), outline=INK, width=5)
        d.text((x + 260, y + 60), n, font=fnt(F_AB, 64), fill=WATER2, anchor='mm')
        cy = y + 330
        if i == 0:
            d.polygon([(x + 40, cy + 120), (x + 160, cy - 120), (x + 260, cy + 120)], fill=ROCK2, outline=INK); d.rectangle((x + 240, cy, x + 262, cy + 150), fill=(90, 70, 50)); d.line((x + 250, cy + 150, x + 480, cy + 170), fill=WATER, width=12)
        elif i == 1:
            d.line((x + 40, cy, x + 480, cy + 40), fill=WATER, width=26); d.line((x + 40, cy - 60, x + 480, cy - 20), fill=SAND2, width=8)
            for j in range(6): d.line((x + 80 + j * 70, cy - 160, x + 70 + j * 70, cy - 120), fill=WATER, width=4)
        else:
            d.ellipse((x + 180, cy - 60, x + 340, cy + 60), fill=(110, 170, 225), outline=INK, width=4)
            for j in range(5): d.arc((x + 230 - j * 4, cy - 120 - j * 10, x + 290 + j * 4, cy - 40 - j * 10), 200, 340, fill=WATER2, width=4)
        for j, ln in enumerate(t.split('\n')): d.text((x + 260, y + 520 + j * 46), ln, font=fnt(F_B, 29), fill=INK, anchor='mm')
def sc_wadi(im, d, lt, p, pp):
    d.rectangle((0, 520, W, H), fill=SAND); d.polygon([(560, 520), (760, 700), (1160, 700), (1360, 520)], fill=SAND2, outline=INK)
    fl = ease(((lt % 8) - 2) / 1.0) * ease((6 - (lt % 8)) / 1.0)
    if fl > 0:
        d.polygon([(600, 700 - 160 * fl), (1320, 700 - 160 * fl), (1160, 700), (760, 700)], fill=(150, 120, 80))
        for j in range(10): x = 640 + ((lt * 300 + j * 70) % 640); d.arc((x, 690 - 160 * fl, x + 60, 720 - 160 * fl), 180, 360, fill=(240, 230, 210), width=4)
    d.line([(100, 620), (560, 620), (700, 800), (1220, 800), (1360, 620), (1820, 620)], fill=(90, 70, 50), width=30)
    d.line([(100, 620), (560, 620), (700, 800), (1220, 800), (1360, 620), (1820, 620)], fill=WATER, width=16)
    label(d, 960, 860, 'channel dives UNDER the valley', 34, INK, (255, 250, 240))
    label(d, 960, 160, 'crossing a wadi', 50, INK, (255, 250, 240))
def sc_tower(im, d, lt, p, pp):
    dunes(d, 820); d.line((0, 900, W, 900), fill=WATER, width=22)
    x = 1200; d.polygon([(x - 90, 820), (x - 70, 360), (x + 70, 360), (x + 90, 820)], fill=(222, 196, 160), outline=INK)
    for j in range(5): d.rectangle((x - 80 + j * 34, 330, x - 62 + j * 34, 360), fill=(222, 196, 160), outline=INK, width=3)
    d.rectangle((x - 14, 440, x + 14, 490), fill=INK)
    stick(d, x, 360, 90, 0, look=-1)
    for i in range(3): palm(d, 300 + i * 220, 820, 0.9)
    label(d, 560, 200, 'watchtowers guarded the water', 46, INK, (255, 250, 240))
def sc_danger(im, d, lt, p, pp):
    im.paste(Image.new('RGB', (W, H), (40, 32, 26))); d.rectangle((0, 380, W, 760), fill=(110, 86, 64))
    lx, ly = 960, 560; fl = 1 + 0.08 * math.sin(lt * 13)
    for r in range(260, 40, -40): d.ellipse((lx - r * fl, ly - r * fl, lx + r * fl, ly + r * fl), fill=(110 + (260 - r) // 3, 86 + (260 - r) // 4, 50))
    d.polygon([(lx - 12, ly + 20), (lx + 12, ly + 20), (lx, ly - 26 * fl)], fill=(255, 200, 80))
    stick(d, 760, 760, 260, 0, arm=math.radians(50 + 40 * abs(math.sin(lt * 4))), wrap=(200, 190, 170))
    for i in range(30):
        x = (i * 67 + lt * 40) % W; y = 400 + (i * 37 + lt * 25) % 340; d.ellipse((x, y, x + 6, y + 6), fill=(170, 150, 120))
    if int(lt) % 6 > 2:
        for j in range(5): d.polygon([(1300 + j * 40, 380), (1330 + j * 40, 380), (1320 + j * 40, 420 + (lt * 60 % 80))], fill=(80, 60, 45))
    label(d, 960, 200, 'dark  ·  dusty  ·  little air  ·  risk of collapse', 40, (255, 255, 255))
def sc_qanat(im, d, lt, p, pp):
    im.paste(BG_PAPER)
    for i, (a, b) in enumerate((('PERSIA', 'qanat'), ('OMAN', 'falaj'))):
        x = 520 + i * 880; aa = ease((lt - i * 0.8) / 0.6)
        if aa <= 0: continue
        d.rounded_rectangle((x - 330, 300, x + 330, 680), radius=30, fill=(255, 250, 240), outline=INK, width=5)
        d.text((x, 400), a, font=fnt(F_AB, 80), fill=INK, anchor='mm'); d.text((x, 540), b, font=fnt(F_B, 64), fill=WATER2, anchor='mm')
    if lt > 1.6: d.text((960, 490), '≈', font=fnt(F_B, 140), fill=INK, anchor='mm')
    label(d, 960, 180, 'same idea, different names', 46, INK, (255, 250, 240))
SCENES = dict(sun=sc_sun, rain=sc_rain, xsec=sc_xsec, dig1=sc_dig1, slope=sc_slope, sight=sc_sight, dig2=sc_dig2, share=sc_share, sundial=sc_sundial, stars=sc_stars, compare=sc_compare, today=sc_today, end=sc_end, types=sc_types, wadi=sc_wadi, tower=sc_tower, danger=sc_danger, qanat=sc_qanat)
# ---------------- frame ----------------
def frame(tt):
    s = next((x for x in segs if x['t0'] <= tt < x['t1']), segs[-1] if tt >= segs[-1]['t0'] else segs[0])
    b = s['b']; im = BG_DAY.copy(); d = ImageDraw.Draw(im)
    SCENES[b['scene']](im, d, tt - s['run0'], b.get('p', {}), s['pp'] if s['pp'] is not b.get('p', {}) else {})
    # chapter chip + brand
    if s['chap']: label(d, 40, 50, s['chap'], 30, INK, (255, 250, 240), anchor='lm')
    d.text((W - 40, 50), 'HIDDEN BUILD', font=fnt(F_AB, 34), fill=GOLD, anchor='rm', stroke_width=5, stroke_fill=INK)
    # chapter title card
    if b.get('ch') and tt - s['t0'] < 2.6:
        a = ease((tt - s['t0']) / 0.4) * ease((2.6 - (tt - s['t0'])) / 0.4)
        y = 460; d.rounded_rectangle((360, y - 10, 1560, y + 150), radius=30, fill=(20, 24, 34), outline=GOLD, width=6)
        d.text((960, y + 70), b['ch'], font=fnt(F_AB, 72), fill=GOLD, anchor='mm')
    # subtitles
    sub = next((c for c in s['subs'] if c[1] <= tt < c[2] + 0.25), None)
    if sub:
        f = fnt(F_B, 44); lines = [sub[0]] if d.textlength(sub[0], font=f) < 1600 else None
        if lines is None:
            w = sub[0].split(); mid = len(w) // 2; lines = [' '.join(w[:mid]), ' '.join(w[mid:])]
        y0 = H - 70 - 58 * len(lines)
        for j, ln in enumerate(lines): d.text((W / 2, y0 + j * 58), ln, font=f, fill='white', anchor='ma', stroke_width=6, stroke_fill=(0, 0, 0))
    return im
if PREVIEW:
    shots = [frame(s['t0'] + min(2.8, s['d'] * 0.7)) for s in segs[::3]]
    tw, th = 480, 270; cols = 4; rows = (len(shots) + cols - 1) // cols; sheet = Image.new('RGB', (tw * cols, th * rows), 'white')
    for i, sh in enumerate(shots): sheet.paste(sh.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(os.path.join(ROOT, 'out', NAME + '_sheet.png')); print('total seconds', round(TOTAL, 1)); sys.exit()
proc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-i', OUT + '/vo.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                         '-shortest', '-movflags', '+faststart', os.path.join(ROOT, 'out', NAME + '.tmp.mp4')], stdin=subprocess.PIPE)
N = int(TOTAL * FPS)
for i in range(N):
    proc.stdin.write(frame(i / FPS).tobytes())
    if i % 900 == 0: print('frame', i, '/', N, flush=True)
proc.stdin.close(); rc = proc.wait()
if rc == 0: os.replace(os.path.join(ROOT, 'out', NAME + '.tmp.mp4'), os.path.join(ROOT, 'out', NAME + '.mp4')); print('done', round(TOTAL, 1), 's')
