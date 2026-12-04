"""Ball-head 3D-ish cartoon kit for Hidden Build b### Shorts (code-drawn, free, no AI images).
Fake 3D = radial-shaded spheres/beans + soft shadows. All scenes are drawn on a 1440x2560 canvas so hb.py can pan/zoom.
Used by hiddenbuild/engine/scenes_b###.py files."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CW, CH = 1440, 2560
INK = (35, 30, 35)


def shaded(w, h, base, light=(0.33, 0.28), floor=0.5, gloss=True):
    """Ellipse with soft light falloff + rim darkening + a small specular dot -> reads as a 3D ball."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (x - w / 2) / (w / 2), (y - h / 2) / (h / 2)
    r2 = nx * nx + ny * ny
    inside = r2 <= 1
    dist = np.hypot(x / w - light[0], y / h - light[1])
    k = np.clip(1.22 - dist * 1.05, floor, 1.25) * (1 - 0.25 * np.clip(r2, 0, 1) ** 3)
    rgb = np.clip(np.array(base, np.float32)[None, None, :] * k[..., None], 0, 255)
    if gloss:
        g = np.exp(-(((x / w - light[0] + 0.05) ** 2 + (y / h - light[1] + 0.05) ** 2) / 0.004))
        rgb = np.clip(rgb + g[..., None] * 90, 0, 255)
    a = (inside * 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([rgb.astype(np.uint8), a]), 'RGBA')
    return im


def shadow(img, cx, cy, w, h, alpha=110):
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=alpha)
    img.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(18)))


def limb(d, a, b, w=26, col=INK):
    d.line([a, b], fill=col, width=w)
    for p in (a, b):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=col)


