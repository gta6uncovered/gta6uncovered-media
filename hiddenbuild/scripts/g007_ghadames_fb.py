# Facebook cut of g007 (rule 13: max 20 s; rule 6: the viewer's own AC bill by ~6 s; ends on the number + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('g007_ghadames.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[1], cap="A desert town with a ROOF over every street.", text="A desert town with a roof over every street."),
 dict(B[2], cap="Your one-room AC: ~AED 124 a month. This street: zero.", text="Your one room A C? About a hundred and twenty four dirhams a month. This street? Zero."),
 B[6]]
