# Facebook cut of d008 (ALERTS 25 Dec: max 16.5 s; rule 6: own money in line 1; cut-open tag by ~4 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('d008_salik.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="No barrier. No booth. Still AED 6. How?", text="No barrier. No booth. Still six dirhams. How?"),
 dict(B[1], cap="Inside the sticker: a chip + antenna. No battery.", text="Inside the sticker, a chip and an antenna. No battery."),
 dict(B[2], cap="The gantry's radio wave powers it.", text="The gantry's radio wave powers it."),
 dict(B[5], cap="Rush hour: ~AED 264 a month. Off-peak: ~AED 176.", text="Rush hour, about two sixty four a month. Off peak, one seventy six."),
 dict(B[6], cap="Genius, or just sneaky?", text="Genius, or just sneaky?")]
