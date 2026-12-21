# Facebook cut of h006 (rule 13: max 20 s; rule 6: viewer's own bill by second 4).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('h006_noria.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[1], cap="YOUR roof tank pump adds to your bill. This one used only the river.", text="Your roof tank pump adds to your bill. This one used only the river."),
 dict(B[2], cap="120 boxes in the rim carry the water up.", text="A hundred and twenty boxes in the rim carry the water up."),
 dict(B[5], cap="A pump doing that today? About 100 dirhams a day. The river? Zero.", text="A pump doing that today? About a hundred dirhams a day. The river? Zero."),
 dict(B[6], cap="Genius, or too much work?", text="Genius, or too much work?")]
