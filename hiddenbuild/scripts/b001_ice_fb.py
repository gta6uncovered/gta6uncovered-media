# Facebook cut of b001 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as b001_ice.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b001_ice.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="You see... concrete heats itself as it hardens. In a 50-degree summer it cracks.",
      text="You see... concrete heats itself as it hardens. In a fifty degree summer, it cracks.",
      img=2, frm=(0.4,0.6,1.2), to=(0.45,0.8,1.45), card=dict(rows=[("Dubai summer", "50°C+")], y=1180)),
 B[5], B[7]]
