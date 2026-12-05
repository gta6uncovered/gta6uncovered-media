# Facebook cut of g002 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as g002_coral_fort.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g002_coral_fort.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="Al Fahidi Fort, 1787: coral from pearl beds, set in seashell paste.",
      text="Al Fahidi Fort, seventeen eighty seven. Coral from pearl beds, set in seashell paste.",
      img=2, frm=(0.6,0.84,1.8), to=(0.55,0.6,1.5), card=dict(rows=[("Al Fahidi Fort", "c. 1787")], y=1150)),
 B[5], B[7]]
