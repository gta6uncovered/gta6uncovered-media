"""Hidden Build engine: one AI still (or several) -> 9:16 Short with voice, slow camera moves, word-by-word captions, cost card.
Usage: python3 hb.py scripts/<ep>.py   (script defines IMAGES, BEATS, TITLE, SOURCE, SERIES)
Each BEAT: dict(text=voice line, img=index, frm=(cx,cy,zoom) start, to=(cx,cy,zoom) end, card=optional dict)
cx,cy in 0..1 of the image; zoom 1 = fit width.
"""
import sys, os, json, math, re, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FONT = os.path.join(ROOT, '..', 'tools', 'fonts', 'ab.ttf')
W, H, FPS = 1080, 1920, 30
spec = importlib.util.spec_from_file_location('ep', sys.argv[1]); ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
NAME = os.path.splitext(os.path.basename(sys.argv[1]))[0]
OUT = os.path.join(ROOT, 'out', NAME); os.makedirs(OUT, exist_ok=True)
# ---- voice (Kokoro, local, free) ----
from kokoro_onnx import Kokoro
KK = os.environ.get('KK', '/tmp/kk')
k = Kokoro(KK + '/kokoro-v1.0.onnx', KK + '/voices-v1.0.bin')
VOICE = getattr(ep, 'VOICE', 'bm_george'); SPEED = getattr(ep, 'SPEED', 1.05)
PAD = 0.18; t = 0.0; segs = []; audio = []
for b in ep.BEATS:
    a, sr = k.create(b['text'], voice=VOICE, speed=SPEED, lang='en-us')
    d = len(a) / sr
    toks = b.get('cap', b['text']).split(); wts = [max(1, len(re.sub(r'[^A-Za-z0-9]', '', x))) + 1.2 for x in toks]; tot = sum(wts); c = t; words = []
    for x, wv in zip(toks, wts):
        dd = d * wv / tot; words.append((x, c, c + dd)); c += dd
    segs.append(dict(b=b, t0=t, t1=t + d + PAD, words=words))
    audio.append(a); audio.append(np.zeros(int(PAD * sr), dtype=a.dtype)); t += d + PAD
TOTAL = t + 0.6
vo = np.concatenate(audio + [np.zeros(int(0.6 * sr), dtype=audio[0].dtype)]); sf.write(OUT + '/vo.wav', vo, sr)
# ---- images ----
imgs = [Image.open(os.path.join(ROOT, p)).convert('RGB') for p in ep.IMAGES]
big = ImageFont.truetype(FONT, 88); mid = ImageFont.truetype(FONT, 60); sml = ImageFont.truetype(FONT, 30)
def ease(x): x = max(0, min(1, x)); return 0.5 - 0.5 * math.cos(math.pi * x)
def view(img, cx, cy, z):
    iw, ih = img.size; cw = iw / z; ch = cw * H / W
    if ch > ih: ch = ih; cw = ch * W / H
    cx = min(max(cx * iw, cw / 2), iw - cw / 2); cy = min(max(cy * ih, ch / 2), ih - ch / 2)
    return img.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BILINEAR)
def text_c(d, s, y, f, col, stroke=10):
    tw = d.textlength(s, font=f); d.text(((W - tw) / 2, y), s, font=f, fill=col, stroke_width=stroke, stroke_fill='black')
def card(d, c, p):
    # cost/fact card: lines of (label, value); slides in
    if p <= 0: return
    a = ease(min(1, p * 3)); y0 = int(c.get('y', 1180) + (1 - a) * 80)
    rows = c['rows']; h = 40 + 92 * len(rows)
    d.rounded_rectangle((70, y0, W - 70, y0 + h), radius=28, fill=(14, 18, 26), outline=(255, 205, 60), width=5)
    for i, (lab, val) in enumerate(rows):
        yy = y0 + 28 + i * 92
        d.text((110, yy + 8), lab, font=ImageFont.truetype(FONT, 44), fill=(220, 225, 235))
        vw = d.textlength(val, font=ImageFont.truetype(FONT, 56)); hl = i == len(rows) - 1 and c.get('total', True)
        d.text((W - 110 - vw, yy), val, font=ImageFont.truetype(FONT, 56), fill=(255, 205, 60) if hl else 'white')
    if c.get('note'): d.text((110, y0 + h + 12), c['note'], font=sml, fill='white', stroke_width=4, stroke_fill='black')
