# Facebook cut of h010 (rule 13: under 16.5 s; 0 nails + 5,000 km on frame 1; cut-open seam by s4; ends on the numbers + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('h010_jewel.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="0 nails. Sewn with rope. Sailed 5,000 km.", text="Zero nails. Sewn with rope. It sailed five thousand kilometres."),
 dict(B[1], cap="Rope stitched through drilled planks.", text="Rope through drilled planks."),
 dict(B[2], cap="37,000 holes. 130 km of rope.", text="Thirty seven thousand holes. A hundred and thirty kilometres of rope.", card=None),
 dict(B[4], cap="Oman to Singapore in 138 days.", text="Oman to Singapore, in a hundred and thirty eight days."),
 dict(B[6], cap="Genius, or crazy?", text="Genius, or crazy?")]
