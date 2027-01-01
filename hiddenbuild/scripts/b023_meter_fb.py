# Facebook cut of b023 (rule 13 + rule 6: under 16.5 s; number on the object frame 1; YOUR money by s4; ends on the free check + question).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b023_meter.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="1 drip a second = 3,000+ gallons a year.", text="One drip a second. Over three thousand gallons a year."),
 dict(B[1], cap="Your meter's red star spins on a trickle.", text="Your meter's red star spins on a trickle."),
 dict(B[4], cap="That's about AED 100 a year, gone.", text="That's about a hundred dirhams a year, gone.", card=None),
 dict(B[2], cap="Free test: taps off for 2 hours.", text="Free test. Taps off for two hours.", card=None),
 dict(B[6], cap="Is your meter still moving?", text="Is your meter still moving?")]
