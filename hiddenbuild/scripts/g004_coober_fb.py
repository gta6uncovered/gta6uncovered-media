# Facebook cut of g004 (rule 13: max 20 s; rule 6: cut-open + benefit by second 3-4).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('g004_coober.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0], B[1], B[2],
 dict(B[3], cap="In Coober Pedy, Australia, around half the town lives underground.",
      text="In Coober Pedy, Australia, around half the town lives underground."),
 B[7]]
