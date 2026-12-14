"""Story 7 - Add technician (SV-13657)."""
from wsr_lib import C, fig, NOT_TESTABLE, PO_HOLD
from common import *

S = "S7"
OFF = "Turn off your computer's network connection (for example switch Wi-Fi off)."
ON = "Turn the network connection back on."
OL = [OPEN_WO, CLICK_ALL, LIST, SEARCH, ROW_MENU]
OL_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['Only the work order of "§ Customer" is listed.'],
        ["The row's menu opens."]]
ADD = 'Click "Add technician".'
CONFIRM = "Click the confirm button at the bottom of the dialog."
OPEN_WO_PAGE = 'Open the work order of "§ Customer".'
LINES = "Look at the technicians on each line."
SAVE_LINE = "Click Save on the line."
OTHER = ("Have a second user whose role has Work orders → Create & Edit, signed in at this location in another browser, with this work order's "
         "Add technician dialog open there.")

C("S7-01", S, "Add technician from the List opens a dialog with the number and customer",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A")],
  OL + [ADD],
  OL_R + [['A dialog titled "Add technician" opens.', 'Under the title it reads the work order number, " · ", then "§ Customer".',
           'It has a "Search technicians" field and a list of technicians.']],
  ["S7-R1", "S7-R2"], pics=fig(67))
C("S7-02", S, "Add technician opens from a Board View card",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A")],
  [OPEN_WO, CLICK_ALL, BOARD, SEARCH, CARD_MENU, ADD],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["Board View shows."], ['Only the card of "§ Customer" shows.'],
   ["The card's menu opens."], ['The "Add technician" dialog opens with the work order number and "§ Customer" under the title.']],
  ["S7-R1"], pics=fig(66))
C("S7-03", S, "Add technician opens from a Tech View row",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A")],
  [OPEN_WO, CLICK_ALL, TECH, SEARCH, TROW_MENU, ADD],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["Tech View shows."], ['Only the row of "§ Customer" shows.'],
   ["The row's menu opens."], ['The "Add technician" dialog opens with the work order number and "§ Customer" under the title.']],
  ["S7-R1"])
C("S7-04", S, "The dialog offers the technicians the lead list offers, minus deactivated ones",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A"),
   'After "§ Tech C" exists, deactivate that staff member, so they can no longer be assigned.'],
  OL + ['Click "Reassign lead technician".', "Press Escape.", ROW_MENU, ADD],
  OL_R + [['The lead technician list opens, listing "§ Tech B" and not "§ Tech C".'], ["The list closes."], ["The row's menu opens."],
          ['The "Add technician" list holds the same technicians as the lead list.', '"§ Tech B" is listed.', '"§ Tech C" is not listed.']],
  ["S7-R2"])
C("S7-05", S, "A technician search with no match says so",
  [WO_EDIT, WIDE, cust(), techs("A"), wo(lead="A"), 'Make sure no staff member\'s name contains "zzqx".'],
  OL + [ADD, 'Type "zzqx" in "Search technicians".'],
  OL_R + [['The "Add technician" dialog opens.'], ['The list reads "No technicians match “zzqx”."']],
  ["S7-R2a", "M22"], pics=fig(71))
C("S7-06", S, "With no technician to offer the list says No technicians to assign",
  [WO_EDIT, WIDE, "Use a test location that has no technician at all (no active staff member with Time Clock on and a Role other than Office User or Time Clock User).",
   cust(), wo()],
  OL + [ADD],
  OL_R + [['The "Add technician" dialog opens.', 'The list reads "No technicians to assign."']],
  ["S7-R2a", "M23"], pics=fig(72))
C("S7-07", S, "Clicking a technician checks and unchecks them, and Space and Enter do too",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A")],
  OL + [ADD, 'Click "§ Tech B".', 'Click "§ Tech B" again.', 'Press Tab until "§ Tech C" has the keyboard focus.', "Press Space.", "Press Enter."],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked and the dialog stays open."], ["§ Tech B is unchecked."],
          ["§ Tech C has the focus."], ["§ Tech C is checked."], ["§ Tech C is unchecked and the dialog stays open."]],
  ["S7-R3"])
C("S7-08", S, "The confirm button counts the checked technicians",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A")],
  OL + [ADD, 'Click "§ Tech B".', 'Click "§ Tech C".'],
  OL_R + [['The confirm button reads "Add technicians" and is disabled.'], ['The button reads "Add 1 technician".'],
          ['The button reads "Add 2 technicians".']],
  ["S7-R4", "UFS-TITLE"], pics=fig(68))
