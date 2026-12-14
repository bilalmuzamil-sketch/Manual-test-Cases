"""Story 5 - Schedule: Sync colors with work orders (SV-13655)."""
from wsr_lib import C, fig, NOT_TESTABLE, PO_HOLD
from common import *

S = "S5"
OFF = "Turn off your computer's network connection (for example switch Wi-Fi off)."
SYNC_ON_AFTER = 'After the shifts above exist, turn "Sync colors with work orders" on in the Schedule\'s View options.'
WO1 = lambda desc="": wo(desc, lines=1, lead="A")
def shifts(spec):
    return f'Have shifts for this work order on § Tech A\'s Schedule row, each booked for the entire work order at 12:00 noon, on these days: {spec}.'
OPEN_LIST = [OPEN_WO, CLICK_ALL, LIST, SEARCH, ROW_MENU, CHANGE_COLOR]
OPEN_LIST_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
               ['Only the work order of "§ Customer" is listed.'], ["The row's menu opens."], ['The "Change color" dialog opens.']]
DAY = ["Click Day in the Schedule toolbar.", "Click the back arrow next to Today once, to go to yesterday.",
       "Click the forward arrow twice, to go to tomorrow."]
OPEN_SHIFT = "Click the work order's shift to open it."
COLOR_LIST = "Open the shift's color list."

C("S5-01", S, "View options has Sync colors with work orders, off at a location never changed",
  [ALL, WIDE, "Use a location where nobody has ever changed the Sync colors with work orders setting (for example a new test location)."],
  [SCHED, VIEWOPT],
  [["The Schedule opens."],
   ['View options shows a toggle "Sync colors with work orders" with the caption "Changing a color on the schedule or on a work order updates the other."',
    "The toggle is off."]],
  ["S5-R1", "S5-R2", "S10-R8"], pics=fig(35))
C("S5-02", S, "Turning Sync on shows at once and is kept after a reload",
  [ALL, WIDE, sync(False)],
  [SCHED, VIEWOPT, 'Turn on "Sync colors with work orders".', RELOAD, VIEWOPT],
  [["The Schedule opens."], ["The toggle is off."], ["The toggle is on at once."], ["The Schedule reloads."], ["The toggle is still on."]],
  ["S5-R2", "S5-R3"], pics=fig(36))
C("S5-03", S, "Another user gets the Sync setting within about a minute",
  [ALL, WIDE, sync(False),
   "Have a second user whose role has Schedule → View, signed in at this location in another browser, with the Schedule open there."],
  [SCHED, VIEWOPT, 'Turn on "Sync colors with work orders".', "In the other browser, open View options without reloading.",
   "In the other browser, click Work Orders in the top menu.", "Wait one minute.", "In the other browser, click Schedule in the top menu.",
   "In the other browser, open View options."],
  [["The Schedule opens."], ["The toggle is off."], ["The toggle is on."],
   ["The other browser may still show the toggle off: the change is not pushed live."], ["Work Orders opens there."], ["A minute passes."],
   ["The Schedule opens there."], ['The toggle reads on in the other browser.']],
  ["S5-R3"])
C("S5-04", S, "The Sync setting belongs to one location only",
  [ALL, WIDE, sync(False), "Have a second location you can switch to, with Sync colors with work orders off there."],
  [SCHED, VIEWOPT, 'Turn on "Sync colors with work orders".', "Switch to the second location.", VIEWOPT],
  [["The Schedule opens."], ["The toggle is off."], ["The toggle is on."], ["The second location's Schedule shows."],
   ["The toggle is off at the second location."]],
  ["S5-R2"])
C("S5-05", S, "With Sync on a work order color change recolors its shifts from today on",
  [ALL, WIDE, TZ, cust(), techs("A"), WO1(), sync(False),
   shifts("yesterday, today, tomorrow, and one about three months from today, each colored Orange with the shift's color list"),
   SYNC_ON_AFTER],
  OPEN_LIST + ["Click Red.", SAVE, SCHED] + DAY + ["Click Month in the Schedule toolbar.", "Use the forward arrow to go to the month about three months ahead."],
  OPEN_LIST_R + [["Red carries the check."], ['A toast reads "Color updated."'], ["The Schedule opens on today: the shift today at noon is Red."],
                 ["Day view shows today."], ["Yesterday's noon shift is still Orange: it started before today."],
                 ["Tomorrow's noon shift is Red."], ["Month view shows."], ["The shift about three months ahead is Red: there is no forward limit."]],
  ["S5-R4", "S5-E3", "KD-NOBACKFILL"], pics=fig(40, 41, 42))
