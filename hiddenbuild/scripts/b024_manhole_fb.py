# Facebook cut of b024 (rule 13: under 16.5 s; the claim on frame 1; the cut-open shaft by s4; ends on the weight + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b024_manhole.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="A square lid falls in. A round one never can.", text="A square lid falls into its hole. A round one never can."),
 dict(B[2], cap="A square's diagonal is longer. It slips in.", text="A square's diagonal is longer, so it slips in."),
 dict(B[3], cap="A circle is the same width every way.", text="A circle is the same width every way."),
 dict(B[4], cap="45-135 kg that can never fall on a worker.", text="Up to a hundred and thirty five kilos, that can never fall on a worker.", card=None),
 dict(B[6], cap="Genius, or just lucky?", text="Genius, or just lucky?")]
