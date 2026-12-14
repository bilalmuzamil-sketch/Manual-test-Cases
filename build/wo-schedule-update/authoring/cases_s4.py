"""Story 4 - Board View and Tech View (SV-13654)."""
from wsr_lib import C, fig
from common import *

S = "S4"
OB = [OPEN_WO, CLICK_ALL, BOARD, SEARCH]
OB_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["Board View shows."], ['Only the card of "§ Customer" shows.']]
OT = [OPEN_WO, CLICK_ALL, TECH, SEARCH]
OT_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["Tech View shows."], ['Only the row of "§ Customer" shows.']]

C("S4-01", S, "A colored work order's Board card shows a stripe and a fading tint",
  [WO_EDIT, WIDE, LIGHT, cust(), techs("A"), wo("colored Red (set with Change color)", lead="A")],
  OB,
  OB_R[:3] + [["The card shows a red stripe, 4 px wide, at its left edge.",
               "A light red tint covers the left half of the card: solid for the first 15% of the card's width, then fading to clear at the card's middle.",
               "The right half of the card has no tint."]],
  ["S4-R1", "CC-BOARD", "CC-RED"], pics=fig(27))
C("S4-02", S, "A colored work order's Tech View row shows the List's stripe and tint",
  [WO_EDIT, WIDE, LIGHT, cust(), techs("A"), wo("colored Green (set with Change color), with an asset", lead="A")],
  OT,
  OT_R[:3] + [["The row shows a green stripe, 4 px wide, at its left edge.",
               "A light green tint is solid up to the right edge of the Customer cell and fades out by the right edge of the Asset cell."]],
  ["S4-R1", "CC-TECH", "CC-GREEN"], pics=fig(31))
C("S4-03", S, "A No color work order has no stripe or tint on Board View and Tech View",
  [WO_EDIT, WIDE, LIGHT, cust(), techs("A"), wo(lead="A")],
  OB + [TECH],
  OB_R[:3] + [["The card has no colored stripe and no tint."], ["The Tech View row has no colored stripe and no tint."]],
  ["S4-R1", "CC-NOROW"], pics=fig(26, 30))
C("S4-04", S, "Pointing at a Board card's stripe names the work order's color",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Red (set with Change color)", lead="A"),
   'Rename Red to "Rush" in the Change color list (use a user whose role has Schedule → Create & Edit).'],
  OB + ["Point at the colored stripe at the left edge of the card."],
  OB_R + [['A tooltip reads "Rush (Red)".', "The work order does not open."]],
  ["S4-R2", "S1-R4"], pics=fig(8))
C("S4-05", S, "Pointing at a Tech View row's stripe names the work order's color",
  [WO_EDIT, WIDE, cust(), techs("A"), wo("colored Purple (set with Change color)", lead="A"),
   "Make sure Purple has not been renamed at this location: it reads Purple in the Change color list."],
  OT + ["Point at the colored stripe at the left edge of the row."],
  OT_R + [['A tooltip reads "Work order color: Purple".', "The work order does not open."]],
  ["S4-R2", "S1-R3"])
C("S4-06", S, "Board card menu adds Add technician under the lead item and Change color last",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A")],
  OB + [CARD_MENU],
  OB_R + [['"Add technician" is directly under "Reassign lead technician".', '"Change color" is the last item in the menu.']],
  ["S4-R3", "S10-R9"], pics=fig(29))
C("S4-07", S, "Tech View row menu adds Add technician under the lead item and Change color last",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A")],
  OT + [TROW_MENU],
  OT_R + [['"Add technician" is directly under "Reassign lead technician".', '"Change color" is the last item in the menu.']],
  ["S4-R3", "S10-R9"], pics=fig(33))
C("S4-08", S, "Change color on a Board card opens the dialog and colors the card",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A")],
  OB + [CARD_MENU, CHANGE_COLOR, "Click Yellow.", SAVE],
  OB_R + [["The card's menu opens."], ['The "Change color" dialog opens, with the work order\'s number under the title.'], ["Yellow carries the check."],
          ['A toast reads "Color updated."', "The card shows a yellow stripe and tint."]],
  ["S4-R4", "M1"])
C("S4-09", S, "Change color on a Tech View row opens the dialog and colors the row",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A")],
  OT + [TROW_MENU, CHANGE_COLOR, "Click Pink.", SAVE],
  OT_R + [["The row's menu opens."], ['The "Change color" dialog opens, with the work order\'s number under the title.'], ["Pink carries the check."],
          ['A toast reads "Color updated."', "The row shows a pink stripe and tint."]],
  ["S4-R4", "M1"])
C("S4-10", S, "Board cards keep the order set by dragging and get no sort menu",
  [WO_EDIT, WIDE, techs("A"),
   'Have a customer named "§ Customer" with two work orders, both led by "§ Tech A".'],
  [OPEN_WO, CLICK_ALL, BOARD, SEARCH, "In § Tech A's column, drag the lower card above the other.", RELOAD],
  OB_R[:3] + [["Two cards show in § Tech A's column.", "No sort menu shows on Board View."],
              ["The dragged card is now first in the column."], ["The dragged card is still first after the reload."]],
  ["S4-R5"])
C("S4-11", S, "In a narrow window Board View keeps its Sort By button",
  [WO_EDIT, "Use a browser window narrower than 1024 px wide but wide enough for Board View's narrow layout.", cust(),
   'Have two work orders for "§ Customer" in Approved status, one colored Red and one colored Blue (set with Change color).'],
  [OPEN_WO, CLICK_ALL, SEARCH, "Click the Sort By button (two arrows) at the right of the toolbar."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ['Only the two work orders of "§ Customer" show.'],
   ["The Sort By menu opens with its sort choices.", "No Color choice is in it."]],
  ["S4-R5"])
C("S4-12", S, "Without Work orders Create & Edit Board cards and Tech View rows have no ⋯",
  [signin(WOV, lacks=WOE), WIDE, cust(), techs("A"), wo(lead="A")],
  OB + ["Point at the card.", TECH, "Point at the row."],
  OB_R + [["The card shows no ⋯."], ["Tech View shows."], ["The row shows no ⋯."]],
  ["S4-N1", "KD-PERM"])
C("S4-13", S, "A card dragged to another technician keeps its color",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo("colored Orange (set with Change color)", lead="A"),
   'Make sure "§ Tech A" has no shift on the Schedule for this work order.'],
  OB + ["Drag the card from § Tech A's column into § Tech B's column."],
  OB_R + [["If a question about § Tech A's scheduled shifts opens, click Keep shifts in it.",
           "The card moves to § Tech B's column.", "It still shows its orange stripe and tint."]],
  ["S4-E1"])