C("S5-06", S, "At a location with no time zone, today is the UTC date",
  [ALL, WIDE, "Use a location whose time zone setting is empty.", cust(), techs("A"), WO1(), sync(False),
   shifts("yesterday and tomorrow by the UTC date, each colored Orange (book them at 12:00 noon UTC, the control record of the day boundary)"),
   SYNC_ON_AFTER],
  OPEN_LIST + ["Click Green.", SAVE, SCHED] + DAY,
  OPEN_LIST_R + [["Green carries the check."], ['A toast reads "Color updated."'], ["The Schedule opens."], ["Day view shows."],
                 ["The shift dated yesterday by UTC is still Orange."], ["The shift dated tomorrow by UTC is Green."]],
  ["S5-R4"])
C("S5-07", S, "With Sync on a shift recolor sets the work order and its later shifts",
  [ALL, WIDE, TZ, cust(), techs("A"), WO1("colored Orange (set with Change color)"), sync(False),
   shifts("yesterday, today and tomorrow, each colored Orange"), SYNC_ON_AFTER],
  [SCHED, OPEN_SHIFT, COLOR_LIST, "Pick Red."] + DAY + [OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens on today."], ["The shift card for today opens."], ["The color list opens."],
   ['A toast reads "Shift color updated." with Undo.', "The shift for today is Red."], ["Day view shows today."],
   ["Yesterday's shift is still Orange."], ["Tomorrow's shift is Red."], ["The Work Orders screen opens."], ["All work orders are listed."],
   ["The List shows."], ["The work order's row shows a red stripe: the work order is Red."]],
  ["S5-R5", "S5-R12", "M2", "S5-E3"], pics=fig(38, 39, 43))
C("S5-08", S, "With Sync on a new shift takes the work order's color",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Purple (set with Change color)"), sync(True),
   "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Drag the work order's card from the Schedule sidebar.", "Drop it onto § Tech A's cell for tomorrow."],
  [["The Schedule opens."], ["The card moves with the pointer."], ["A shift for the work order is booked on § Tech A's row.", "The new shift is Purple."]],
  ["S5-R6", "S6-E2"])
C("S5-09", S, "With Sync on setting a shift to No color sets its work order to No color",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Blue (set with Change color)"), sync(True),
   shifts("tomorrow, colored Blue")],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", OPEN_SHIFT, COLOR_LIST, 'Pick "No color".', OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift card opens."], ['The list shows "No color" first.'],
   ['A toast reads "Shift color updated."', "The shift shows on the plain white surface with a thin outline and a gray left edge."],
   ["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ["The work order's row has no stripe and no tint."]],
  ["S5-R7", "S5-R11", "CC-NOSHIFT"])
C("S5-10", S, "Turning Sync on recolors nothing that already exists",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Red (set with Change color)"), sync(False),
   shifts("tomorrow, colored Blue")],
  [SCHED, VIEWOPT, 'Turn on "Sync colors with work orders".', "Go to tomorrow with the forward arrow next to Today.", OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["The toggle is off."], ["The toggle is on."], ["Tomorrow's shift is still Blue."], ["The Work Orders screen opens."],
   ["All work orders are listed."], ["The List shows."], ["The work order's row still shows a red stripe."]],
  ["S5-R8"])
C("S5-11", S, "Turning Sync off recolors nothing and stops the link",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Red (set with Change color)"), sync(True),
   shifts("tomorrow, colored Red")],
  [SCHED, VIEWOPT, 'Turn off "Sync colors with work orders".', "Go to tomorrow with the forward arrow next to Today.",
   OPEN_SHIFT, COLOR_LIST, "Pick Green.", OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["The toggle is on."], ["The toggle is off."], ["Tomorrow's shift is still Red."], ["The shift card opens."],
   ["The color list opens."], ['A toast reads "Shift color updated."', "The shift is Green."], ["The Work Orders screen opens."],
   ["All work orders are listed."], ["The List shows."], ["The work order's row still shows a red stripe."]],
  ["S5-R8"])
C("S5-12", S, "With Sync off a new shift from a colored work order is No color",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Purple (set with Change color)"), sync(False),
   "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Drag the work order's card from the Schedule sidebar.", "Drop it onto § Tech A's cell for tomorrow."],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ["A shift for the work order is booked.", "The shift is No color: the plain white surface with a thin outline and a gray left edge, not Blue and not Purple."]],
  ["S5-R9", "S10-R10", "CC-NOSHIFT"])
