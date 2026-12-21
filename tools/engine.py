# GTA6 Uncovered video engine. Usage: python3 -I engine.py <video_dir> voice|preview|full
# <video_dir>/script.py defines NAME, LINES, SHOTS, CARDS, IMPACTS, DROP, TICKS, SOURCE.
import sys, os, json, math, subprocess, importlib.util
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

S = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]); MODE = sys.argv[2]
spec = importlib.util.spec_from_file_location('script', OUT + '/script.py'); sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
LINES, SHOTS, CARDS = sc.LINES, sc.SHOTS, sc.CARDS
IMPACTS_K = getattr(sc, 'IMPACTS', []); DROP = getattr(sc, 'DROP', None); TICKS = getattr(sc, 'TICKS', [])
CAP_Y = getattr(sc, 'CAP_Y', 1450); TAG = getattr(sc, 'TAG', ''); SOURCE = getattr(sc, 'SOURCE', ''); SPEED = getattr(sc, 'SPEED', 1.16); SEED = getattr(sc, 'SEED', 4)
FOOT = os.environ.get('FOOT', '/home/claude/footage')
AB, I4, I6 = S + '/fonts/ab.ttf', S + '/fonts/i4.ttf', S + '/fonts/i6.ttf'
W, H, FPS = 1080, 1920, 30
AC = (255, 90, 60); WH = (255, 255, 255); YEL = (255, 214, 64); BLK = (0, 0, 0); RED = (235, 50, 50); GRN = (60, 210, 120); GRY = (200, 200, 210)
COL = dict(w=WH, y=YEL, r=RED, g=GRN, a=AC, gr=GRY)
def C(c): return COL.get(c, c) if isinstance(c, str) else c
FONTS = {}
def F(p, s):
    s = max(1, int(s))
    if (p, s) not in FONTS: FONTS[(p, s)] = ImageFont.truetype(p, s)
    return FONTS[(p, s)]
def clamp(t): return max(0.0, min(1.0, t))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 1.9
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

# ---------------- voice ----------------
if MODE == 'voice':
    from kokoro_onnx import Kokoro
    k = Kokoro(os.environ.get('KK', '/tmp/kk') + '/kokoro-v1.0.onnx', os.environ.get('KK', '/tmp/kk') + '/voices-v1.0.bin'); dur = {}
    SAY = {'DacityCoin': 'duh-city coin', 'Yasmani': 'Yozmani', **getattr(sc, 'SAY', {})}  # spoken respelling only; captions keep the real word
    for key, txt in LINES:
        for w_, r_ in SAY.items(): txt = txt.replace(w_, r_)
        a, sr = k.create(txt, voice='am_fenrir', speed=SPEED, lang='en-us')
        sf.write(f'{OUT}/vo_{key}.wav', a, sr); dur[key] = len(a) / sr
    json.dump(dur, open(OUT + '/vo_durations.json', 'w')); print(dur, sum(dur.values())); sys.exit()

DUR = json.load(open(OUT + '/vo_durations.json'))
PAD = 0.12
SEGS, t = [], 0.0
for key, txt in LINES:
    d = DUR[key]; SEGS.append(dict(key=key, text=txt, t0=t, vo=d, t1=t + d + PAD)); t += d + PAD
TOTAL = SEGS[-1]['t0'] + SEGS[-1]['vo'] + 0.1
SEGS[-1]['t1'] = TOTAL
SEG = {s['key']: s for s in SEGS}
IMPACTS = [SEG[k]['t0'] + o for k, o in IMPACTS_K]

CUTS = []
for s in SEGS:
    shots = SHOTS[s['key']]; n = len(shots); span = s['t1'] - s['t0']
    for i, sh in enumerate(shots):
        f, st = sh[0], sh[1]; m = sh[2] if len(sh) > 2 else 99
        CUTS.append(dict(file=f, src=st, m=m, a=s['t0'] + span * i / n, b=s['t0'] + span * (i + 1) / n))

BPT = dict(b=((10, 26, 56), (22, 48, 90), (40, 80, 135)), r=((48, 12, 14), (80, 26, 30), (125, 45, 50)),
           g=((8, 40, 28), (20, 70, 50), (40, 115, 80)), k=((14, 14, 20), (30, 30, 42), (55, 55, 75)))
BPC = {}
def blueprint(theme):
    # OUR OWN PIXELS (PSYCHOLOGY rule 14): drafting-paper background with grid, glow and title-block lines
    if theme in BPC: return BPC[theme]
    bg, mn, mj = BPT.get(theme, BPT['b']); fw, fh = 1188, 2006
    im = Image.new('RGB', (fw, fh), bg); d = ImageDraw.Draw(im)
    for x in range(0, fw, 44): d.line([x, 0, x, fh], fill=mn, width=1)
    for y in range(0, fh, 44): d.line([0, y, fw, y], fill=mn, width=1)
    for x in range(0, fw, 220): d.line([x, 0, x, fh], fill=mj, width=3)
    for y in range(0, fh, 220): d.line([0, y, fw, y], fill=mj, width=3)
    glow = Image.new('L', (fw, fh), 0); gd = ImageDraw.Draw(glow)
    for r in range(700, 0, -20): gd.ellipse([fw / 2 - r, fh * 0.42 - r, fw / 2 + r, fh * 0.42 + r], fill=int(70 * (1 - r / 700)))
    im = Image.composite(Image.new('RGB', (fw, fh), tuple(min(255, v + 60) for v in mj)), im, glow)
    d = ImageDraw.Draw(im); d.rectangle([60, 60, fw - 60, fh - 60], outline=mj, width=4)
    d.text((fw - 90, fh - 330), 'GTA6 UNCOVERED · OUR MATH · QS-STYLE ESTIMATE', font=F(I4, 26), fill=mj, anchor='rm')
    BPC[theme] = im; return im

