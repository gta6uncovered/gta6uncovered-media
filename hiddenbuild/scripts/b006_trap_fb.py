# Facebook RECUT of b006 (16 Dec, ALERTS 15 Dec + rule 6): hook -> sewer smell at home -> the water plug -> fix. Max 20 s.
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b006_trap.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(cap="Old water sits in your sink pipe. On purpose.", text="Old water sits in your sink pipe. On purpose.",
      head=["OLD WATER IN", "YOUR SINK PIPE?", "ON PURPOSE."], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.52,1.2)),
 dict(cap="If it dries up, your home smells like a sewer.", text="If it dries up, your home smells like a sewer.",
      head=["IF IT DRIES:", "SEWER SMELL"], img=1, frm=(0.5,0.45,1.3), to=(0.48,0.5,1.0)),
 dict(B[4], cap="5 cm of water works like a plug. Water gets out. Gas can't get in.",
      text="Five centimetres of water works like a plug. Water gets out. Gas can't get in."),
 dict(cap="Back from holiday and it stinks? First, run water into every drain. Genius or gross?",
      text="Back from holiday, and it stinks? First, run water into every drain. Genius, or gross?",
      head=["BACK FROM", "HOLIDAY?"], img=2, frm=(0.48,0.45,1.4), to=(0.5,0.5,1.05), card=B[6]['card'])]
