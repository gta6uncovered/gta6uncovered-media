# Facebook cut of d003 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd003_ac_bus_stop.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="893 of them. AC hidden in the roof, 22 degrees inside.",
      text="Eight hundred ninety three of them. AC hidden in the roof. Twenty two degrees inside.",
      img=1, frm=(0.5,0.3,1.7), to=(0.55,0.35,1.4), card=dict(rows=[("AC bus stops", "893"), ("Inside", "~22 C")], y=1150)),
 dict(cap="About AED 750,000 each over ten years.",
      text="About seven hundred fifty thousand dirhams each, over ten years.",
      img=1, frm=(0.5,0.5,1.0), to=(0.5,0.45,1.15),
      card=dict(rows=[("AED 750M / ~1,000", "~AED 750K"), ("per day", "~AED 205")], note="our estimate, build + 10 yrs running", y=1080)),
 B[6]]
