# Facebook cut of g009 (rule 13: under ~18 s; number + object on frame 1; cut-open drain by ~4 s; new picture every <=4 s; ends on the verdict).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('g009_mohenjo.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [
 dict(B[0], cap="4,500 years ago: a drain in nearly every house.", text="Four thousand five hundred years ago. A drain in nearly every house."),
 dict(B[2], cap="Wall chute into a covered brick street drain.", text="A wall chute, into a covered brick street drain.", card=None),
 dict(B[4], cap="Plus 700+ wells. No pumps.", text="Plus seven hundred wells. No pumps."),
 dict(B[6], cap="Genius, or just common sense?", text="Genius, or just common sense?")]
