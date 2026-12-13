# Facebook cut of g003 (PSYCHOLOGY rule 13: max 20 s; hook #3 = 2nd-best per F11). Same visuals as g003_shibam.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g003_shibam.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [
 dict(cap="Your building is designed for 50 years. These MUD towers: nearly 500.",
      text="Your building is designed for fifty years. These mud towers? Nearly five hundred.",
      head=["MUD TOWERS.", "11 FLOORS.", "500 YEARS?"], img=0, frm=(0.5,0.5,1.0), to=(0.5,0.42,1.15), card=B[3]['card']),
 B[2], B[5]]