C("S5-13", S, "A work order made from a Schedule cell's New Work Order books a No color shift",
  [ALL, WIDE, TZ, cust(), techs("A"), sync(True)],
  [SCHED, "Click § Tech A's cell for tomorrow.", "Click New Work Order in the cell's menu.", 'Pick "§ Customer" as the customer.',
   "Finish creating the work order."],
  [["The Schedule opens."], ["The cell's menu opens."], ["The New Work Order form opens."], ['"§ Customer" is the customer.'],
   ["The work order is created.", "A shift for it is booked in § Tech A's cell for tomorrow.",
    "The shift is No color: the plain white surface with a thin outline and a gray left edge."]],
  ["S5-R10"])
C("S5-14", S, "A shift's color list shows No color first, then the shop's order and names",
  [ALL, WIDE, cust(), techs("A"), WO1(), shifts("tomorrow"),
   "Change the color order so Red is first: drag Red by its handle to the top of the Change color list.",
   'Rename Red to "Rush" in the Change color list.'],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", OPEN_SHIFT, COLOR_LIST],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift card opens."],
   ['The list shows "No color" first, then "Rush" (Red), then Blue, Green, Yellow, Purple, Orange, Pink, Gray, Brown, Light Blue.',
    "The list stays inside the window."]],
  ["S5-R11", "S2-R11", "S2-R15"], pics=fig(39))
C("S5-15", S, "With Sync on Undo puts back the shift, the work order and its other shifts",
  [ALL, WIDE, TZ, cust(), techs("A"), WO1("colored Orange (set with Change color)"), sync(False),
   shifts("today and tomorrow, each colored Orange"), SYNC_ON_AFTER],
  [SCHED, OPEN_SHIFT, COLOR_LIST, "Pick Red.", "Click Undo in the toast.", "Go to tomorrow with the forward arrow next to Today.",
   OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens on today."], ["The shift card for today opens."], ["The color list opens."],
   ['A toast reads "Shift color updated." with Undo.', "The shift for today is Red."],
   ["The toast closes.", "The shift for today is Orange again."], ["Tomorrow's shift is Orange."], ["The Work Orders screen opens."],
   ["All work orders are listed."], ["The List shows."], ["The work order's row shows an orange stripe again."]],
  ["S5-R12a", "S5-R12"], pics=fig(43, 44, 45, 46))
C("S5-16", S, "With Sync off Undo puts back only the shift's color",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Gray (set with Change color)"), sync(False), shifts("tomorrow, colored Gray")],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", OPEN_SHIFT, COLOR_LIST, "Pick Brown.", "Click Undo in the toast."],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift card opens."], ["The color list opens."],
   ['A toast reads "Shift color updated." with Undo.', "The shift is Brown."], ["The shift is Gray again."]],
  ["S5-R12a"])
C("S5-17", S, "A shift's open color list stays inside the window",
  [ALL, "Use a desktop browser window about 1024 px wide and only about 700 px tall.", cust(), techs("A"), WO1(),
   'Have a shift for this work order on § Tech A\'s row late in the day (for example 4:00 PM), so it shows near the bottom of Day view.'],
  [SCHED, "Click Day in the Schedule toolbar.", "Scroll down until the shift is near the bottom of the window.", OPEN_SHIFT, COLOR_LIST,
   "Scroll inside the color list."],
  [["The Schedule opens."], ["Day view shows."], ["The shift is near the bottom of the window."], ["The shift card opens."],
   ["The whole list is inside the window: it keeps about 8 px clear of the app header and of the window's bottom edge.",
    "It stays attached to the color field."],
   ["If the list is taller than the room, it scrolls and every color can be reached."]],
  ["S5-R13"])
C("S5-18", S, "The event form's color list stays inside the window",
  [ALL, "Use a desktop browser window about 1024 px wide and only about 700 px tall."],
  [SCHED, "Click Day in the Schedule toolbar.", "Start a new event in a technician's cell late in the day.", "Open the event form's color list."],
  [["The Schedule opens."], ["Day view shows."], ["The event form opens."],
   ["The whole list is inside the window, about 8 px clear of the app header and the window's bottom edge, attached to its field, and it scrolls if taller than the room."]],
  ["S5-R13"])
C("S5-19", S, "Without App Settings the Sync toggle is disabled and says Set by your manager",
  [signin(SCV, SCE, lacks=SET), WIDE],
  [SCHED, VIEWOPT, 'Click the "Sync colors with work orders" toggle.'],
  [["The Schedule opens."], ['The toggle is disabled.', 'Under the caption it reads "Set by your manager".'], ["The toggle does not change."]],
  ["S5-N1", "M4", "KD-PERM"], pics=fig(37))