C("S7-09", S, "The lead and a technician on every open line show grayed out",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A"), 'Put "§ Tech B" on both "§ Line 1" and "§ Line 2" as a line technician.'],
  OL + [ADD, 'Click "§ Tech A".', 'Click "§ Tech B".'],
  OL_R + [['"§ Tech A" shows grayed out, marked "Lead".', '"§ Tech B" shows grayed out, marked "On all lines".', '"§ Tech C" can be checked.'],
          ["§ Tech A cannot be checked."], ["§ Tech B cannot be checked."]],
  ["S7-R5", "S7-R6"], pics=fig(67))
C("S7-10", S, "Adding one technician puts them on every open line only",
  [WO_EDIT, WIDE, cust(), techs("A", "B"),
   'Have a work order for "§ Customer" in Approved status, led by "§ Tech A", with four lines: "§ Line 1" and "§ Line 2" approved and open, "§ Line 3" complete, "§ Line 4" declined.'],
  OL + [ADD, 'Click "§ Tech B".', CONFIRM, OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ['The button reads "Add 1 technician".'],
          ['One toast reads "Added § Tech B to 2 lines."', "The dialog closes."], ["The work order opens.", 'Lead Technician still reads "§ Tech A".'],
          ["§ Line 1 and § Line 2 show § Tech B.", "§ Line 3 (complete) and § Line 4 (declined) do not show § Tech B: they are unchanged."]],
  ["S7-R7", "S7-R8", "S7-R9", "S7-N3", "M10"], pics=fig(69))
C("S7-11", S, "Two technicians are added in the order they were checked",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A")],
  OL + [ADD, 'Click "§ Tech C".', 'Click "§ Tech B".', CONFIRM, OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech C is checked."], ['The button reads "Add 2 technicians".'],
          ['One toast reads "Added § Tech C and § Tech B to 2 lines." (the two names may show in either order)'], ["The work order opens."],
          ["On each line § Tech C is listed before § Tech B."]],
  ["S7-R7", "M10"], pics=fig(68, 69))
C("S7-12", S, "Adding three technicians to a one-line work order counts them",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C", "D"), wo(lines=1, lead="A")],
  OL + [ADD, 'Click "§ Tech B".', 'Click "§ Tech C".', 'Click "§ Tech D".', CONFIRM],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked."], ["§ Tech C is checked."], ['The button reads "Add 3 technicians".'],
          ['One toast reads "Added 3 technicians to 1 line."']],
  ["M10", "S7-R9"])
C("S7-13", S, "A technician already on some lines is added to the rest and the toast says so",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A", lines=3), 'Put "§ Tech B" on "§ Line 1" as a line technician.'],
  OL + [ADD, 'Click "§ Tech B".', CONFIRM, OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked."], ['One toast reads "Added § Tech B to 2 lines. Already on 1 line."'],
          ["The work order opens."], ["§ Tech B shows once on each of § Line 1, § Line 2 and § Line 3."]],
  ["M11", "S7-R7"])
for i, (names, toast) in enumerate([(["B"], "§ Tech B is already on every open line."),
                                    (["B", "C"], "§ Tech B and § Tech C are already on every open line."),
                                    (["B", "C", "D"], "3 technicians are already on every open line.")]):
    lets = ["A"] + names
    C(f"S7-{14 + i}", S, f"Checked technicians another user added first are dropped ({len(names)} named)",
      [WO_EDIT, WIDE, cust(), techs(*lets), wo(lead="A"), OTHER],
      OL + [ADD] + [f'Click "§ Tech {n}".' for n in names] +
      [f'In the other browser, as the second user, click "§ Tech {n}".' for n in names] +
      ["In the other browser, click the confirm button.", "In your browser, " + CONFIRM[0].lower() + CONFIRM[1:]],
      OL_R + [['The "Add technician" dialog opens.']] + [[f"§ Tech {n} is checked."] for n in names] +
      [[f"§ Tech {n} is checked there."] for n in names] + [["The other browser's toast confirms the technicians were added."],
       [f'One toast reads "{toast}"', "No line is changed twice."]],
      ["S7-E3", "M12"])
C("S7-17", S, "A technician another user added since opening is kept on the line",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A"), OTHER],
  OL + [ADD, 'Click "§ Tech B".', 'In the other browser, as the second user, click "§ Tech C".', "In the other browser, click the confirm button.",
        "In your browser, click the confirm button at the bottom of the dialog.", OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked."], ["§ Tech C is checked there."],
          ['The other browser shows "Added § Tech C to 2 lines."'], ['Your toast reads "Added § Tech B to 2 lines."'], ["The work order opens."],
          ["Both lines show § Tech C and § Tech B: the other user's change was kept."]],
  ["S7-E2", "M10"])
