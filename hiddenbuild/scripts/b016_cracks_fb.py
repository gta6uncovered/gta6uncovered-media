# Facebook cut of b016 (rule 13: max 20 s; rule 6: the viewer's own wall + money stake in line 1; card test by ~6 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b016_cracks.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="Two cracks. One = a tin of filler. One = the building is moving.", text="Two cracks. One costs a tin of filler. One means the building is moving."),
 dict(B[2], cap="Bank card slides in? More than a hairline.", text="Bank card slides in? It's more than a hairline."),
 dict(B[3], cap="Up to 5 mm: cosmetic. Over 25 mm: structural (BRE).", text="Up to five millimetres, cosmetic. Over twenty five, structural."),
 dict(B[5], cap="Pencil both ends + the date. Growing? Call a pro.", text="Pencil both ends and the date. Growing? Call a pro."),
 B[6]]
