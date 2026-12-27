# Facebook cut of b018 (ALERTS 25 Dec: max 16.5 s; rule 6: own kettle + money stake in line 1; plug cut-open by ~4 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b018_fuse.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="Kettle dead? A fuse hides inside the plug.", text="Kettle dead? Before you bin it, a fuse hides inside the plug."),
 dict(B[1], cap="Too much current: its wire melts, power off.", text="Too much current, its wire melts, power off."),
 dict(B[3], cap="3 A red: lamps. 13 A brown: kettles.", text="Three amp red for lamps. Thirteen amp brown for kettles."),
 dict(B[7], cap="Genius, or overkill?", text="Genius, or overkill?")]
