# Facebook cut of b017 (ALERTS 25 Dec: max 16.5 s; rule 6: own geyser + safety stake in line 1; valve cut-open by ~5 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b017_geyser.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="Your geyser's pipe drips ON PURPOSE. Plug it = a bomb.", text="Your geyser's pipe drips on purpose. Plug it, and the tank becomes a bomb."),
 dict(B[3], cap="The valve opens at 150 psi or 99 C.", text="The valve opens at a hundred and fifty P S I, or ninety nine degrees."),
 dict(B[5], cap="Free check: lift the lever every 6-12 months.", text="Free check: lift the lever every six to twelve months."),
 dict(B[7], cap="Plug it, or leave it?", text="Plug it, or leave it?")]
