"""Story 10 - Page look (SV-13763)."""
from tp_lib import C, fig
from common import *

S = "S10"
SIDE = "Have Sales By Customer open in a second browser tab, at the same window size, to compare."
SBC = ["Switch to the Sales By Customer tab."]

C("S10-01", S, "The page uses the same layout as Sales By Customer",
  [REP, DESK, SIDE],
  OPEN2 + SBC,
  OPEN2_R + [["Toolbar, column headers, rows and Totals sit on the same light grey page background as Sales By Customer, with a thin "
              "line under the column headers.", "No white card frames the table."]],
  ["S10-R1"], pics=fig(3))
C("S10-02", S, "Margins and table corners match Sales By Customer",
  [REP, DESK, SIDE],
  OPEN2 + SBC,
  OPEN2_R + [["The title sits the same distance from the top, and the table the same distance from the left and right edges, as on "
              "Sales By Customer (30 px each side, 20 px above the title).", "The table has square corners."]],
  ["S10-R2"], pics=fig(3))
C("S10-03", S, "The gap above the column headers matches Sales By Customer",
  [REP, DESK, SIDE],
  OPEN2 + SBC,
  OPEN2_R + [["The gap between the tabs and filters and the column headers is the same as on Sales By Customer (24 px)."]],
  ["S10-R3"], pics=fig(3))
C("S10-04", S, "In dark mode every part of the page takes the dark background",
  [REP, "Use a desktop browser window about 1,700 px wide with the sidebar open, in dark mode."] + [techs("Ana"), cust(),
   wo(est="1.00", labor="100.00", parts=""), clocked(("Ana", "1.00")), complete()],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [["The page, toolbar, column headers and rows all take the app's dark background, with no light patch.",
              "The pinned Subtotal column takes the same background as its row."]],
  ["S10-R4"], pics=fig(49, 52, 53))
C("S10-05", S, "Labor Delta keeps the same green and red in dark mode",
  [REP, DESK, techs("Ana", "Ben"), cust(), wo(est="2.00", labor="200.00", parts=""), clocked(("Ana", "1.50")), complete(),
   wo(num="2", line="Line 2", est="1.00", labor="100.00", parts=""), clocked(("Ben", "1.50"), line="Line 2"), complete("Line 2")],
  OPEN2 + ["Switch the app to dark mode."],
  OPEN2_R[:1] + [["The report opens. § Ana's +0.50 is green and § Ben's -0.50 is red."], ["The same green and the same red show in dark mode."]],
  ["S10-R5"], pics=fig(49, 52))
C("S10-06", S, "The Not clocked tag is smaller and in muted text",
  [REP, DESK, techs("Ana"), cust(), wo(est="1.00", labor="100.00", parts=""), assigned("Ana"), complete()],
  OPEN2 + [expand("Ana")],
  OPEN2_R + [['The "Not clocked" tag shows in the muted grey text colour, smaller than the row text.']],
  ["S10-R6"], pics=fig(21))
C("S10-07", S, "Below 1,024 px the filters become the mobile chip row",
  [REP, "Use a browser window about 900 px wide, in light mode."],
  OPEN2,
  OPEN2_R[:1] + [["The filters show as the mobile chip row under the tabs. The rest of the page keeps the desktop layout."]],
  ["S10-N1", "OOS-PHONE"], pics=fig(58))
