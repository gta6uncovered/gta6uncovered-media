# Facebook cut of b014 (rule 13: max 20 s; two buttons + litres + the trap by second 6-10).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b014_flush.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0], B[1],
 dict(B[4], cap="The trap: the rubber plug wears out.", text="The trap. The rubber plug wears out."),
 dict(B[5], cap="Then it can waste up to 400 litres a day.", text="Then it can waste up to four hundred litres a day."),
 dict(B[6], cap="Ripple at the back of the bowl? That's the leak.", text="A ripple at the back of the bowl? That's the leak."),
 B[7]]
