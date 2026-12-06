# Facebook cut of b002 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as b002_crane.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b002_crane.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="You see... locked, the wind hits its whole long side. Enough push, and it folds.",
      text="You see... locked, the wind hits its whole long side. Enough push, and it folds.",
      img=1, frm=(0.45,0.4,1.4), to=(0.55,0.55,1.2)),
 dict(cap="Brake OFF, it swings round like a flag. Back to the wind. Smallest push.",
      text="Brake off, it swings round like a flag. Back to the wind. Smallest push.",
      img=2, frm=(0.75,0.5,1.8), to=(0.6,0.45,1.3)),
 B[7]]
