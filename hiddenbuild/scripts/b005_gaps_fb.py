# Facebook cut of b005 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as b005_gaps.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b005_gaps.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="You see... in the sun, tiles grow. 7.6 metres of them, almost 2.5 cm.",
      text="You see... in the sun, tiles grow. Seven point six metres of them, almost two and a half centimetres.",
      img=1, frm=(0.5,0.35,1.2), to=(0.45,0.44,1.9), card=B[4]['card']),
 B[5], B[6]]
