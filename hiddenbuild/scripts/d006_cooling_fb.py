# Facebook cut of d006 (rule 13: max 20 s; rule 6: money + cut-open pipes by second 3-6).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('d006_cooling.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0], B[1], B[6], B[7]]
BEATS[2] = dict(B[6], cap="The catch: AED 750 per ton, per year. A 6-ton flat? AED 4,500, AC on or off.",
                text="The catch? Seven hundred fifty dirhams per ton, per year. A six ton flat? Four thousand five hundred, A C on or off.")
