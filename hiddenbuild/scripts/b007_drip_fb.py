# Facebook cut of b007 (rule 13: max 20 s; rule 6: picture change by 2.5 s, loss seen + said by second 3-4).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b007_drip.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0], B[1],
 dict(B[3], cap="Hot water grows. Heat 150 litres, and you get about 2 litres extra.",
      text="Hot water grows. Heat a hundred and fifty litres, and you get about two litres extra."),
 dict(B[5], cap="This valve lets it out. So a small drip while heating is normal.",
      text="This valve lets it out. So a small drip while heating is normal."),
 dict(B[7], cap="Never plug it. Dripping non-stop? Call a plumber.", text="Never plug it. Dripping non stop? Call a plumber.",
      head=["THE DRIP", "PROTECTS YOU"])]
