"""Story 9 - Dark mode (SV-13659)."""
from wsr_lib import C, fig, COLOR_ROW, COLORS
from common import *

S = "S9"
DARK = "Use dark mode (click your initials at the top right and switch the theme to dark)."
TEN = ('Have ten work orders, one for each of ten customers named "§ Customer Blue", "§ Customer Green" and so on, each colored with the color in '
       'its name (Blue, Green, Red, Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue), each led by "§ Tech A".')
SEARCH_ALL = 'Type "§" in Search.'
def dark(c): r = COLOR_ROW[c]; return f"{c}: stripe {r[6]}, tint {r[4]}"
def darks(c): r = COLOR_ROW[c]; return f"{c}: fill {r[4]}, text {r[5]}, left edge {r[6]}"

C("S9-01", S, "In dark mode each color's List stripe and tint use its dark values",
  [WO_EDIT, WIDE, DARK, techs("A"), TEN],
  [OPEN_WO, CLICK_ALL, LIST, SEARCH_ALL],
  [["The Work Orders screen opens in dark mode."], ["All work orders are listed."], ["The List shows."],
   ["Each row shows its color's dark stripe and dark tint, matching the attached dark-mode picture (design values: "
    + "; ".join(dark(c) for c in COLORS) + ").", "No row is drawn with the light-mode color."]],
  ["S9-R1"] + ["CC-" + c.upper().replace(" ", "") for c in COLORS], pics=fig(99))
C("S9-02", S, "In dark mode Board cards and Tech View rows use the dark color values",
  [WO_EDIT, WIDE, DARK, techs("A"), TEN],
  [OPEN_WO, CLICK_ALL, BOARD, SEARCH_ALL, TECH],
  [["The Work Orders screen opens in dark mode."], ["All work orders are listed."], ["Board View shows."],
   ["Each card shows its color's dark stripe and a tint of its dark fill on the left half of the card."], ["Each Tech View row shows its color's dark stripe and tint."]],
  ["S9-R1"], pics=fig(101, 102))
C("S9-03", S, "In dark mode each shift color uses its dark fill, text and edge",
  [ALL, WIDE, DARK, techs("A"), cust(), wo(lead="A", lines=1),
   "Have ten shifts for § Tech A on this work order next week, one per color (Blue, Green, Red, Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue), set with each shift's color list."],
  [SCHED, "Click Week in the Schedule toolbar.", "Go to next week with the forward arrow next to Today."],
  [["The Schedule opens in dark mode."], ["Week view shows."],
   ["Each shift uses its color's dark fill, text and left edge, matching the attached dark-mode picture (design values: "
    + "; ".join(darks(c) for c in COLORS) + ")."]],
  ["S9-R1"], pics=fig(103))
C("S9-04", S, "In dark mode the Change color list's color dots use the dark values",
  [WO_EDIT, WIDE, DARK, cust(), wo()],
  [OPEN_WO, CLICK_ALL, LIST, SEARCH, ROW_MENU, CHANGE_COLOR],
  [["The Work Orders screen opens in dark mode."], ["All work orders are listed."], ["The List shows."], ['Only the work order of "§ Customer" is listed.'],
   ["The row's menu opens."], ["Each color's dot uses its dark value, matching the attached dark-mode picture.", '"No color" does not show as a white block.']],
  ["S9-R1", "S9-N1"], pics=fig(100))
C("S9-05", S, "In dark mode a No color row and card use the dark surface, never white",
  [WO_EDIT, WIDE, DARK, cust(), techs("A"), wo(lead="A")],
  [OPEN_WO, CLICK_ALL, LIST, SEARCH, BOARD],
  [["The Work Orders screen opens in dark mode."], ["All work orders are listed."], ["The List shows."],
   ["The row has no stripe and no tint and sits on the dark surface like every uncolored row, not on white."],
   ["The card has no stripe and no tint and uses the dark card surface, not white."]],
  ["S9-R2", "S9-N1", "CC-NOCOLOR"])
C("S9-06", S, "In dark mode a No color shift uses the dark surface, outline and edge",
  [ALL, WIDE, DARK, sync(False), techs("A"), cust(), wo(lead="A", lines=1),
   "Have a No color shift for § Tech A on this work order tomorrow at 12:00 noon."],
  [SCHED, "Go to tomorrow with the forward arrow next to Today."],
  [["The Schedule opens in dark mode."],
   ["The shift sits on the dark surface (#1b1e24) with a dark outline (#3a404b) and a gray left edge (#9aa4b2).", "It never shows as a white block."]],
  ["S9-R3", "S9-N1", "CC-NOSHIFT", "CC-NOCOLOR"])
C("S9-07", S, "In dark mode an over-booked row uses the light amber warning tone",
  [signin(SCV, SCE, WOV), WIDE, DARK, techs("A"), "Give § Tech A working hours of 8:00 AM to 4:00 PM on every weekday.", cust(), wo(lead="A"),
   'Make sure "Capacity Planning" is on in the Schedule\'s View options.',
   "Have shifts for § Tech A on this work order next Tuesday adding up to 9.5 hours."],
  [SCHED, "Click Day in the Schedule toolbar.", "Go to next Tuesday with the forward arrow next to Today."],
  [["The Schedule opens in dark mode."], ["Day view shows."],
   ['§ Tech A\'s row reads "9.5 / 8h · +1.5h" in the light amber warning tone (design value #f0d48a), not red.']],
  ["S9-R4"], pics=fig(105))
C("S9-08", S, "In dark mode every screen uses the design system's dark scale",
  [ALL, WIDE, DARK],
  [OPEN_WO, SCHED, "Open the Customers screen.", "Switch to AccountingHub with the module menu.", "Open Settings."],
  [["Work Orders uses the dark page (#16181d), dark surfaces (#1b1e24) and dark borders (#2c313a; strong #3a404b).", "No light surface or light border shows."],
   ["The Schedule uses the same dark page, surfaces and borders."], ["Customers uses the same dark page, surfaces and borders."],
   ["AccountingHub uses the same dark page, surfaces and borders, and its own dark colors are otherwise unchanged."],
   ["Settings uses the same dark page, surfaces and borders.", "Rows pointed at use the dark hover (#333944); sunken areas use #0f1114."]],
  ["S9-R5", "S10-R11", "AH-3"], pics=fig(104))
