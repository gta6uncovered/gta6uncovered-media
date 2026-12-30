# Facebook cut of b021 (rule 13 + rule 6: under 16.5 s; number on the remote on frame 1; monthly money by s4; ends on the verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b021_ac18.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="AC on 18°C to cool faster? It doesn't.", text="A C on eighteen, to cool faster? It doesn't."),
 dict(B[4], cap="Each degree: up to 9%. Up to AED 45 a month.", text="Each degree, up to nine percent. Up to forty five dirhams a month.", card=dict(rows=[("Per degree", "up to 9%")], note="DEWA via Gulf News; AED 45 = estimate", y=1450)),
 dict(B[2], cap="Same drop to 24. Then it just keeps running.", text="Same drop to twenty four. Then it just keeps running.", card=None),
 dict(B[4], img=4, cap="Set 24, fan on AUTO.", text="Set twenty four, fan on auto.", card=None, frm=(0.5,0.5,1.2), to=(0.5,0.45,1.0)),
 dict(B[6], cap="Habit, or waste?", text="Habit, or waste?")]
