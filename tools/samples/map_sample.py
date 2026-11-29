"""Free prototype frame: faceless MAP-ANIMATION explainer (Geo Map Animations / Animated History format).
Data: Natural Earth 50m via npm (no credits):
  npm i world-atlas@2 topojson-client@3
  node -e 'const t=require("topojson-client"),w=require("world-atlas/countries-50m.json");require("fs").writeFileSync("world.geojson",JSON.stringify(t.feature(w,w.objects.countries)))'
Run: python3 map_sample.py world.geojson out.png
Values on the frame are PLACEHOLDERS (marked TBC) until Mohamed supplies real build rates.
"""
import json, sys
from PIL import Image, ImageDraw, ImageFont

src, out = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
FONT = __file__.rsplit("/", 1)[0] + "/../fonts/ab.ttf"
f_big, f_mid, f_small = (ImageFont.truetype(FONT, s) for s in (64, 40, 28))
# view box: Middle East + South Asia (lon, lat)
LON0, LON1, LAT0, LAT1 = 25.0, 82.0, 5.0, 42.0

def proj(lon, lat):
    x = (lon - LON0) / (LON1 - LON0) * (W - 560) + 40
    y = (LAT1 - lat) / (LAT1 - LAT0) * (H - 200) + 170
    return x, y

# placeholder "build cost index vs Dubai = 100" (TBC)
HIGHLIGHT = {"United Arab Emirates": (100, "#f5b301"), "Saudi Arabia": (88, "#e07b39"), "Qatar": (112, "#d1495b"),
             "Oman": (79, "#edae49"), "Kuwait": (95, "#e07b39"), "Bahrain": (90, "#e07b39"),
             "India": (34, "#66a182"), "Egypt": (41, "#66a182"), "Iran": (45, "#66a182"), "Pakistan": (30, "#66a182")}

img = Image.new("RGB", (W, H), "#0f2233")
d = ImageDraw.Draw(img)
feats = json.load(open(src))["features"]
for f in feats:
    name = f["properties"].get("name", "")
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    fill = HIGHLIGHT.get(name, (None, "#2e4a5f"))[1]
    for poly in polys:
        ring = [proj(x, y) for x, y in poly[0]]
        if all(p[0] < 0 or p[0] > W or p[1] < 0 or p[1] > H for p in ring):
            continue
        d.polygon(ring, fill=fill, outline="#0f2233")

# labels
LBL = {"United Arab Emirates": (54.3, 23.6), "Saudi Arabia": (44.5, 24.0), "Qatar": (51.2, 25.4), "Oman": (57.0, 20.5),
       "India": (78.0, 21.0), "Egypt": (30.0, 26.5), "Iran": (54.0, 32.5), "Pakistan": (69.0, 29.5), "Kuwait": (47.6, 29.4)}
for n, (lo, la) in LBL.items():
    x, y = proj(lo, la)
    t = f"{HIGHLIGHT[n][0]}"
    d.ellipse([x - 30, y - 30, x + 30, y + 30], fill="white")
    w = d.textlength(t, font=f_small)
    d.text((x - w / 2, y - 16), t, font=f_small, fill="#0f2233")

d.rectangle([0, 0, W, 150], fill="#0a1824")
d.text((40, 30), "Where is building CHEAPER than DUBAI?", font=f_big, fill="white")
# side panel ranking
px = W - 500
d.rectangle([px, 170, W - 20, H - 40], fill="#0a1824")
d.text((px + 25, 190), "Build cost index", font=f_mid, fill="#f5b301")
d.text((px + 25, 240), "Dubai = 100  (TBC)", font=f_small, fill="#9fb3c8")
rows = sorted(((v, n) for n, (v, c) in HIGHLIGHT.items()), reverse=True)[:9]
for i, (v, n) in enumerate(rows):
    y = 300 + i * 78
    bw = int(v / 112 * 300)
    d.rectangle([px + 25, y + 36, px + 25 + bw, y + 62], fill=HIGHLIGHT[n][1])
    short = {"United Arab Emirates": "UAE", "Saudi Arabia": "Saudi"}.get(n, n)
    d.text((px + 25, y), f"{short}  {v}", font=f_small, fill="white")
d.text((40, H - 50), "OUR MATH: quantity x local rate.  PLACEHOLDER values - prototype frame only.", font=f_small, fill="#9fb3c8")
img.save(out)
print("saved", out)
