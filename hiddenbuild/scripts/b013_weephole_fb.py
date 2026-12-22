# Facebook cut of b013 (rule 13: max 20 s; claim + worse + flood by second 6).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('b013_weephole.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[1], cap="People seal them with silicone.", text="People seal them with silicone."),
 dict(B[2], cap="Next big rain? It spills onto YOUR floor.", text="Next big rain? It spills onto your floor."),
 dict(B[4], cap="The track is a gutter. The holes are its drain.", text="The track is a gutter. The holes are its drain."),
 B[7]]
