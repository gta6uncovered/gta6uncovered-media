# Facebook cut of h004 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'h004_claypot.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0], B[1],
 dict(cap="The water dries, and takes the heat with it. But only in dry air.",
      text="The water dries, and takes the heat with it. But only in dry air.", img=1, frm=(0.25,0.5,1.8), to=(0.3,0.6,1.8)),
 dict(cap="An aubergine usually lasts 3 days. In here: a reported 27. Genius or overrated?",
      text="An aubergine usually lasts three days. In here, a reported twenty seven. Genius, or overrated?",
      head=["3 DAYS VS 27.", "NO PLUG."], img=1, frm=(0.5,0.5,1.0), to=(0.5,0.48,1.15), card=B[4]['card'])]