C("S7-18", S, "A work order with no open lines says so and changes nothing",
  [WO_EDIT, WIDE, cust(), techs("A", "B"),
   'Have a work order for "§ Customer" in Approved status, led by "§ Tech A", whose two lines are both complete.'],
  OL + [ADD, 'Click "§ Tech B".', CONFIRM, OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked."],
          ['A message reads "This work order has no open lines to add a technician to."'], ["The work order opens."],
          ["Neither line shows § Tech B."]],
  ["S7-E1", "M13"], pics=fig(74))
C("S7-19", S, "A save that would put more than 50 technicians on a line is refused",
  [WO_EDIT, WIDE, cust(), "Have 51 technicians at this location named \"§ Tech 01\" to \"§ Tech 51\" (active staff with Time Clock on and a Role other than Office User or Time Clock User).",
   'Have a work order for "§ Customer" in Approved status, led by "§ Tech 01", with one approved line "§ Line 1" that already has 49 technicians: § Tech 01 to § Tech 49.'],
  OL + [ADD, 'Click "§ Tech 50".', 'Click "§ Tech 51".', CONFIRM, OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech 50 is checked."], ["§ Tech 51 is checked."],
          ['An error toast reads "A line can have at most 50 technicians."', "The dialog stays open."], ["The work order opens."],
          ["§ Line 1 still has 49 technicians: neither § Tech 50 nor § Tech 51 was added."]],
  ["S7-E4", "M14", "S7-R7"])
C("S7-20", S, "Cancel and the X close the dialog and save nothing",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A")],
  OL + [ADD, 'Click "§ Tech B".', "Click Cancel.", ROW_MENU, ADD, 'Click "§ Tech B".', "Click the X at the top of the dialog.", OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked."], ["The dialog closes and no toast shows."], ["The row's menu opens."],
          ["The dialog opens again with nobody checked."], ["§ Tech B is checked."], ["The dialog closes and no toast shows."], ["The work order opens."],
          ["Neither line shows § Tech B."]],
  ["S7-R10"])
C("S7-21", S, "If technicians cannot load the dialog offers Retry",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A")],
  OL + [OFF, ADD, ON, "Click Retry."],
  OL_R + [["The computer is offline."], ['The dialog reads "Couldn\'t load technicians." with a "Retry" button.',
                                                     "The app's standard red error toast shows at the bottom right as well."], ["The computer is online."],
          ["The list of technicians loads."]],
  ["EH-S7-1", "M15"], pics=fig(73))
C("S7-22", S, "If saving fails no line changes and the checks are kept",
  [WO_EDIT, WIDE, cust(), techs("A", "B", "C"), wo(lead="A")],
  OL + [ADD, 'Click "§ Tech B".', 'Click "§ Tech C".', OFF, CONFIRM, ON, OPEN_WO_PAGE, LINES],
  OL_R + [['The "Add technician" dialog opens.'], ["§ Tech B is checked."], ["§ Tech C is checked."], ["The computer is offline."],
          ["The app's standard error toast shows.", "The dialog stays open with § Tech B and § Tech C still checked."], ["The computer is online."],
          ["The work order opens."], ["Neither line shows § Tech B or § Tech C: nothing was saved."]],
  ["EH-S7-2"])
NOT_TESTABLE["M21"] = ("the loading spinner shows only while the technician list is on its way, which a manual tester cannot hold open; the design "
                       "shows it by holding the request in a test browser. For the developers' or the automation owner's check.")

# ---- Rule 147 (14 Dec 2026): the way back from Add technician ------------------------------------------------------------------
C("S7-23", S, "A technician added with Add technician can be taken off a line again",
  [WO_EDIT, WIDE, cust(), techs("A", "B"), wo(lead="A"), 'Add "§ Tech B" to the work order with "Add technician", so § Tech B is on both lines.'],
  [OPEN_WO_PAGE, "Click § Line 1 to open it.", "Click the X on § Tech B in Technicians.", SAVE_LINE, LINES],
  [["The work order opens.", "§ Line 1 and § Line 2 show § Tech B."], ["The line opens.", "Technicians shows § Tech B."],
   ["§ Tech B is gone from Technicians."], ["The line closes.", "No error toast shows."],
   ["§ Line 1 no longer shows § Tech B.", "§ Line 2 still shows § Tech B.", 'Lead Technician still reads "§ Tech A".']],
  ["S7-R7", "S7-R8"], marker=PO_HOLD(9), held=True)