def load_shot(c):
    need = int(math.ceil((c['b'] - c['a']) * FPS)) + 2; n = min(need, int(c.get('m', 99) * FPS))
    if c['file'].startswith('@'):
        return [blueprint(c['file'][1:] or 'b')] * need
    cmd = ['ffmpeg', '-loglevel', 'error', '-ss', str(c['src']), '-i', f"{FOOT}/{c['file']}.mp4", '-frames:v', str(n), '-an',
           '-vf', ('fps=30,crop=512:864:704:108' if c['file'] == 't2' else 'fps=30,crop=640:1080:640:0') + ',scale=1188:2006:flags=lanczos,eq=contrast=1.08:saturation=1.18', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fw, fh = 1188, 2006; k = len(raw) // (fw * fh * 3)
    frs = [Image.frombuffer('RGB', (fw, fh), raw[i * fw * fh * 3:(i + 1) * fw * fh * 3]) for i in range(k)]
    if k < need: frs = [frs[min(k - 1, int(j * k / need))] for j in range(need)]  # slow-mo stretch inside the clean window
    return frs

def grad(h, top=True, a=200):
    g = Image.new('L', (1, h))
    for y in range(h): g.putpixel((0, y), int(a * ((1 - y / h) if top else (y / h)) ** 1.6))
    return g.resize((W, h))
TOPG, BOTG = grad(900, True, 225), grad(760, False, 235)
BLACK = Image.new('RGB', (W, H), BLK)

WORDS = []
for s in SEGS:
    ws = s['text'].split(); wt = [len(w) + 2 for w in ws]; tot = sum(wt); acc = 0
    for i, w in enumerate(ws):
        a = s['t0'] + 0.06 + (s['vo'] - 0.12) * acc / tot; acc += wt[i]; WORDS.append((a, w, s['key']))
def chunk_at(t):
    seg = [s for s in SEGS if s['t0'] <= t < s['t1']]
    if not seg: return None, -1, 0
    seg = seg[0]; ws = [w for w in WORDS if w[2] == seg['key']]
    idx = max([i for i, w in enumerate(ws) if w[0] <= t] or [0]); c0 = (idx // 3) * 3
    return [w[1] for w in ws[c0:c0 + 3]], idx - c0, t - ws[idx][0]

def text_c(d, xy, s, f, fill, sw=10, anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=BLK)

def lens(d, cx, cy, r, ring):
    a = math.radians(45); sx, sy = cx + (r - ring / 2) * math.cos(a), cy + (r - ring / 2) * math.sin(a)
    ex, ey = sx + r * 0.85 * math.cos(a), sy + r * 0.85 * math.sin(a); hw = int(ring * 1.2)
    d.line([sx, sy, ex, ey], fill=AC, width=hw); d.ellipse([ex - hw / 2, ey - hw / 2, ex + hw / 2, ey + hw / 2], fill=AC)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=AC); d.ellipse([cx - r + ring, cy - r + ring, cx + r - ring, cy + r - ring], fill=(14, 15, 19))
    d.text((cx, cy + r * 0.04), '6', font=F(AB, r * 1.3), fill=WH, anchor='mm')

def fmtv(v, fm):
    if fm == 'int': return f'{int(round(v)):,}'
    if fm == 'M': return f'{v:.1f}M' if v < 100 else f'{v:.0f}M'
    if fm == 'B': return f'{v:.2f}B'
    if fm == 'd1': return f'{v:.1f}'
    if fm == 'd2': return f'{v:.2f}'
    return f'{v:.0f}'

def fit(d, s, size, maxw=980, font=AB):
    while size > 20 and d.textlength(s, font=F(font, size)) > maxw: size -= 2
    return size

def star(d, x, y, r, fill):
    pts = [(x + (r if i % 2 == 0 else r * 0.42) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * 0.42) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=fill, outline=BLK)

def draw_icon(d, name, x, y, z, lt, e):
    R = lambda a, b, c, f, **k: d.rounded_rectangle([x + a * z, y + b * z, x + c * z, y + f * z], max(1, int(k.pop('r', 14) * z)), **k)
    E = lambda cx, cy, r, **k: d.ellipse([x + (cx - r) * z, y + (cy - r) * z, x + (cx + r) * z, y + (cy + r) * z], **k)
    L = lambda pts, f, w: d.line([(x + a * z, y + b * z) for a, b in pts], fill=f, width=max(1, int(w * z)), joint='curve')
    PG = lambda pts, f, **k: d.polygon([(x + a * z, y + b * z) for a, b in pts], fill=f, **k)
    ST, DK, LT = (150, 160, 178), (50, 56, 70), (205, 212, 225)
    if name == 'vault':
        R(-260, -230, 260, 230, fill=DK, outline=LT, width=8, r=24); E(0, 0, 190, fill=ST, outline=LT, width=10); E(0, 0, 140, fill=(110, 120, 140), outline=DK, width=6)
        for i in range(8):
            a = i * math.pi / 4; E(166 * math.cos(a), 166 * math.sin(a), 12, fill=DK)
        for i in range(3):
            a = lt * 1.6 + i * 2 * math.pi / 3; L([(0, 0), (105 * math.cos(a), 105 * math.sin(a))], YEL, 20); E(105 * math.cos(a), 105 * math.sin(a), 18, fill=YEL)
        E(0, 0, 32, fill=YEL, outline=BLK, width=3)
    elif name == 'vaults8':
        for i in range(8):
            if lt < i * 0.12: continue
            a, b = -330 + (i % 4) * 220, -110 + (i // 4) * 220
            R(a - 92, b - 92, a + 92, b + 92, fill=DK, outline=LT, width=5); E(a, b, 66, fill=ST, outline=LT, width=5)
            for j in range(3):
                q = lt * 1.6 + j * 2 * math.pi / 3 + i; L([(a, b), (a + 42 * math.cos(q), b + 42 * math.sin(q))], YEL, 10)
            E(a, b, 13, fill=YEL)
    elif name == 'stars':
        n, on = e.get('n', 6), e.get('on', 4)
        for i in range(n):
            lit = i < on and lt > i * 0.18; blink = lit and int(lt * 5) % 2 == 0
            star(d, x + (i - (n - 1) / 2) * 150 * z, y, 68 * z, ((255, 255, 255) if blink else YEL) if lit else (60, 60, 72))
    elif name == 'siren':
        on = int(lt * 5) % 2
        for j, (a, c) in enumerate(((-130, (230, 40, 50)), (130, (50, 110, 255)))):
            hot = on == j
            if hot:
                for k in range(7):
                    q = math.pi + k * math.pi / 6; L([(a + 110 * math.cos(q), 110 * math.sin(q)), (a + 175 * math.cos(q), 175 * math.sin(q))], c, 12)
            d.pieslice([x + (a - 90) * z, y - 90 * z, x + (a + 90) * z, y + 90 * z], 180, 360, fill=c if hot else tuple(v // 3 for v in c), outline=WH, width=4)
        R(-270, 4, 270, 60, fill=DK, outline=LT, width=5)
    elif name == 'atm':
        sh = 8 * math.sin(lt * 40) if e.get('shake') else 0; x += sh * z
        R(-170, -250, 170, 250, fill=(36, 84, 150), outline=LT, width=8, r=20); R(-120, -200, 120, -60, fill=(12, 24, 36), outline=LT, width=5)
        d.text((x, y - 130 * z), '$', font=F(AB, 110 * z), fill=GRN, anchor='mm')
        for i in range(9): R(-100 + (i % 3) * 46, -35 + (i // 3) * 40, -64 + (i % 3) * 46, -5 + (i // 3) * 40, fill=LT, r=5)
        R(55, -30, 120, -10, fill=BLK, r=3); R(-120, 120, 120, 150, fill=BLK, r=4)
        n = int(lt * 4) % 4; R(-95, 135, 95, 135 + 30 + n * 22, fill=(90, 190, 120), outline=(20, 90, 50), width=4, r=4)
    elif name == 'car':
        c = C(e.get('col', 'r'))
        PG([(-330, 40), (-320, -30), (-190, -55), (-80, -150), (70, -155), (210, -70), (320, -30), (345, 45)], c); R(-335, -10, 345, 72, fill=c, r=26)
        PG([(-155, -58), (-70, -128), (-5, -130), (-5, -58)], (25, 35, 50)); PG([(15, -58), (15, -130), (62, -131), (160, -62)], (25, 35, 50))
        PG([(235, -62), (350, -108), (362, -88), (290, -40)], c); R(-338, 5, -300, 32, fill=YEL, r=8); R(315, 5, 345, 30, fill=(255, 60, 60), r=6)
        for a in (-205, 210):
            E(a, 72, 68, fill=(18, 18, 22), outline=(80, 80, 90), width=4); E(a, 72, 38, fill=LT)
            for k in range(5):
                q = lt * 5 + k * 2 * math.pi / 5; L([(a, 72), (a + 36 * math.cos(q), 72 + 36 * math.sin(q))], DK, 7)
    elif name == 'derby':
        g = ease(lt / 0.5); bx = 130 + 170 * (1 - g); x0 = x
        for side, col in ((-1, 'a'), (1, 'b')):
            ee = dict(col={'a': 'r', 'b': (60, 130, 230)}[col]); draw_icon(d, 'car', x0 + side * bx * 2.0 * z, y + (6 * math.sin(lt * 30) if g > 0.9 else 0), z * 0.62, lt, ee)
        if g > 0.9:
            n = 12; pts = [(x0 + (120 if i % 2 == 0 else 55) * z * math.cos(i * math.pi / n + lt), y - 40 * z + (120 if i % 2 == 0 else 55) * z * math.sin(i * math.pi / n + lt)) for i in range(2 * n)]
            d.polygon(pts, fill=YEL, outline=RED); d.text((x0, y - 40 * z), 'BAM', font=F(AB, 46 * z), fill=RED, anchor='mm')
    elif name == 'cash':
        n = e.get('n', 6); fall = e.get('fly')
        for i in range(n):
            if lt < i * 0.08: continue
            a, b = ((i % 3) - (min(n, 3) - 1) / 2) * 230, (i // 3) * 100 - 50
            if fall and lt > 0.7: u = (lt - 0.7); a += (i - n / 2) * 160 * u; b -= 700 * u * (0.6 + 0.12 * i)
            R(a - 105, b - 44, a + 105, b + 44, fill=(70, 165, 100), outline=(225, 245, 225), width=5, r=8); E(a, b, 28, fill=(225, 245, 225))
            d.text((x + a * z, y + b * z), '$', font=F(AB, 42 * z), fill=(30, 110, 60), anchor='mm')
    elif name == 'wallet':
        if lt > 0.2 and not e.get('empty'):
            for i in range(4): R(-190 + i * 14, -190 + i * 26, 190 - i * 14, 0, fill=(70 + i * 12, 165, 100), outline=(225, 245, 225), width=4, r=8)
        R(-250, -100, 250, 190, fill=(110, 66, 36), outline=(190, 130, 80), width=8, r=34); R(110, 5, 262, 88, fill=(140, 88, 50), outline=(210, 150, 95), width=6, r=22); E(160, 46, 17, fill=YEL)
    elif name == 'bars':
        R(-250, -210, 250, 210, fill=(26, 28, 36), outline=LT, width=12, r=10); E(0, -50, 62, fill=(225, 170, 130)); R(-105, 22, 105, 205, fill=(235, 120, 40), r=40)
        E(-22, -56, 7, fill=BLK); E(22, -56, 7, fill=BLK); L([(-26, -14), (0, -26), (26, -14)], BLK, 6)
        for i in range(6): L([(-200 + i * 80, -205), (-200 + i * 80, 205)], LT, 17)
    elif name == 'field':
        R(-420, -200, 420, 200, fill=(40, 140, 70), outline=WH, width=8, r=6)
        for i in range(1, 12): L([(-420 + i * 70, -200), (-420 + i * 70, 200)], (220, 240, 225), 4)
        g = ease(lt / 2.2); R(-420, -200, -420 + max(20, 840 * g), 200, fill=(245, 250, 255), r=6)
        for i in range(26): E(-400 + (i * 137) % 800 * g, -180 + (i * 89) % 360, 7, fill=(205, 222, 240))
    elif name == 'snow':
        for i in range(70):
            a = (i * 173) % 1080; b = (i * 311 + lt * (160 + (i % 5) * 60)) % 1500; r = 4 + i % 6; a += 24 * math.sin(lt * 2 + i)
            d.ellipse([a - r, 200 + b - r, a + r, 200 + b + r], fill=(235, 242, 250))
    elif name == 'palm':
        for k in range(7): L([(0 + 26 * math.sin(k / 7 * 1.5), 250 - k * 60), (26 * math.sin((k + 1) / 7 * 1.5), 250 - (k + 1) * 60)], (150, 104, 62), 34)
        for q in (-2.9, -2.4, -1.9, -1.2, -0.7, -0.2):
            L([(26, -170), (26 + 130 * math.cos(q), -170 + 130 * math.sin(q)), (26 + 235 * math.cos(q), -120 + 160 * math.sin(q))], (46, 160, 84), 38)
            if e.get('snow'): L([(26 + 60 * math.cos(q), -192 + 62 * math.sin(q)), (26 + 130 * math.cos(q), -192 + 130 * math.sin(q))], WH, 18)
        if e.get('snow'): d.pieslice([x - 320 * z, y + 190 * z, x + 320 * z, y + 330 * z], 180, 360, fill=WH)
    elif name == 'piggy':
        E(0, 0, 170, fill=(240, 140, 165), outline=(170, 70, 100), width=7); R(-120, 120, -65, 215, fill=(240, 140, 165), r=14); R(65, 120, 120, 215, fill=(240, 140, 165), r=14)
        R(125, -38, 215, 45, fill=(225, 115, 145), r=26); E(160, 3, 9, fill=BLK); E(190, 3, 9, fill=BLK); E(85, -60, 13, fill=BLK); PG([(20, -155), (85, -215), (100, -125)], (225, 115, 145)); R(-70, -164, 10, -148, fill=BLK, r=4)
        b = -330 + 170 * ((lt * 1.3) % 1); E(-30, b, 46, fill=YEL, outline=(170, 120, 10), width=6); d.text((x - 30 * z, y + b * z), '$', font=F(AB, 56 * z), fill=(120, 80, 0), anchor='mm')
    elif name == 'menu':
        # settings path drawn as our own plain list (no console artwork copied)
        rows = e['rows']
        for i, (lab, st) in enumerate(rows):
            if lt < i * e.get('step', 0.45): continue
            yy = -60 + i * 130; last = i == len(rows) - 1
            R(-450, yy - 54, 450, yy + 54, fill=(24, 60, 36) if last else (28, 30, 40), outline=GRN if last else (100, 105, 120), width=5, r=18)
            d.text((x - 415 * z, y + yy * z), lab, font=F(AB, fit(d, lab, int(46 * z), 640 * z)), fill=WH, anchor='lm')
            if st: d.text((x + 415 * z, y + yy * z), st, font=F(AB, 46 * z), fill=YEL, anchor='rm')
    elif name == 'keeplose':
        for j, (ttl, items, col) in enumerate((('GONE', e['lose'], RED), ('SAFE', e['keep'], GRN))):
            if lt < j * e.get('gap', 0.5): continue
            a = -470 + j * 480; R(a, -60, a + 460, 60 + len(e['lose']) * 110, fill=(20, 20, 28), outline=col, width=7, r=24)
            d.text((x + (a + 230) * z, y), ttl, font=F(AB, 62 * z), fill=col, anchor='mm')
            for i, it in enumerate(items): d.text((x + (a + 230) * z, y + (105 + i * 105) * z), it, font=F(AB, fit(d, it, int(48 * z), 420 * z)), fill=WH, anchor='mm')
    elif name == 'chain':
        # gold chain with blinking gems (21 Dec 2026)
        n = 21; g = ease(lt / 0.6)
        for i in range(n):
            q = math.pi * (0.06 + 0.88 * i / (n - 1)); a, b = 300 * math.cos(q), -170 + 330 * math.sin(q) * g
            E(a, b, 27, fill=YEL, outline=(150, 105, 10), width=6)
            if int(lt * 6 + i * 1.7) % 3 == 0: star(d, x + a * z, y + b * z, 26 * z, WH)
        PG([(0, 160), (62, 226), (0, 330), (-62, 226)], (120, 220, 250), outline=WH); L([(-62, 226), (62, 226)], WH, 5); L([(0, 160), (0, 330)], WH, 4)
    elif name == 'gifts':
        cols = [(225, 50, 60), (45, 160, 85), (60, 120, 225), (240, 150, 40)]
        for i in range(e.get('n', 8)):
            if lt < i * 0.14: continue
            a, b = -330 + (i % 4) * 220, -120 + (i // 4) * 230; h = 14 * abs(math.sin(lt * 4 + i))
            R(a - 88, b - 60 - h, a + 88, b + 90 - h, fill=cols[i % 4], outline=WH, width=5, r=10); R(a - 14, b - 60 - h, a + 14, b + 90 - h, fill=YEL, r=2)
            R(a - 98, b - 78 - h, a + 98, b - 38 - h, fill=cols[i % 4], outline=WH, width=5, r=8); E(a - 28, b - 98 - h, 24, outline=YEL, width=9); E(a + 28, b - 98 - h, 24, outline=YEL, width=9)
    elif name == 'grill':
        op = 1 + 0.05 * math.sin(lt * 5)
        d.ellipse([x - 380 * z, y - 215 * z * op, x + 380 * z, y + 215 * z * op], fill=(190, 60, 75), outline=(120, 25, 40), width=8)
        d.ellipse([x - 320 * z, y - 150 * z * op, x + 320 * z, y + 150 * z * op], fill=(45, 8, 14))
        for r in (0, 1):
            for i in range(4):
                a = -205 + i * 137; hh = 118 if i in (1, 2) else 98; t0, b0 = (-hh - 4, -4) if r == 0 else (6, hh + 2)
                R(a - 64, t0, a + 64, b0, fill=YEL, outline=(150, 105, 10), width=5, r=20)
                for k in range(3):
                    if int(lt * 7 + i * 2 + k + r) % 3 == 0: star(d, x + (a - 34 + k * 34) * z, y + (t0 + b0) / 2 * z, 22 * z, WH)
                    else: E(a - 34 + k * 34, (t0 + b0) / 2, 11, fill=(190, 235, 250))
    elif name == 'gavel':
        u = (lt * 1.1) % 1; ang = 0.75 - 0.75 * (ease(u / 0.35) if u < 0.5 else 1 - ease((u - 0.5) / 0.5)); ca, sa = math.cos(ang), math.sin(ang)
        T = lambda pts: [(200 + (a - 200) * ca - (b - 60) * sa, 60 + (a - 200) * sa + (b - 60) * ca) for a, b in pts]
        L(T([(270, 60), (-120, 60)]), (150, 95, 50), 40)
        PG(T([(-215, -60), (-65, -60), (-65, 165), (-215, 165)]), (120, 70, 35), outline=(215, 160, 100))
        for q in (-62, 125): PG(T([(-228, q), (-52, q), (-52, q + 42), (-228, q + 42)]), YEL, outline=BLK)
        R(-300, 210, 20, 270, fill=(90, 50, 25), outline=(215, 160, 100), width=6)
        if 0.3 < u < 0.55:
            for q in (-2.7, -2.2, -0.95, -0.45): L([(-135 + 170 * math.cos(q), 170 + 120 * math.sin(q)), (-135 + 245 * math.cos(q), 170 + 180 * math.sin(q))], YEL, 11)
    elif name == 'chute':
        sw = 40 * math.sin(lt * 2.2); c = e.get('cols', [(230, 60, 60), (245, 245, 250)])
        for i in range(6): L([(-300 + i * 120, -90), (sw, 190)], (225, 225, 235), 5)
        for i in range(6): d.pieslice([x - 330 * z, y - 330 * z, x + 330 * z, y + 150 * z], 180 + i * 30, 210 + i * 30, fill=c[i % len(c)], outline=BLK, width=3)
        E(sw, 205, 34, fill=(225, 170, 130)); R(sw - 40, 238, sw + 40, 340, fill=(40, 60, 110), r=18); L([(sw - 20, 335), (sw - 36, 410)], (30, 30, 40), 24); L([(sw + 20, 335), (sw + 36, 410)], (30, 30, 40), 24)
        L([(sw - 30, 255), (sw - 70, 180)], (40, 60, 110), 20); L([(sw + 30, 255), (sw + 70, 180)], (40, 60, 110), 20)
    elif name == 'coinchart':
        # DacityCoin price path (points = our redraw of the published sale values), optional crash
        R(-450, -270, 450, 270, fill=(16, 20, 30), outline=LT, width=6, r=20)
        for i in range(1, 5): L([(-430, -270 + i * 108), (430, -270 + i * 108)], (45, 52, 70), 3)
        pts = [(-410, 130), (-250, 20), (-120, 40), (40, -120), (170, -165)] + ([(250, -160), (300, 235), (410, 235)] if e.get('crash') else [])
        g = ease(lt / e.get('dur', 1.2)) * (len(pts) - 1); k = int(g); f = g - k; path = pts[:k + 1]
        if k < len(pts) - 1: path = path + [(pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f)]
        up = path[:5]; dn = path[5 - 1:] if len(path) > 5 else []
        if len(up) > 1: L(up, GRN, 18)
        if len(dn) > 1: L(dn, RED, 20)
        E(path[-1][0], path[-1][1], 24 + 5 * math.sin(lt * 9), fill=RED if dn else GRN, outline=WH, width=5)
        for (a, b, tx, cc, mn) in e.get('labels', []):
            if g >= mn: d.text((x + a * z, y + b * z), tx, font=F(AB, 50 * z), fill=C(cc), anchor='mm', stroke_width=6, stroke_fill=BLK)
    elif name == 'disguise':
        ph = e.get('phase'); on = (int(lt * 1.25) % 2 == 0) if ph is None else ph
        E(0, 20, 175, fill=(225, 170, 130), outline=(120, 80, 55), width=6); L([(-55, 118), (0, 132), (55, 118)], (120, 60, 50), 12); PG([(0, 20), (22, 78), (-14, 78)], (200, 145, 108))
        hc = (215, 60, 60) if on else (60, 120, 220)
        if on: d.pieslice([x - 190 * z, y - 235 * z, x + 190 * z, y + 95 * z], 180, 360, fill=hc, outline=BLK, width=4); R(-40, -84, 285, -48, fill=hc, outline=BLK, width=4, r=16)
        else: R(-130, -265, 130, -90, fill=hc, outline=BLK, width=4, r=40); R(-265, -112, 265, -70, fill=hc, outline=BLK, width=4, r=20); R(-130, -135, 130, -108, fill=YEL, r=2)
        for a in (-72, 72):
            if on: R(a - 58, -30, a + 58, 38, fill=(20, 20, 26), outline=LT, width=5, r=16)
            else: E(a, 6, 50, fill=(70, 140, 90), outline=YEL, width=9)
        L([(-16, 0), (16, 0)], LT if on else YEL, 10)
    elif name == 'phone':
        ring = e.get('ring'); sh = 12 * math.sin(lt * 45) if ring and (lt % 1) < 0.6 else 0; x += sh * z
        R(-165, -300, 165, 300, fill=(22, 24, 32), outline=LT, width=9, r=44); R(-138, -262, 138, 262, fill=(20, 70, 50) if ring else (30, 34, 48), r=26)
        E(0, -120, 74, fill=(90, 100, 125)); E(0, -140, 28, fill=LT); d.pieslice([x - 48 * z, y - 112 * z, x + 48 * z, y - 30 * z], 180, 360, fill=LT)
        d.text((x, y + 5 * z), e.get('who', 'RAUL'), font=F(AB, 66 * z), fill=WH, anchor='mm')
        d.text((x, y + 75 * z), 'CALLING' if ring else e.get('msg', 'NO CALLS'), font=F(AB, 40 * z), fill=GRN if ring else RED, anchor='mm')
        for a, c in ((-68, RED), (68, GRN)): E(a, 175, 44, fill=c if ring else (70, 74, 88))
        if ring:
            for k in (1, 2):
                for s0, s1 in ((-40, 40), (140, 220)): d.arc([x - (190 + 50 * k) * z, y - (190 + 50 * k) * z, x + (190 + 50 * k) * z, y + (190 + 50 * k) * z], s0, s1, fill=GRN, width=10)
    elif name == 'poof':
        at = e.get('at', 1.3)
        if lt < at: draw_icon(d, 'car', x, y, z, lt, e)
        else:
            u = clamp((lt - at) / 0.5)
            if u < 0.6: E(0, 0, 190 * (1 - u), fill=(235, 238, 245))
            for i in range(11):
                q = i * 2 * math.pi / 11; rr = (60 + 230 * ease(u)); E(1.25 * rr * math.cos(q), 0.55 * rr * math.sin(q), 74 * (1 - 0.75 * u), fill=(215, 220, 230))
            if u >= 0.6:
                for i in range(14):
                    if i % 2 == 0: L([(-340 + i * 50, 145), (-300 + i * 50, 145)], GRY, 8)
                d.text((x, y), 'GONE', font=F(AB, 150 * z), fill=RED, anchor='mm', stroke_width=8, stroke_fill=BLK)

def draw_el(d, e, lt):
    ty = e['type']; dl = e.get('delay', 0); lt = lt - dl
    if lt < 0: return
    y = e.get('y', 500)
    if ty == 'text':
        font = I6 if e.get('font') == 'i' else AB
        size = fit(d, e['s'], e.get('size', 90), font=font)
        s2 = back(lt / 0.32) if e.get('pop', True) else 1
        text_c(d, (W // 2, y), e['s'], F(font, size * s2), C(e.get('col', 'w')), e.get('sw', 5 if font == I6 else 11))
    elif ty == 'counter':
        g = ease(lt / e.get('dur', 1.6)); v = e.get('frm', 0) + (e['to'] - e.get('frm', 0)) * g
        s = e.get('pre', '') + fmtv(v, e.get('fmt', 'int')) + e.get('suf', '')
        full = e.get('pre', '') + fmtv(e['to'], e.get('fmt', 'int')) + e.get('suf', '')
        size = fit(d, full, e.get('size', 120))
        wob = 1 + 0.06 * math.sin(lt * 22) * (1 - g) if g < 1 else back((lt - e.get('dur', 1.6)) / 0.3) * 0 + 1
        text_c(d, (W // 2, y), s, F(AB, size * back(lt / 0.3) * wob), C(e.get('col', 'y') if g < 1 else e.get('endcol', e.get('col', 'y'))), 12)
    elif ty == 'bars':
        vmax = e['vmax']
        for j, (name, v, col, lab) in enumerate(e['items']):
            t0 = j * e.get('gap', 0.7); g = ease((lt - t0) / 0.8); yy = y + j * 140
            if lt < t0: continue
            d.rounded_rectangle([90, yy, W - 90, yy + 100], 24, fill=(0, 0, 0))
            d.rounded_rectangle([90, yy, 90 + max(48, (W - 180) * v / vmax * g), yy + 100], 24, fill=C(col))
            d.text((120, yy + 50), name, font=F(AB, 40), fill=WH, anchor='lm', stroke_width=5, stroke_fill=BLK)
            d.text((W - 120, yy + 50), lab, font=F(AB, 46), fill=WH, anchor='rm', stroke_width=6, stroke_fill=BLK)
    elif ty == 'stamp':
        s2 = back(lt / 0.35)
        st = Image.new('RGBA', (880, 300), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([10, 10, 870, 290], 30, outline=WH + (255,), width=10, fill=C(e.get('col', 'r')) + (235,))
        sd.text((440, 105), e['l1'], font=F(AB, fit(sd, e['l1'], 56, 800)), fill=WH, anchor='mm')
        sd.text((440, 200), e['l2'], font=F(AB, fit(sd, e['l2'], 84, 800)), fill=YEL, anchor='mm', stroke_width=4, stroke_fill=BLK)
        st = st.rotate(e.get('ang', -7), expand=True, resample=Image.BICUBIC)
        if s2 > 0.05:
            st = st.resize((int(st.width * s2), int(st.height * s2)))
            d._image.paste(st, (W // 2 - st.width // 2, y - st.height // 2), st)
    elif ty == 'chips':
        f = F(AB, e.get('size', 46)); rows, row, wsum = [], [], 0
        for it in e['items']:
            w = d.textlength(it, font=f) + 56
            if row and wsum + w + 20 > 960: rows.append(row); row, wsum = [], 0
            row.append((it, w)); wsum += w + 20
        rows.append(row); k = 0
        for ri, row in enumerate(rows):
            tw = sum(w for _, w in row) + 20 * (len(row) - 1); x = W / 2 - tw / 2
            for it, w in row:
                tt = lt - k * e.get('step', 0.35); k += 1
                if tt >= 0:
                    s2 = back(tt / 0.3); yy = y + ri * 100; cx = x + w / 2
                    hw, hh = w / 2 * s2, 40 * s2
                    d.rounded_rectangle([cx - hw, yy - hh, cx + hw, yy + hh], int(30 * s2) or 1, fill=C(e.get('bg', 'a')), outline=WH, width=3)
                    d.text((cx, yy), it, font=F(AB, e.get('size', 46) * s2), fill=WH, anchor='mm')
                x += w + 20
    elif ty == 'formula':
        # stacked Real Cost maths: QTY x RATE = COST, one row each, labels on the left
        rows = [(e.get('ql', 'QUANTITY'), e['q']), (e.get('rl', 'x RATE'), e['r']), (e.get('cl', '= COST'), e['c'])]
        for j, (lab, val) in enumerate(rows):
            tt = lt - j * e.get('step', 0.6)
            if tt < 0: continue
            yy = y + j * 150; s2 = back(tt / 0.3); last = j == 2
            d.rounded_rectangle([70, yy - 62, W - 70, yy + 62], 26, fill=(60, 40, 10) if last else (16, 16, 22), outline=YEL if last else (110, 110, 130), width=5)
            d.text((110, yy), lab, font=F(I6, 40), fill=GRY, anchor='lm')
            d.text((W - 110, yy), val, font=F(AB, fit(d, val, 84 * s2, 640)), fill=YEL if last else WH, anchor='rm', stroke_width=5, stroke_fill=BLK)
    elif ty == 'plan':
        # a floor-plan rectangle drawn to scale, walls grow in, dimension strings outside
        g = ease(lt / 0.9); wf, hf = e['wft'], e['hft']; sc_ = e.get('px', 50)
        pw, ph = wf * sc_, hf * sc_; x0, y0 = W / 2 - pw / 2, y
        d.rectangle([x0, y0, x0 + pw * g, y0 + ph * g], fill=(30, 60, 105), outline=WH, width=12)
        if g > 0.95:
            d.line([x0, y0 - 40, x0 + pw, y0 - 40], fill=YEL, width=4); d.text((W / 2, y0 - 70), f"{wf} FT", font=F(AB, 48), fill=YEL, anchor='mm', stroke_width=5, stroke_fill=BLK)
            d.line([x0 + pw + 40, y0, x0 + pw + 40, y0 + ph], fill=YEL, width=4)
            d.text((x0 + pw + 60, y0 + ph / 2), f"{hf} FT", font=F(AB, 48), fill=YEL, anchor='lm', stroke_width=5, stroke_fill=BLK)
            if e.get('label'): text_c(d, (W / 2, y0 + ph / 2), e['label'], F(AB, fit(d, e['label'], 70, pw - 40)), WH, 8)
    elif ty == 'receipt':
        # itemised bill: rows appear one by one, total underlined
        rows = e['rows']; x0, x1 = 130, W - 130
        top = y - 40; bot = y + len(rows) * 92 + 140
        if lt >= 0: d.rounded_rectangle([x0 - 30, top, x1 + 30, bot], 18, fill=(245, 242, 232), outline=(30, 30, 30), width=4)
        d.text((W / 2, top + 36), e.get('title', 'RECEIPT'), font=F(AB, 40), fill=(40, 40, 40), anchor='mm')
        for j, (lab, val) in enumerate(rows):
            if lt < j * e.get('step', 0.35): continue
            yy = y + 40 + j * 92
            d.text((x0, yy), lab, font=F(I6, 40), fill=(40, 40, 40), anchor='lm'); d.text((x1, yy), val, font=F(AB, 46), fill=(20, 20, 20), anchor='rm')
        if lt >= len(rows) * e.get('step', 0.35):
            yy = y + 40 + len(rows) * 92; d.line([x0, yy - 30, x1, yy - 30], fill=(40, 40, 40), width=4)
            d.text((x0, yy + 20), e.get('tl', 'TOTAL'), font=F(AB, 48), fill=(200, 30, 30), anchor='lm'); d.text((x1, yy + 20), e['total'], font=F(AB, 60), fill=(200, 30, 30), anchor='rm')
    elif ty == 'icon':
        # OUR OWN DRAWINGS: simple animated pictures of the one object the reel is about (17 Dec 2026)
        draw_icon(d, e['name'], e.get('x', W // 2), y, e.get('s', 1.0) * max(0.2, back(lt / 0.35)), lt, e)
    elif ty == 'strike':
        size = fit(d, e['s'], e.get('size', 96)); f = F(AB, size * back(lt / 0.3))
        col = C(e.get('col', 'w')); sl = lt - e.get('at', 0.6)
        text_c(d, (W // 2, y), e['s'], f, col if sl < 0 else GRY, 11)
        if sl >= 0:
            tw = d.textlength(e['s'], font=F(AB, size)); g = ease(sl / 0.25)
            d.line([W / 2 - tw / 2 - 10, y, W / 2 - tw / 2 - 10 + (tw + 20) * g, y], fill=RED, width=16)

def overlay(d, t):
    seg = [s for s in SEGS if s['t0'] <= t][-1]; k = seg['key']; lt = t - seg['t0']
    lens(d, 92, 120, 36, 8); d.text((146, 120), 'GTA6 UNCOVERED', font=F(AB, 32), fill=WH, anchor='lm', stroke_width=4, stroke_fill=BLK)
    if TAG:
        tw = d.textlength(TAG, font=F(AB, 34)) + 40
        d.rounded_rectangle([W - 60 - tw, 92, W - 60, 148], 14, fill=(210, 140, 20)); d.text((W - 60 - tw / 2, 120), TAG, font=F(AB, 34), fill=WH, anchor='mm')
    for e in CARDS.get(k, []): draw_el(d, e, lt)
    words, act, wt = chunk_at(t)
    if words:
        f = F(AB, 78); sp = d.textlength(' ', font=f)
        widths = [d.textlength(w.upper(), font=f) for w in words]
        tot = sum(widths) + sp * (len(words) - 1); scl = min(1, 1000 / tot)
        x = W / 2 - tot * scl / 2
        for j, w in enumerate(words):
            pop = 1.0 + (0.12 * (1 - clamp(wt / 0.12)) if j == act else 0)
            d.text((x + widths[j] * scl / 2, CAP_Y), w.upper(), font=F(AB, 78 * pop * scl), fill=YEL if j == act else WH, anchor='mm', stroke_width=10, stroke_fill=BLK)
            x += (widths[j] + sp) * scl
    cur = [c for c in CUTS if c['a'] <= t][-1]
    foot = 'Unofficial fan channel · our own graphics' if cur['file'].startswith('@') else 'Official Rockstar trailer footage · Unofficial fan channel'
    d.text((W // 2, 1600), foot, font=F(I4, 28), fill=(220, 220, 225), anchor='mm', stroke_width=3, stroke_fill=BLK)
    if SOURCE: d.text((W // 2, 1645), 'Source: ' + SOURCE, font=F(I4, fit(d, 'Source: ' + SOURCE, 26, 1010, I4)), fill=(200, 200, 205), anchor='mm', stroke_width=3, stroke_fill=BLK)

def frame_from(src, t, cut, lt):
    z = 1.0 + 0.06 * (lt / max(0.1, cut['b'] - cut['a'])) + 0.05 * (1 - ease(lt / 0.25))
    cw, ch = int(W / z * 1.1), int(H / z * 1.045)
    cx, cy = src.width // 2 + int(12 * math.sin(t * 0.9)), src.height // 2
    sh = 0
    for im in IMPACTS:
        if 0 <= t - im < 0.35: sh = 22 * (1 - (t - im) / 0.35)
    cx += int(sh * math.sin(t * 90)); cy += int(sh * math.cos(t * 77))
    fr = src.crop((cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2)).resize((W, H), Image.BILINEAR)
    fr.paste(BLACK.crop((0, 0, W, 900)), (0, 0), TOPG); fr.paste(BLACK.crop((0, 0, W, 760)), (0, H - 760), BOTG)
    return fr

def render():
    tmp = OUT + '/video.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    n = int(TOTAL * FPS); ci = -1; frames = None
    for i in range(n):
        t = i / FPS
        c = max(j for j, c in enumerate(CUTS) if c['a'] <= t)
        if c != ci: frames = load_shot(CUTS[c]); ci = c
        cut = CUTS[c]; lt = t - cut['a']; src = frames[min(len(frames) - 1, int(lt * FPS))]
        fr = frame_from(src, t, cut, lt)
        fl = 0.55 * (1 - clamp(lt / 0.12)) if c > 0 else 0
        for im in IMPACTS:
            if 0 <= t - im < 0.15: fl = max(fl, 0.7 * (1 - (t - im) / 0.15))
        if fl > 0: fr = Image.blend(fr, Image.new('RGB', (W, H), WH), fl)
        overlay(ImageDraw.Draw(fr), t); p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() != 0: sys.exit('video failed')

SR = 44100
def build_audio():
    N = int(TOTAL * SR) + SR
    voice = np.zeros(N); sfx = np.zeros(N); music = np.zeros((N, 2)); rng = np.random.default_rng(SEED)
    for s in SEGS:
        v, sr = sf.read(f"{OUT}/vo_{s['key']}.wav")
        if v.ndim > 1: v = v.mean(1)
        idx = np.round(np.arange(0, len(v), sr / SR)).astype(int); idx = idx[idx < len(v)]; v = v[idx]
        i = int(s['t0'] * SR); voice[i:i + len(v)] += v[:N - i]
    def put(buf, sig, t0, g=1.0):
        i = int(t0 * SR)
        if 0 <= i < len(buf): n = min(len(sig), len(buf) - i); buf[i:i + n] += sig[:n] * g
    def env(n, a, dd):
        tt = np.arange(n) / SR; return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-tt / dd)
    def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
    def whoosh(L=0.45):
        n = int(L * SR); tt = np.arange(n) / SR; w = lp(rng.standard_normal(n), 4)
        return w * np.sin(np.pi * tt / L) ** 2 * 0.6
    def boom():
        n = int(1.2 * SR); tt = np.arange(n) / SR; f = 38 + 90 * np.exp(-tt * 9)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.45) + lp(rng.standard_normal(n), 30) * env(n, 0.001, 0.08) * 0.6)
    def riser(L):
        n = int(L * SR); tt = np.arange(n) / SR; f = 200 + 1800 * (tt / L) ** 2
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + lp(rng.standard_normal(n), 3) * 0.3) * (tt / L) ** 2
    def tick():
        n = int(0.03 * SR); return rng.standard_normal(n) * env(n, 0.0005, 0.004) * 0.8
    def pop():
        n = int(0.09 * SR); tt = np.arange(n) / SR; f = 900 + 700 * np.exp(-tt * 40)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.025)
    for c in CUTS[1:]: put(sfx, whoosh(), c['a'] - 0.22, 0.28)
    for im in IMPACTS: put(sfx, boom(), im, 0.9)
    if DROP: put(sfx, riser(1.2), SEG[DROP]['t0'] - 1.2, 0.5)
    for k_, off, dur in TICKS:
        t0 = SEG[k_]['t0'] + off; tt = 0.0
        while tt < dur: put(sfx, tick(), t0 + tt, 0.35); tt += 0.045 + 0.12 * (tt / dur) ** 2
    # pop for every chip / bar / stamp / text reveal
    for k_, els in CARDS.items():
        for e in els:
            base = SEG[k_]['t0'] + e.get('delay', 0)
            if e['type'] == 'chips':
                for j in range(len(e['items'])): put(sfx, pop(), base + j * e.get('step', 0.35), 0.35)
            elif e['type'] == 'bars':
                for j in range(len(e['items'])): put(sfx, pop(), base + j * e.get('gap', 0.7), 0.35)
            elif e['type'] == 'strike':
                put(sfx, whoosh(0.2), base + e.get('at', 0.6), 0.5)
            elif e['type'] in ('text', 'stamp') and e.get('delay', 0) > 0:
                put(sfx, pop(), base, 0.3)
    BEAT = 0.5; BAR = 4 * BEAT
    def saw(f, n): tt = np.arange(n) / SR; return 2 * ((tt * f) % 1) - 1
    def note(m): return 440 * 2 ** ((m - 69) / 12)
    prog = getattr(sc, 'PROG', 0)
    CH = [[[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 56, 59]], [[50, 53, 57], [46, 50, 53], [48, 52, 55], [45, 49, 52]], [[52, 55, 59], [48, 52, 55], [50, 54, 57], [47, 51, 54]]][prog % 3]
    RT = [c[0] - 24 for c in CH]
    def addm(sig, t0, g, pan=0.0):
        i = int(t0 * SR)
        if i >= N or i < 0: return
        n = min(len(sig), N - i)
        music[i:i + n, 0] += sig[:n] * g * (1 - max(pan, 0)); music[i:i + n, 1] += sig[:n] * g * (1 + min(pan, 0))
    def kick():
        n = int(0.4 * SR); tt = np.arange(n) / SR; f = 46 + 120 * np.exp(-tt * 32)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.16)
    def snare():
        n = int(0.4 * SR); s_ = rng.standard_normal(n) * env(n, 0.001, 0.11)
        return lp(s_, 3) * 0.6 + np.sin(2 * np.pi * 185 * np.arange(n) / SR) * env(n, 0.001, 0.05) * 0.4
    def hat():
        n = int(0.035 * SR); s_ = rng.standard_normal(n); return (s_ - lp(s_, 4)) * env(n, 0.001, 0.01) * 0.3
    gap0, gap1 = (SEG[DROP]['t0'] - 0.2, SEG[DROP]['t1']) if DROP else (-1, -1)
    b, tb = 0, 0.0
    while tb < TOTAL:
        ch, rt = CH[b % 4], RT[b % 4]; n = int(BAR * SR)
        pad = sum(lp(saw(note(m), n) + saw(note(m) * 1.007, n), 50) for m in ch) / 6
        addm(pad * np.minimum(1, np.arange(n) / (0.2 * SR)), tb, 0.3)
        for q in range(16):
            tq = tb + q * BEAT / 4
            if gap0 <= tq < gap1: continue
            if q % 4 == 0: addm(kick(), tq, 0.95)
            if q in (4, 12): addm(snare(), tq, 0.55)
            addm(hat(), tq, 0.9, 0.3 if q % 2 else -0.3)
            if q % 2 == 0:
                m = rt + (12 if (q // 2) % 2 else 0); bn = int(BEAT / 2 * 0.9 * SR)
                addm(lp(saw(note(m), bn), 14) * env(bn, 0.003, 0.11), tq, 0.42)
            arp = ch[q % 3] + 24; an = int(BEAT / 4 * SR)
            addm(np.sign(np.sin(2 * np.pi * note(arp) * np.arange(an) / SR)) * env(an, 0.002, 0.05), tq, 0.045, 0.5 if q % 2 else -0.5)
        b += 1; tb += BAR
    e = np.convolve(np.abs(voice), np.ones(int(0.1 * SR)) / int(0.1 * SR), 'same')
    duck = 1 - 0.7 * np.clip(e / (e.max() * 0.25), 0, 1); music *= duck[:, None]
    mixd = (music * 0.55 + (voice * 1.7 + sfx)[:, None])[: int(TOTAL * SR)]
    fo = int(0.04 * SR); mixd[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mixd = np.tanh(mixd * 0.9); mixd *= 0.95 / np.abs(mixd).max()
    sf.write(OUT + '/mix.wav', mixd, SR)

if MODE == 'preview':
    ts = [s['t0'] + min(1.9, s['vo'] * 0.85) for s in SEGS]
    ims = []
    for tt in ts:
        c = max(j for j, c in enumerate(CUTS) if c['a'] <= tt); fr = load_shot(CUTS[c]); lt = tt - CUTS[c]['a']
        im = frame_from(fr[min(len(fr) - 1, int(lt * FPS))], tt, CUTS[c], lt)
        overlay(ImageDraw.Draw(im), tt); ims.append(im.resize((360, 640)))
    cs = Image.new('RGB', (360 * len(ims), 640)); [cs.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]; cs.save(OUT + '/contact.jpg', quality=85)
    tr = sum(c['b'] - c['a'] for c in CUTS if not c['file'].startswith('@'))
    print('total', round(TOTAL, 2), 'cuts', len(CUTS), 'trailer share', f"{tr / TOTAL:.0%}")
elif MODE == 'full':
    build_audio(); render()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUT + '/video.tmp.mp4', '-i', OUT + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest', OUT + '/final.tmp.mp4'], check=True)
    os.replace(OUT + '/final.tmp.mp4', OUT + '/' + sc.NAME + '.mp4'); print('done', sc.NAME, round(TOTAL, 2))
