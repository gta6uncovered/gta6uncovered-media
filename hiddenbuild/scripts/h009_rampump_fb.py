# Facebook cut of h009 (rule 13: under 16.5 s; number on frame 1; cut-open by ~3 s; ends on the picturable number + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('h009_rampump.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="No motor. No power. Water goes UP 6x.", text="No motor. No power. Yet water goes up, six times higher."),
 dict(B[1], cap="Just a pipe and two valves.", text="Just a pipe, and two valves."),
 dict(B[2], cap="The stream slams a valve. BANG.", text="The stream slams a valve. Bang."),
 dict(B[5], cap="~11,000 L a day uphill. Zero power.", text="Eleven thousand litres a day, uphill. Zero power."),
 dict(B[7], cap="Genius, or magic?", text="Genius, or magic?")]