C("S5-20", S, "With Sync on a user without Schedule Create & Edit changes only the work order",
  [signin(WOV, WOE, SCV, lacks=SCE), WIDE, cust(), techs("A"), WO1("colored Orange (set with Change color)"), sync(True),
   shifts("tomorrow, colored Orange (booked by another user who has Schedule → Create & Edit)")],
  OPEN_LIST + ["Click Red.", SAVE, SCHED, "Go to tomorrow with the forward arrow next to Today."],
  OPEN_LIST_R + [["Red carries the check."], ['A toast reads "Color updated."', "The row shows a red stripe."], ["The Schedule opens."],
                 ["Tomorrow's shift is still Orange."]],
  ["S5-N2"])
C("S5-21", S, "With Sync on a user without Work orders Create & Edit changes only the shift",
  [signin(WOV, SCV, SCE, lacks=WOE), WIDE, cust(), techs("A"), WO1("colored Orange (set with Change color by another user)"), sync(True),
   shifts("tomorrow, colored Orange")],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", OPEN_SHIFT, COLOR_LIST, "Pick Green.", OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift card opens."], ["The color list opens."],
   ['A toast reads "Shift color updated."', "The shift is Green."], ["The Work Orders screen opens."], ["All work orders are listed."],
   ["The List shows."], ["The work order's row still shows an orange stripe."]],
  ["S5-N3"])
C("S5-22", S, "With Sync on a user without Work orders View books No color shifts",
  [signin(SCV, SCE, lacks=WOV), WIDE, cust(), techs("A"), wo("colored Purple (set with Change color by another user)", lead="A"), sync(True),
   "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Drag the work order's card from the Schedule sidebar.", "Drop it onto § Tech A's cell for tomorrow.", 'Click "Schedule shift only".',
   "Click the Create button on the drop card."],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ['The "Schedule work order" card opens (this user cannot read the work order\'s lead, so the lead question is asked).'], ["The drop card opens."],
   ["A shift is booked.", "The shift is No color: the plain white surface with a thin outline and a gray left edge, not Purple."]],
  ["S5-N4", "S6-E3"])
C("S5-23", S, "With Sync on events never take or give a work order color",
  [ALL, WIDE, cust(), techs("A"), WO1("colored Purple (set with Change color)"), sync(True),
   'Have an event (not a shift) on § Tech A\'s row tomorrow, named "§ Event", colored Gray.'],
  OPEN_LIST + ["Click Red.", SAVE, SCHED, "Go to tomorrow with the forward arrow next to Today.", 'Click "§ Event" to open it.',
               "Change the event's color to Green.", "Save the event.", OPEN_WO, CLICK_ALL, LIST, SEARCH],
  OPEN_LIST_R + [["Red carries the check."], ['A toast reads "Color updated."'], ["The Schedule opens."], ['"§ Event" is still Gray.'],
                 ["The event form opens."], ["The event's color shows Green."], ["The event is Green."], ["The Work Orders screen opens."],
                 ["All work orders are listed."], ["The List shows."], ["The work order's row still shows a red stripe."]],
  ["S5-N5"])
C("S5-24", S, "A shift moved back from the unscheduled list keeps its own color",
  [ALL, WIDE, cust(), techs("A"), WO1(), sync(False), shifts("tomorrow, colored Green"),
   "Move that shift to the Schedule's unscheduled list.",
   "Set the work order's color to Red with Change color.", 'Then turn "Sync colors with work orders" on in View options.'],
  [SCHED, "Drag the shift out of the unscheduled list.", "Drop it onto § Tech A's cell for tomorrow."],
  [["The Schedule opens."], ["The shift moves with the pointer."],
   ["The shift is placed.", "It is still Green: it does not take the work order's Red.", "No question about the lead opens."]],
  ["S5-E1", "S6-N3"])
C("S5-25", S, "With Sync on line shifts change color like whole-work-order shifts",
  [ALL, WIDE, cust(), techs("A"), wo("", lines=2, lead="A"), sync(False),
   'Have a shift for § Tech A tomorrow at 12:00 noon covering only "§ Line 1" (booked with Choose lines), colored Orange.',
   SYNC_ON_AFTER],
  OPEN_LIST + ["Click Pink.", SAVE, SCHED, "Go to tomorrow with the forward arrow next to Today."],
  OPEN_LIST_R + [["Pink carries the check."], ['A toast reads "Color updated."'], ["The Schedule opens."], ["The line shift is Pink."]],
  ["S5-E2"])
