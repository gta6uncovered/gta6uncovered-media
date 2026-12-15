# Facebook cut of b006 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as b006_trap.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b006_trap.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0], B[4],
 dict(cap="Leave it unused for long, and the plug dries up. Hello, sewer smell.",
      text="Leave it unused for long, and the plug dries up. Hello, sewer smell.",
      head=B[5]['head'], img=1, frm=(0.5,0.5,1.0), to=(0.48,0.46,1.12)),
 dict(cap="First fix to try? Just run the water.", text="First fix to try? Just run the water.",
      img=2, frm=(0.48,0.45,1.4), to=(0.5,0.5,1.1), card=B[6]['card'])]
