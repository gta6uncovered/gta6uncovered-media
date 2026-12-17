# Facebook cut of d005 (rule 13: max 20 s; rule 6: cut-open by second 3-4).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('d005_lift.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0], B[1],
 dict(B[3], cap="So the motor never lifts the whole cabin. Only the difference.", text="So the motor never lifts the whole cabin. Only the difference."),
 dict(B[6], cap="16 floors up and down? About 6 fils of electricity.", text="Sixteen floors up and down? About six fils of electricity."),
 B[8]]
