# Facebook cut of h007 (rule 13: max 20 s; impossible claim + the 17 m drop by second 6, the money number by ~15 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('h007_aqueduct.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[1], cap="Roman, 2,000 years old. Total drop over 50 km: 17 m.", text="Roman, two thousand years old. Total drop over fifty kilometres? Seventeen metres."),
 dict(B[5], cap="40 million litres a day = ~AED 350,000 at Dubai's lowest water rate.", text="Forty million litres a day. At Dubai rates? Three hundred and fifty thousand dirhams."),
 dict(B[6], cap="Zero pumps. Genius, or just lucky?", text="Zero pumps. Genius, or just lucky?")]
