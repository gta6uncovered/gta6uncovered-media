# Facebook cut of b004 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as b004_flood.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b004_flood.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="You see... under the tiles hides one thin waterproof skin. They test it for 24 hours.",
      text="You see... under the tiles hides one thin waterproof skin. They test it for twenty four hours.",
      img=1, frm=(0.6,0.36,2.0), to=(0.5,0.5,1.1), card=B[1]['card']),
 B[3], B[6]]
