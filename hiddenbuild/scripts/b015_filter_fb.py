# Facebook cut of b015 (rule 13: max 20 s; rule 6: the viewer's own bill said by second 3-4, the AED number by ~12 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b015_filter.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[2], cap="Dusty filter = AC breathing through a blanket.", text="Dusty filter? Your A C breathes through a blanket."),
 dict(B[4], cap="Clean it: 5 to 15% less AC power (US Dept. of Energy).", text="Clean it, and it uses five to fifteen percent less power."),
 dict(B[5], cap="On an AED 800 bill: up to AED 120 a month.", text="On an eight hundred dirham bill, up to a hundred and twenty a month."),
 B[7]]