C("S5-26", S, "With Sync on recoloring a past shift also sets the work order and later shifts",
  [ALL, WIDE, TZ, cust(), techs("A"), WO1("colored Orange (set with Change color)"), sync(False),
   shifts("two days ago, yesterday and tomorrow, each colored Orange"), SYNC_ON_AFTER],
  [SCHED, "Click Day in the Schedule toolbar.", "Click the back arrow next to Today once, to go to yesterday.", OPEN_SHIFT, COLOR_LIST,
   "Pick Red.", "Click the back arrow once more, to go to two days ago.", "Click the forward arrow three times, to go to tomorrow.",
   OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["Day view shows today."], ["Yesterday shows."], ["Yesterday's shift card opens."], ["The color list opens."],
   ['A toast reads "Shift color updated."', "Yesterday's shift is Red."], ["The shift two days ago is still Orange."],
   ["Tomorrow's shift is Red."], ["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
   ["The work order's row shows a red stripe."]],
  ["S5-E3a", "S5-E3"])
C("S5-27", S, "A user limited to their own Schedule row recolors only their own shifts",
  [signin(WOV, WOE, SCV, SCE) .replace(", at the test location.", ", and whose role limits them to their own row on the Schedule, at the test location."),
   "This user is the technician \"§ Tech A\" (signs in as that staff member).", WIDE, cust(), techs("B"),
   wo("colored Orange (set with Change color)", lines=1, lead="A"), sync(False),
   'Have two shifts for this work order tomorrow at 12:00 noon, both colored Orange: one on § Tech A\'s row and one on § Tech B\'s row.',
   SYNC_ON_AFTER],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", "Click your own shift to open it.", COLOR_LIST, "Pick Red."],
  [["The Schedule opens."], ["Tomorrow shows."], ["Your shift card opens."], ["The color list opens."],
   ['A toast reads "Shift color updated."', "Your shift is Red.", "§ Tech B's shift is still Orange."]],
  ["S5-E4"])
C("S5-28", S, "If the Sync setting cannot be saved the toggle goes back",
  [ALL, WIDE, sync(False)],
  [SCHED, VIEWOPT, OFF, 'Turn on "Sync colors with work orders".'],
  [["The Schedule opens."], ["The toggle is off."], ["The computer is offline."],
   ["The app's standard error toast shows.", "The toggle goes back to off."]],
  ["EH-S5-1"])
NOT_TESTABLE["EH-S5-2"] = ("needs the shift recolor to fail after the work order's color has already saved, inside one action; a manual tester "
                           "cannot make only the second save fail. For the developers' or the automation owner's check.")
NOT_TESTABLE["EH-S5-3"] = ("needs the location's Sync setting to fail to load while the Schedule loads; a manual tester cannot make only that read "
                           "fail. For the developers' or the automation owner's check.")

# ---- Rule 147 (14 Dec 2026): saving the color that is already set, with Sync on ------------------------------------------------
C("S5-29", S, "With Sync on re-picking a shift's own color brings its work order in step",
  [ALL, WIDE, TZ, cust(), techs("A"), WO1("colored Blue (set with Change color)"), sync(False),
   shifts("tomorrow and the day after tomorrow, each colored Red with the shift's color list"), SYNC_ON_AFTER],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", OPEN_SHIFT, COLOR_LIST, "Pick Red.", OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["Tomorrow shows: the shift is Red."], ["The shift card opens."], ["The color list opens with Red picked."],
   ["No error toast shows.", "The shift is still Red."], ["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."],
   ["The work order's row shows a red stripe: picking the shift's color again set the work order to Red."]],
  ["S5-R5", "S5-R12"], marker=PO_HOLD(8), held=True)
C("S5-30", S, "With Sync on saving a work order's own color recolors its later shifts",
  [ALL, WIDE, TZ, cust(), techs("A"), WO1("colored Blue (set with Change color)"), sync(False),
   shifts("tomorrow, colored Red with the shift's color list"), SYNC_ON_AFTER],
  OPEN_LIST + [SAVE, SCHED, "Go to tomorrow with the forward arrow next to Today."],
  OPEN_LIST_R + [["The dialog closes with no message.", "The row still shows a blue stripe."], ["The Schedule opens."],
                 ["Tomorrow's shift for this work order is Blue: saving the work order's color again brought its shift in step."]],
  ["S5-R4", "S2-R4"], marker=PO_HOLD(8), held=True)
