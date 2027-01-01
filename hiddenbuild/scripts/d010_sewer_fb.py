# Facebook cut of d010 (rule 13: under 16.5 s; number on frame 1; impossible 'no pumps'; ends on the verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('d010_sewer.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="Your flush: 100 m underground. No pumps.", text="Your flush falls a hundred metres underground. No pumps."),
 dict(B[1], cap="A tunnel a bus could drive through.", text="Into a tunnel a bus could drive through."),
 dict(B[2], cap="Gravity replaces 100+ pump stations.", text="Gravity replaces over a hundred pump stations.", card=None, frm=(0.5,0.5,1.0), to=(0.5,0.55,1.1)),
 dict(B[4], cap="AED 80 billion. ~17,000 per resident.", text="Eighty billion dirhams. About seventeen thousand per resident.", card=None),
 dict(B[6], cap="Genius, or crazy?", text="Genius, or crazy?")]
