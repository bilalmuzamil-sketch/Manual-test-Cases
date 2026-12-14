"""Story 1 - Find the report (SV-13754)."""
from tp_lib import C, fig
from common import *

S = "S1"
ORDER = ('"Sales", "Technician Efficiency", "Technician Production", "Technician Utilization", "Advisor Analysis", "Shop Efficiency", '
         '"Work In Progress", "Sales By Customer", "Sales By Representative"')

C("S1-01", S, "Technician Production is third in the Performance group",
  [REP, DESK, "Use an organization whose Reports menu lists Internal Work Orders."],
  [MENU],
  [["The Reports menu opens.",
    f'The Performance group lists, top to bottom: {ORDER}, "Internal Work Orders".',
    "Technician Production sits directly after Technician Efficiency, and Technician Utilization follows it."]],
  ["S1-R1", "NO-OTHER"], pics=fig(1))
C("S1-02", S, "Performance keeps the same order without Internal Work Orders",
  [REP, DESK, "Use an organization whose Reports menu does not list Internal Work Orders."],
  [MENU],
  [["The Reports menu opens.", f"The Performance group lists, top to bottom: {ORDER}.", "Internal Work Orders is not listed."]],
  ["S1-R1"], pics=fig(1))
C("S1-03", S, "The phone menu lists the Performance reports in the same order",
  [REP, "Use a phone, or a browser window narrower than 600 px, so the app shows its phone menu.",
   "Use an organization whose Reports menu lists Internal Work Orders."],
  ["Open the app's phone menu.", "Open Reports in the phone menu."],
  [["The phone menu opens."],
   [f'The Performance group lists, top to bottom: {ORDER}, "Internal Work Orders".']],
  ["S1-R1"])
C("S1-04", S, "Technician Production has its own briefcase-with-clock icon",
  [REP, DESK],
  [MENU],
  [["The Reports menu opens.",
    "The icon beside Technician Production is a briefcase with a small clock.",
    "No other report in the menu uses that icon."]],
  ["S1-R2"])
C("S1-05", S, "Selecting Technician Production opens the report with its title",
  [REP, DESK],
  OPEN2,
  [["The Reports menu opens."], ['The page title reads "Technician Production".']],
  ["S1-R3"], pics=fig(2))
C("S1-06", S, "The browser tab reads Technician Production - Report",
  [REP, DESK],
  OPEN2,
  [["The Reports menu opens."], ['The browser tab reads "Technician Production - Report".']],
  ["S1-R4"])
C("S1-07", S, "Hovering the info icon beside the title explains the report",
  [REP, DESK],
  OPEN2 + ["Point at the info icon beside the title."],
  OPEN2_R + [['A tooltip reads "Hours and sales per technician. Shared lines split by clocked time. Lines nobody clocked go to the '
              'assigned technician. Credits not included."']],
  ["S1-R5"], pics=fig(4))
C("S1-08", S, "Without Reports page access the report cannot be reached",
  [signin("access to Work Orders", lacks=PA), DESK,
   "Have the Technician Production page link, copied from the address bar by a user who can open the report."],
  ["Open Work Orders from the top menu.", "Paste the Technician Production link into the address bar.", "Press Enter."],
  [["Work Orders opens.", "Reports is not in the top menu."], ["The link is in the address bar."],
   ["The Technician Production report does not open, and no export menu for it can be reached."]],
  ["S1-N1", "KD-PERM"])
C("S1-09", S, "Every shop has the report with no setting to turn on",
  [REP, DESK, "Use a second organization (shop) in the test account where nobody has changed any setting for this report."],
  OPEN2,
  [["The Reports menu opens and lists Technician Production under Performance."],
   ['The "Technician Production" report opens.']],
  ["ROLL-ALL"])
