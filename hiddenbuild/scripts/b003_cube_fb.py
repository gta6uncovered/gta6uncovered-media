# Facebook cut of b003 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as b003_cube.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b003_cube.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="You see... your floor can't go to the lab. So little cubes of its concrete go instead.",
      text="You see... your floor can't go to the lab. So little cubes of its concrete go instead.",
      img=2, frm=(0.42,0.52,1.6), to=(0.45,0.5,1.2)),
 B[5], B[7]]
