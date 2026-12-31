# Facebook cut of b022 (rule 13 + rule 6: under 16.5 s; number on the object on frame 1; the viewer's own stake (holiday smell) by s4; ends on the free fix + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b022_trap.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="5 cm of water under your sink. On purpose.", text="Five centimetres of water under your sink. On purpose."),
 dict(B[1], cap="It blocks the sewer gas.", text="It blocks the sewer gas."),
 dict(B[4], cap="2 months away? Half of it evaporates. Rotten-egg smell.", text="Two months away? Half of it evaporates. Rotten egg smell.", card=None),
 dict(B[5], cap="Free fix: a jug of water in every drain.", text="Free fix. A jug of water in every drain."),
 dict(B[6], cap="Blocked, or just dry?", text="Blocked, or just dry?")]
