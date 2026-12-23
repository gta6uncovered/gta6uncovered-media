# Facebook cut of d007 (rule 13: max 20 s; backwards meter + roof + money by second 6-10).
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("yt", os.path.join(os.path.dirname(os.path.abspath(__file__)), n)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load('d007_solar.py'); B = _m.BEATS
SERIES, VOICE, SPEED, IMAGES, SOURCE = _m.SERIES, _m.VOICE, _m.SPEED, _m.IMAGES, _m.SOURCE
BEATS = [B[0],
 dict(B[3], cap="Solar on the roof. What you don't use flows OUT to the grid.", text="Solar on the roof. What you don't use flows out to the grid."),
 dict(B[4], cap="5 kW: ~AED 2,600 a year.", text="Five kilowatts. About twenty six hundred dirhams a year."),
 dict(B[5], cap="Cost: ~AED 25,000. Payback ~9-10 years.", text="Cost, about twenty five thousand. Payback, nine to ten years.",
      card=dict(rows=[("Cost (5 kW)", "~AED 25K"), ("Payback", "~9-10 yrs")], note="Estimate: DEWA Shams Dubai FAQ", y=1250)),
 dict(B[7], cap="AED 25,000 on your roof. Worth it, or a waste?", text="Twenty five thousand on your roof. Worth it, or a waste?")]
