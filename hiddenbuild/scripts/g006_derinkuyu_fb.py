# Facebook cut of g006 (rule 13: max 20 s; hook + cut-open + breathing question by second 6).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('g006_derinkuyu.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[2], cap="18+ levels underground. Room for 20,000 people.", text="Eighteen levels underground. Room for twenty thousand people."),
 dict(B[3], cap="No electricity. How do you breathe?", text="No electricity. How do you breathe?"),
 dict(B[4], cap="50+ air shafts, dug by hand to the surface.", text="More than fifty air shafts, dug by hand to the surface."),
 B[7]]
