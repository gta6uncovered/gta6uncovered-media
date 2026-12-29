# Facebook cut of b020 (rule 13 + ALERTS: under 16.5 s; number on frame 1; ends on the risk + verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b020_sprinkler.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="No wires. At 68°C this glass bulb turns on the water.", text="No wires. At sixty eight degrees, this glass bulb turns on the water."),
 dict(B[2], cap="Liquid expands, glass shatters. Water on.", text="The liquid expands, the glass shatters. Water on."),
 dict(B[3], cap="Real life: only the ones over the fire.", text="Real life? Only the ones over the fire.", card=None),
 dict(B[4], cap="Hang a shirt on it: up to 150 L a minute.", text="Hang a shirt on it? Up to a hundred and fifty litres a minute."),
 dict(B[6], cap="Genius, or scary?", text="Genius, or scary?")]