proc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                         '-i', OUT + '/vo.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                         '-shortest', os.path.join(ROOT, 'out', NAME + '.mp4')], stdin=subprocess.PIPE)
N = int(TOTAL * FPS); sheet = []
for i in range(N):
    tt = i / FPS
    s = next((x for x in segs if x['t0'] <= tt < x['t1']), segs[-1]); b = s['b']
    p = ease((tt - s['t0']) / max(0.01, s['t1'] - s['t0']))
    f0, f1 = b['frm'], b.get('to', b['frm'])
    fr = view(imgs[b.get('img', 0)], *[f0[j] + (f1[j] - f0[j]) * p for j in range(3)])
    d = ImageDraw.Draw(fr)
    # brand + series tag
    d.rounded_rectangle((40, 50, 40 + d.textlength('HIDDEN BUILD', font=sml) + 40, 106), radius=14, fill=(14, 18, 26))
    d.text((60, 60), 'HIDDEN BUILD', font=sml, fill=(255, 205, 60))
    tag = ep.SERIES; tw = d.textlength(tag, font=sml)
    d.rounded_rectangle((W - 80 - tw, 50, W - 40, 106), radius=14, fill=(255, 205, 60)); d.text((W - 60 - tw, 60), tag, font=sml, fill=(14, 18, 26))
    # headline (persistent title words of this beat)
    if b.get('head'):
        for j, line in enumerate(b['head']): text_c(d, line, 170 + j * 100, big, (255, 205, 60) if j % 2 else 'white')
    # word-by-word captions: 3-word pages
    ws = [w for w in s['words']]; pages = [ws[x:x + 3] for x in range(0, len(ws), 3)]
    pg = next((pg for pg in pages if pg[0][1] <= tt < pg[-1][2] + 0.05), None)
    if pg:
        line = ' '.join(w[0].upper().strip(',.') for w in pg if w[1] <= tt) or ''
        cur = next((w for w in pg if w[1] <= tt < w[2]), None)
        x = W / 2 - d.textlength(' '.join(w[0].upper().strip(',.') for w in pg), font=mid) / 2; y = 1560
        for w in pg:
            if w[1] > tt: break
            ww = w[0].upper().strip(',.'); col = (255, 205, 60) if cur and w == cur else 'white'
            d.text((x, y), ww, font=mid, fill=col, stroke_width=9, stroke_fill='black'); x += d.textlength(ww + ' ', font=mid)
    if b.get('card'): card(d, b['card'], (tt - s['t0']) / max(0.01, s['t1'] - s['t0']))
    sf_ = ImageFont.truetype(FONT, 24); words_ = ep.SOURCE.split(); lines_ = ['']
    for w_ in words_:
        if d.textlength(lines_[-1] + ' ' + w_, font=sf_) > W - 120: lines_.append(w_)
        else: lines_[-1] = (lines_[-1] + ' ' + w_).strip()
    for j_, l_ in enumerate(lines_): d.text((60, H - 60 - 32 * (len(lines_) - j_)), l_, font=sf_, fill='white', stroke_width=3, stroke_fill='black')
    proc.stdin.write(fr.tobytes())
    if i in (int(N * 0.1), int(N * 0.4), int(N * 0.7), N - 5): sheet.append(fr.resize((270, 480)))
proc.stdin.close(); proc.wait()
cs = Image.new('RGB', (270 * len(sheet), 480)); [cs.paste(im, (270 * j, 0)) for j, im in enumerate(sheet)]
cs.save(os.path.join(ROOT, 'out', NAME + '_sheet.png')); print('done', NAME, round(TOTAL, 1), 's')
