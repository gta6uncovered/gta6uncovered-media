# Facebook RECUT of b005 (16 Dec, ALERTS 15 Dec + rule 6): hook -> tiles pop up, you pay -> why tiles grow -> payoff. Max 20 s.
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b005_gaps.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(cap="Gaps in your new floor. On purpose.", text="Gaps in your new floor. On purpose.",
      head=["GAPS IN YOUR", "NEW FLOOR?", "ON PURPOSE."], img=0, frm=(0.5,0.62,1.0), to=(0.5,0.68,1.2)),
 dict(cap="Skip them, and your tiles can pop up. You pay to redo the floor.",
      text="Skip them, and your tiles can pop up. You pay to redo the floor.",
      head=["NO GAP?", "YOU PAY TWICE"], img=2, frm=(0.62,0.55,1.6), to=(0.5,0.6,1.05)),
 dict(cap="Why? Hot tiles grow. 7.6 metres of them, almost 2.5 cm.",
      text="Why? Hot tiles grow. Seven point six metres of them, almost two and a half centimetres.",
      img=1, frm=(0.5,0.35,1.2), to=(0.45,0.44,1.9), card=B[4]['card']),
 dict(cap="So the gap is filled with soft rubber. It squeezes, and your floor stays flat.",
      text="So the gap is filled with soft rubber. It squeezes, and your floor stays flat.",
      img=0, frm=(0.55,0.7,1.7), to=(0.6,0.66,1.3)),
 dict(cap="Genius or lazy?", text="Genius, or lazy?", head=["THE GAP", "SAVES YOUR FLOOR"], img=0, frm=(0.5,0.6,1.1), to=(0.5,0.62,1.0))]
