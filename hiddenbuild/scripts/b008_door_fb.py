# Facebook cut of b008 (rule 13: max 20 s; rule 6: picture change by 2.5 s, loss seen + said by second 3-4).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b008_door.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0], B[1], B[4],
 dict(B[7], cap="Need it open? Use a magnet wired to the fire alarm.", text="Need it open? Use a magnet wired to the fire alarm."),
 B[8]]
