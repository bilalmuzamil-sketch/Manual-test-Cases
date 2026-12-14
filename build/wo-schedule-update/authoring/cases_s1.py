"""Story 1 - Work order colors on the List (SV-13651)."""
from wsr_lib import C, fig
from common import *

S = "S1"
OPEN = [OPEN_WO, CLICK_ALL, LIST, SEARCH]
OPEN_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
          ['Only the work order of "§ Customer" is listed.']]

C("S1-01", S, "A colored work order shows a stripe and tint on its List row",
  [WO_EDIT, WIDE, LIGHT, cust(), wo("colored Red (set with Change color)")],
  OPEN,
  OPEN_R[:3] + [['The row shows a red stripe, 4 px wide, at its left edge.',
                 "Behind the row's first cells there is a light red tint."]],
  ["S1-R1", "CC-LIST", "CC-RED"], pics=fig(1, 5))
C("S1-02", S, "With default columns the List tint fades out by the Asset cell",
  [WO_EDIT, WIDE, LIGHT, cust(), wo("colored Blue (set with Change color), with an asset"),
   "Make sure the List shows its default columns in their default order, with Customer before Asset."],
  OPEN,
  OPEN_R[:3] + [["The light blue tint is solid from the stripe up to the right edge of the Customer cell.",
                 "From there it fades and is fully gone by the right edge of the Asset cell.",
                 "The cells after Asset have no tint."]],
  ["S1-R1a", "CC-LIST"], pics=fig(1))
C("S1-03", S, "With the Asset column hidden the List tint fades over a fixed width",
  [WO_EDIT, WIDE, LIGHT, cust(), wo("colored Green (set with Change color)"),
   "Hide the Asset column in Column Selection on the List."],
  OPEN,
  OPEN_R[:3] + [["The light green tint is solid for about 100 px after the stripe.",
                 "It then fades out over the next 488 px, so it is gone about 588 px after the stripe."]],
  ["S1-R1a"])
C("S1-04", S, "With Asset before Customer the List tint fades over a fixed width",
  [WO_EDIT, WIDE, LIGHT, cust(), wo("colored Purple (set with Change color)"),
   "In Column Selection on the List, move the Asset column so it comes before Customer."],
  OPEN,
  OPEN_R[:3] + [["The light purple tint is solid for about 100 px after the stripe.",
                 "It then fades out over the next 488 px, so it is gone about 588 px after the stripe."]],
  ["S1-R1a"])
C("S1-05", S, "A work order with No color has no stripe and no tint on the List",
  [WO_EDIT, WIDE, LIGHT, cust(), wo("never given a color (a new work order starts with No color)")],
  OPEN,
  OPEN_R[:3] + [["The row has no colored stripe at its left edge.", "The row has no tint: it has the plain row background."]],
  ["S1-R2", "CC-NOROW", "KD-NOBACKFILL"], pics=fig(0))
C("S1-06", S, "Pointing at the stripe names a color the shop has not renamed",
  [WO_EDIT, WIDE, cust(), wo("colored Light Blue (set with Change color)"),
   "Make sure Light Blue has not been renamed at this location: it reads Light Blue in the Change color list."],
  OPEN + ["Point at the colored stripe at the left edge of the row."],
  OPEN_R + [['A tooltip reads "Work order color: Light Blue".', "The work order does not open."]],
  ["S1-R3"], pics=fig(6))
C("S1-07", S, "Tapping the stripe on a tablet names the color",
  [WO_EDIT, "Use a tablet (touch screen) with its browser at least 1024 px wide.", cust(),
   wo("colored Orange (set with Change color)"),
   "Make sure Orange has not been renamed at this location: it reads Orange in the Change color list."],
  OPEN + ["Tap the colored stripe at the left edge of the row."],
  OPEN_R + [['A tooltip reads "Work order color: Orange".', "The work order does not open."]],
  ["S1-R3"])
C("S1-08", S, "A screen reader reads the stripe's color name",
  [WO_EDIT, WIDE, "Turn on a screen reader (for example VoiceOver on a Mac or NVDA on Windows).", cust(),
   wo("colored Yellow (set with Change color)"),
   "Make sure Yellow has not been renamed at this location: it reads Yellow in the Change color list."],
  OPEN + ["Move the screen reader to the colored stripe of the row."],
  OPEN_R + [['The screen reader reads "Work order color: Yellow".']],
  ["S1-R3"])
C("S1-09", S, "A renamed color shows the shop's name with the color name",
  [WO_EDIT, WIDE, cust(), wo("colored Red (set with Change color)"),
   'Rename Red to "Waiting" in the Change color list (use a user whose role has Schedule → Create & Edit).'],
  OPEN + ["Point at the colored stripe at the left edge of the row."],
  OPEN_R + [['A tooltip reads "Waiting (Red)".']],
  ["S1-R4"], pics=fig(7))
C("S1-10", S, "A View-only user sees the shop's color name on the stripe",
  [signin(WOV, lacks=[WOE, "Schedule → View"]), WIDE, cust(), wo("colored Pink (set with Change color)"),
   'Rename Pink to "Fleet" in the Change color list (use another user whose role has Schedule → Create & Edit).'],
  OPEN + ["Point at the colored stripe at the left edge of the row."],
  OPEN_R + [['A tooltip reads "Fleet (Pink)".']],
  ["S1-R4", "KD-PERM", "S2-R15"], pics=fig(7))
