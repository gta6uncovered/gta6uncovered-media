# Facebook cut of h003 (PSYCHOLOGY rule 13: max 20 s, object + fact on screen by 6 s). Same visuals.
import importlib.util, os
_s = importlib.util.spec_from_file_location('yt', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'h003_yakhchal.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
B = _m.BEATS
BEATS = [B[0],
 dict(cap="A Persian ice house: winter-night ice, kept in a deep pit.",
      text="A Persian ice house. Winter night ice, kept in a deep pit.",
      img=1, frm=(0.5,0.6,1.5), to=(0.5,0.5,1.7), card=dict(rows=[("Yakhchal, Persia", "~400 BC")], y=1150)),
 dict(cap="Up to 5,000 cubic metres. About 25,000 home freezers.",
      text="Up to five thousand cubic metres. About twenty five thousand home freezers.",
      img=1, frm=(0.5,0.5,1.0), to=(0.5,0.5,1.2),
      card=dict(rows=[("Storage", "5,000 m³"), ("= 198 L freezers", "~25,000")], y=1080)),
 dict(cap="On Dubai power: AED 1.6 million a year. Its bill? Zero.",
      text="On Dubai power: one point six million dirhams a year. Its bill? Zero.",
      head=["AED 1.6M A YEAR.", "ITS BILL: ZERO."], img=0, frm=(0.6,0.5,1.2), to=(0.6,0.45,1.05),
      card=dict(rows=[("25,000 x 275 kWh", "x 23 fils")], note="our estimate, lowest DEWA slab", y=1250))]
