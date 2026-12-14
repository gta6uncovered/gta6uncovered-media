# Facebook cut of d004 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals as d004_desal.py.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd004_desal.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0], B[1],
 dict(cap="Up to 85 bar. Price: about AED 1.43 per cubic metre.",
      text="Up to eighty five bar. Price? About one dirham forty three per cubic metre.",
      img=0, frm=(0.4,0.76,2.1), to=(0.35,0.74,2.6), card=B[5]['card']),
 dict(B[6], cap="A 200 litre bathtub of sea, drinkable: about 29 fils. Genius or crazy?",
      text="A two hundred litre bathtub of sea, drinkable? About twenty nine fils. Genius, or crazy?")]