C("S1-11", S, "List row menu lists the lead items, Add technician, Unassign and Change color",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A")],
  OPEN + [ROW_MENU],
  OPEN_R + [['The menu lists, in this order: "Reassign lead technician", "Add technician", "Unassign", "Change color".']],
  ["S1-R5", "S10-R9"], pics=fig(2, 56))
C("S1-12", S, "Without a lead the List row menu has no Unassign",
  [WO_EDIT, WIDE, cust(), wo()],
  OPEN + [ROW_MENU],
  OPEN_R + [['The menu lists, in this order: "Assign lead technician", "Add technician", "Change color".',
             '"Unassign" is not in the menu.']],
  ["S1-R5"])
C("S1-13", S, "The List row's ⋯ shows only on pointing or focus on a desktop",
  [WO_EDIT, WIDE, cust(), wo()],
  OPEN + ["Move the mouse pointer away from the row.", "Point at the row.", "Click the ⋯ in the row's last column.",
          "Move the mouse pointer away from the row.", "Press Escape.", "Press Tab until the row's ⋯ has the keyboard focus."],
  OPEN_R + [["The row's last column shows no ⋯."], ["A ⋯ shows in the row's last column."], ["The row's menu opens."],
            ["The ⋯ stays visible while the menu is open."], ["The menu closes."], ["The ⋯ shows while it has the focus."]],
  ["S1-R5"])
C("S1-14", S, "On a tablet the List row's ⋯ always shows",
  [WO_EDIT, "Use a tablet (touch screen) with its browser at least 1024 px wide.", cust(), wo()],
  OPEN,
  OPEN_R[:3] + [["The row shows its ⋯ in the last column without touching the row."]],
  ["S1-R5"])
C("S1-15", S, "Change color on the List opens the dialog for that work order",
  [WO_EDIT, WIDE, cust(), wo()],
  OPEN + [ROW_MENU, CHANGE_COLOR],
  OPEN_R + [["The row's menu opens."],
            ['A dialog titled "Change color" opens.', "The work order's number shows under the title.",
             "The dialog has Save and Cancel buttons."]],
  ["S1-R6", "S2-R1"], pics=fig(3))
for i, st in enumerate(["Invoiced", "Paid", "Declined"]):
    C(f"S1-{16 + i:02d}", S, f"On a {st} work order the menu locks the lead items but not Change color",
      [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A", status=st)],
      OPEN + [ROW_MENU, CHANGE_COLOR],
      OPEN_R + [[f'"Reassign lead technician" and "Add technician" are locked, with the reason "{st} · can\'t be reassigned".',
                 '"Change color" is available.'],
                ['The "Change color" dialog opens for this work order.']],
      ["S1-R7", "S1-R8", "S7-N2"], pics=fig(65) if st == "Invoiced" else [])
C("S1-19", S, "A lead changed from the List menu shows Lead technician changed",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A"), 'Make sure "§ Tech A" has no shift on the Schedule for this work order.'],
  OPEN + [ROW_MENU, 'Click "Reassign lead technician".', 'Pick "§ Tech B".'],
  OPEN_R + [["The row's menu opens."], ["The list of technicians opens."],
            ['A toast reads "Lead technician changed."', 'The row\'s lead technician reads "§ Tech B".',
             "No question about shifts opens."]],
  ["S1-R9", "M16", "S6-N4"], pics=fig(56, 58))
C("S1-20", S, "Unassign from the List menu shows Lead technician removed",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A"), 'Make sure "§ Tech A" has no shift on the Schedule for this work order.'],
  OPEN + [ROW_MENU, 'Click "Unassign".'],
  OPEN_R + [["The row's menu opens."],
            ['A toast reads "Lead technician removed."', "The row shows no lead technician."]],
  ["S1-R9", "M17"], pics=fig(59))
C("S1-21", S, "Without Work orders Create & Edit the List rows have no ⋯ menu",
  [signin(WOV, lacks=WOE), WIDE, cust(), wo()],
  OPEN + ["Point at the work order's row."],
  OPEN_R + [["The row shows no ⋯ in its last column."]],
  ["S1-N1", "S7-N1", "KD-PERM"])
C("S1-22", S, "An imported work order has no ⋯ menu and no color on the List",
  [WO_EDIT, WIDE,
   "Use a work order that was imported into ShopView (brought in by a data import rather than created in the app); note its number."],
  [OPEN_WO, CLICK_ALL, LIST, "Type the imported work order's number in Search.", "Point at the work order's row."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ["Only the imported work order is listed."],
   ["The row shows no ⋯ in its last column.", "The row has no colored stripe and no tint."]],
  ["S1-N2"])
C("S1-23", S, "A color set by another user shows on the List after a reload",
  [WO_EDIT, WIDE, cust(), wo(),
   "Have a second user whose role has Work orders → Create & Edit, signed in at this location in another browser."],
  OPEN + ["In the other browser, as the second user, open this work order's ⋯ menu on the List.", CHANGE_COLOR, "Click Brown.", SAVE,
          "In your browser, look at the work order's row without reloading.", RELOAD],
  OPEN_R + [["The other browser shows the row's menu."], ['The "Change color" dialog opens there.'], ["Brown carries the check."],
            ['The other browser shows "Color updated."'],
            ["The row still has no colored stripe: the change is not pushed to your screen."],
            ["The row now shows a brown stripe and a light brown tint."]],
  ["S1-E1"])
