SERIES = "HOW IT'S BUILT"
VOICE = "am_michael"; SPEED = 1.18
IMAGES = ["assets/d007_villa.jpg", "assets/d007_meter.jpg"]
SOURCE = "Sources: DEWA Shams Dubai FAQ (net metering, credit rolls over, no cash paid, credit not transferable; AED 4,500-5,000/kWp small villas, Q2 2021; AED 1,500 connection; panels up to 25 yrs); Gulf News (5 kW, 20 panels, ~25 kWh/day); DEWA slab tariff (23 fils/kWh + 6 fils fuel surcharge). Costs = estimate. AI visuals, not a real photo."
# Hooks tested (F11), scored on rule 4 (frame 1), 6 (impossible + money), 8 (verdict), F4 (impossible), F1 (cut-open by s6):
# 1 "This meter runs BACKWARDS. And the bill can hit zero."  (KEPT: looks impossible + viewer's own bill in 1 line)
# 2 "Your roof could pay your DEWA bill. Here's what it really costs."  (2nd best -> YouTube title, money angle)
# 3 "This villa sells power to DEWA... for zero dirhams."  4 "20 panels, AED 25,000: genius or a waste?"
# 5 "Power with no fuel, no noise, no moving parts."
# Estimate: 5 kW x AED 4,500-5,000/kWp = AED 22,500-25,000 (+ AED 1,500 connection). Output ~25 kWh/day x 365 = 9,125 kWh/yr
#   x AED 0.29 (23 fils lowest slab + 6 fils fuel surcharge) = ~AED 2,650/yr -> payback ~9-10 yrs before maintenance
#   (DEWA: maintenance can be ~5% of the investment a year, which makes it longer). Higher slabs save more per kWh.
BEATS = [
 dict(cap="This meter runs BACKWARDS. And the bill can hit zero.",
      text="This meter runs backwards. And the bill can hit zero.",
      head=["THIS METER RUNS", "BACKWARDS"], img=1, frm=(0.5,0.62,1.35), to=(0.5,0.6,1.7)),
 dict(cap="The secret is on the roof: 20 solar panels on a Dubai villa.",
      text="The secret is on the roof. Twenty solar panels, on a Dubai villa.",
      img=0, frm=(0.5,0.25,1.6), to=(0.5,0.3,1.25)),
 dict(cap="Cut the wall open: the inverter turns sunlight into home power...",
      text="Cut the wall open. The inverter turns sunlight into home power.",
      img=0, frm=(0.6,0.55,1.6), to=(0.62,0.65,2.0)),
 dict(cap="...and whatever you don't use flows OUT to the grid. That's when the meter counts in reverse.",
      text="And whatever you don't use flows out to the grid. That's when the meter counts in reverse.",
      img=0, frm=(0.35,0.78,1.8), to=(0.45,0.72,1.4)),
 dict(cap="A 5 kW system makes about 25 kWh a day. At DEWA's lowest rate: ~AED 2,600 a year.",
      text="Five kilowatts makes about twenty five units a day. At DEWA's lowest rate, about two thousand six hundred dirhams a year.",
      img=1, frm=(0.5,0.2,1.6), to=(0.5,0.25,1.3),
      card=dict(rows=[("5 kW makes", "~25 kWh/day"), ("Worth", "~AED 2,600/yr")], note="Estimate: 9,125 kWh x 29 fils (Gulf News; DEWA tariff)", y=1250)),
 dict(cap="Cost: AED 22,500-25,000, plus AED 1,500 to connect. Payback: ~9-10 years.",
      text="The cost? Twenty two to twenty five thousand dirhams, plus fifteen hundred to connect. Payback, nine to ten years.",
      img=0, frm=(0.5,0.3,1.3), to=(0.5,0.4,1.0),
      card=dict(rows=[("Cost (5 kW)", "AED 22.5-25K"), ("Payback", "~9-10 yrs")], note="Estimate: 5 x AED 4,500-5,000/kW (DEWA FAQ)", y=1250)),
 dict(cap="The catch: DEWA never pays you cash. Extra power stays as credit... and it can't move to the next owner or tenant.",
      text="The catch? DEWA never pays you cash. Extra power stays as credit, and it can't move to the next owner or tenant.",
      img=1, frm=(0.5,0.6,1.7), to=(0.5,0.62,1.3)),
 dict(cap="AED 25,000 for a roof that pays you back slowly. Worth it, or a waste?",
      text="Twenty five thousand dirhams, for a roof that pays you back slowly. Worth it, or a waste?",
      head=["WORTH IT,", "OR A WASTE?"], img=0, frm=(0.5,0.4,1.0), to=(0.5,0.3,1.3)),
]
