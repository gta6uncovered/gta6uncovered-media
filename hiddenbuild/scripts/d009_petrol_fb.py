# Facebook cut of d009 (rule 13 + ALERTS: under 16.5 s; number on frame 1; ends on the number + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('d009_petrol.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="More petrol at 6 AM? Look under the pump.", text="More petrol at six A M? Look under the pump."),
 dict(B[2], cap="Underground, the fuel stays ~17°C all day.", text="Underground, the fuel stays near seventeen degrees, all day."),
 dict(B[3], cap="6 AM saves you under AED 1.5.", text="So six A M saves you under a dirham fifty."),
 dict(B[5], cap="The 1st of December saved AED 44 a tank.", text="The first of December saved forty four a tank.", card=None),
 dict(B[6], cap="Genius, or myth?", text="Morning fill up. Genius, or myth?")]
