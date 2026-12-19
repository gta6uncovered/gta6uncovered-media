# Facebook cut of g005 (rule 13: max 20 s; rule 6: the picturable number + the rot question by second 3-4).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('g005_venice.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[4], cap="Wood ROTS. Your garden fence can be gone in years. So how?", text="Wood rots. Your garden fence can be gone in years. So how?"),
 dict(B[5], cap="Rot needs OXYGEN. In mud under water, there's almost none.", text="Rot needs oxygen. In mud, under water, there's almost none."),
 B[6], B[7]]