def worker(img, cx, base_y, s=1.0, mood='happy', arm_l=(-1.0, 0.2), arm_r=(1.0, 0.4), vest=(255, 120, 20),
           hat=(255, 210, 30), skin=(250, 200, 160), sweat=False, look=(0, 0), holds=None):
    """Ball-head site worker. base_y = feet line. arm_* = direction (dx, dy) of each hand from the shoulder."""
    d = ImageDraw.Draw(img)
    shadow(img, cx, base_y + 8 * s, 260 * s, 46 * s)
    d = ImageDraw.Draw(img)
    # legs
    hip = base_y - 120 * s
    limb(d, (cx - 40 * s, hip), (cx - 55 * s, base_y), int(30 * s))
    limb(d, (cx + 40 * s, hip), (cx + 55 * s, base_y), int(30 * s))
    d.ellipse([cx - 100 * s, base_y - 22 * s, cx - 25 * s, base_y + 14 * s], fill=(60, 45, 35))
    d.ellipse([cx + 25 * s, base_y - 22 * s, cx + 100 * s, base_y + 14 * s], fill=(60, 45, 35))
    # body (bean) + vest stripe
    bw, bh = int(250 * s), int(330 * s)
    body = shaded(bw, bh, vest)
    by = int(base_y - 100 * s - bh)
    img.paste(body, (int(cx - bw / 2), by), body)
    d = ImageDraw.Draw(img)
    d.rectangle([cx - bw / 2 + 18 * s, by + bh * 0.52, cx + bw / 2 - 18 * s, by + bh * 0.52 + 22 * s], fill=(235, 240, 230))
    # arms
    sh_y = by + 95 * s
    for side, (dx, dy) in ((-1, arm_l), (1, arm_r)):
        sx = cx + side * (bw / 2 - 20 * s)
        hx, hy = sx + dx * 150 * s, sh_y + dy * 150 * s
        limb(d, (sx, sh_y), (hx, hy), int(26 * s))
        d.ellipse([hx - 24 * s, hy - 24 * s, hx + 24 * s, hy + 24 * s], fill=skin, outline=INK, width=int(4 * s))
    # head
    hs = int(300 * s)
    head = shaded(hs, hs, skin, floor=0.78)
    hy0 = int(by - hs * 0.86)
    img.paste(head, (int(cx - hs / 2), hy0), head)
    d = ImageDraw.Draw(img)
    # hard hat (half dome + brim)
    hat_im = shaded(int(hs * 0.96), int(hs * 0.7), hat).crop((0, 0, int(hs * 0.96), int(hs * 0.36)))
    img.paste(hat_im, (int(cx - hs * 0.48), int(hy0 - hs * 0.06)), hat_im)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - hs * 0.6, hy0 + hs * 0.27, cx + hs * 0.6, hy0 + hs * 0.33], radius=int(10 * s), fill=tuple(int(c * 0.85) for c in hat))
    # face
    ey = hy0 + hs * 0.5
    big = mood in ('shock', 'worried')
    for ex in (cx - hs * 0.16, cx + hs * 0.16):
        rw, rh = (34 * s, 46 * s) if big else (28 * s, 36 * s)
        d.ellipse([ex - rw, ey - rh, ex + rw, ey + rh], fill='white', outline=INK, width=int(4 * s))
        px, py = ex + look[0] * 10 * s, ey + 6 * s + look[1] * 10 * s
        pr = 13 * s if big else 15 * s
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=INK)
        d.ellipse([px - pr * 0.3 - 4 * s, py - pr * 0.6, px - pr * 0.3 + 4 * s, py - pr * 0.6 + 8 * s], fill='white')
    if mood in ('worried', 'shock'):
        for ex, sg in ((cx - hs * 0.16, 1), (cx + hs * 0.16, -1)):
            d.line([ex - 34 * s, ey - 62 * s + sg * 10 * s, ex + 34 * s, ey - 62 * s - sg * 10 * s], fill=INK, width=int(9 * s))
    my = hy0 + hs * 0.76
    if mood == 'happy':
        d.chord([cx - 62 * s, my - 40 * s, cx + 62 * s, my + 40 * s], 0, 180, fill=(120, 30, 40), outline=INK, width=int(5 * s))
    elif mood == 'smug':
        d.arc([cx - 50 * s, my - 34 * s, cx + 60 * s, my + 20 * s], 20, 150, fill=INK, width=int(8 * s))
    elif mood == 'shock':
        d.ellipse([cx - 26 * s, my - 28 * s, cx + 26 * s, my + 34 * s], fill=(110, 25, 35), outline=INK, width=int(5 * s))
    else:
        d.arc([cx - 50 * s, my - 6 * s, cx + 50 * s, my + 50 * s], 200, 340, fill=INK, width=int(8 * s))
    d.ellipse([cx - hs * 0.42, my - 40 * s, cx - hs * 0.28, my - 14 * s], fill=(255, 150, 140))
    d.ellipse([cx + hs * 0.28, my - 40 * s, cx + hs * 0.42, my - 14 * s], fill=(255, 150, 140))
    if sweat:
        for (sx, sy) in ((cx + hs * 0.45, hy0 + hs * 0.35), (cx - hs * 0.5, hy0 + hs * 0.5), (cx + hs * 0.52, hy0 + hs * 0.62)):
            d.polygon([(sx, sy - 26 * s), (sx - 13 * s, sy + 8 * s), (sx + 13 * s, sy + 8 * s)], fill=(140, 200, 255))
            d.ellipse([sx - 13 * s, sy - 4 * s, sx + 13 * s, sy + 20 * s], fill=(140, 200, 255))
    return img


def ice_cube(img, x, y, sz, rot=0):
    """Translucent shaded ice cube (isometric-ish)."""
    c = Image.new('RGBA', (int(sz * 1.6), int(sz * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    o = sz * 0.3
    top = [(o, o + sz * 0.25), (o + sz * 0.5, o), (o + sz, o + sz * 0.25), (o + sz * 0.5, o + sz * 0.5)]
    left = [(o, o + sz * 0.25), (o + sz * 0.5, o + sz * 0.5), (o + sz * 0.5, o + sz * 1.1), (o, o + sz * 0.85)]
    right = [(o + sz * 0.5, o + sz * 0.5), (o + sz, o + sz * 0.25), (o + sz, o + sz * 0.85), (o + sz * 0.5, o + sz * 1.1)]
    d.polygon(top, fill=(235, 250, 255, 235)); d.polygon(left, fill=(170, 215, 245, 225)); d.polygon(right, fill=(130, 185, 230, 225))
    d.line([top[1], top[2]], fill=(255, 255, 255, 255), width=max(2, int(sz * 0.05)))
    c = c.rotate(rot, resample=Image.BICUBIC, expand=False)
    img.paste(c, (int(x - c.size[0] / 2), int(y - c.size[1] / 2)), c)
