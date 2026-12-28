# Facebook cut of b019 (rule 13: max 20 s; own problem by s1; ends on the fix + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b019_overflow.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[1], cap="Cut it open: a hidden channel to the drain.", text="Cut it open. A hidden channel to the drain."),
 dict(B[4], cap="Soap and hair build up inside. That's the smell.", text="Soap and hair build up inside. That's the smell."),
 dict(B[5], cap="Fix: baking soda, vinegar, 15 minutes, hot water.", text="The fix? Baking soda, vinegar, fifteen minutes, hot water."),
 dict(B[6], cap="One little hole. Genius, or useless?", text="One little hole. Genius, or useless?")]
