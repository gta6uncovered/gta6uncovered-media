# Facebook cut of h008 (rule 13 + ALERTS 25 Dec: max 16.5 s; impossible picture + free cooling stake by s3-4; cut-open by ~6 s).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('h008_stepwell.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="13 floors DOWN into the desert. No machines.", text="Thirteen floors, down into the desert. No machines."),
 dict(B[1], cap="The bottom is 5-6 C cooler. No electricity.", text="The bottom is five to six degrees cooler. No electricity."),
 dict(B[2], cap="3,500 steps. 30 m deep. 1,200 years old.", text="Three thousand five hundred steps. Thirty metres deep. Twelve hundred years old."),
 dict(B[7], cap="Genius, or madness?", text="Genius, or madness?")]
