# Facebook cut of g008 (rule 13: max 20 s; object + number on frame 1; ends on the number + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('g008_shali.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[1], cap="Cut it open: walls of salt from the lake, rock and clay.", text="Cut it open. Walls of salt from the lake, rock, and clay."),
 dict(B[4], cap="It survives because Siwa gets ~10 mm of rain a year.", text="It survives because Siwa gets about ten millimetres of rain a year."),
 dict(B[6], cap="1926: 3 days of rain. Genius, or doomed?", text="Then, in nineteen twenty six, three days of rain. Genius, or doomed?")]
