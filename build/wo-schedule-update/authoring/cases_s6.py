"""Story 6 - Lead technician both ways (SV-13656), with the SV-9529 decision lines that the PRD carries."""
from wsr_lib import C, fig, NOT_TESTABLE, PO_HOLD
from common import *

S = "S6"
NOTE = "Schedule also makes § Tech B the work order’s lead technician."
DRAG = "Drag the work order's card from the Schedule sidebar."
DROP_B = "Drop it onto § Tech B's cell for tomorrow."
TOMORROW = "Go to tomorrow with the forward arrow next to Today."
CREATE = "Click the Create button on the drop card."
OPEN_WO_PAGE = 'Open the work order of "§ Customer".'
ASK = ['A card titled "Schedule work order" opens before anything is placed.',
       'It asks "Schedule this work order on § Tech B on …?", with tomorrow\'s day and date where the dots are.',
       f'Under it the note reads "{NOTE}"',
       'Its buttons read "Cancel", "Schedule shift only" and "Schedule".', "No drop card has opened yet."]
def lead_reads(t): return f'The work order\'s Lead Technician reads "§ Tech {t}".'
OB = [OPEN_WO, CLICK_ALL, BOARD, SEARCH]
OB_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["Board View shows."], ['Only the card of "§ Customer" shows.']]
OL = [OPEN_WO, CLICK_ALL, LIST, SEARCH]
OL_R = [["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['Only the work order of "§ Customer" is listed.']]
def upcoming(n, who="A", extra=""):
    when = "tomorrow" if n == 1 else ("tomorrow and the day after tomorrow" if n == 2 else f"on {n} days from tomorrow on")
    return (f'Have {"an upcoming shift" if n == 1 else f"{n} upcoming shifts"} for § Tech {who} on this work order {when}, at 12:00 noon, '
            f'each booked for the entire work order{extra}.')
MOVE_TITLE = 'A question "Move upcoming shifts to § Tech B?" opens.'

# ---- dropping a whole work order on a technician ------------------------------------------------------------------------------
C("S6-01", S, "Dropping a whole work order on a technician asks about the lead first",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Click Day in the Schedule toolbar.", TOMORROW, DRAG, "Drop it onto § Tech B's row."],
  [["The Schedule opens."], ["Day view shows."], ["Tomorrow shows."], ["The card moves with the pointer."], ASK],
  ["S6-R1", "S6-R2", "S6-R3", "S6-R4", "UFS-TITLE"], pics=fig(48))
C("S6-02", S, "Cancel on Schedule work order places nothing",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, DROP_B, "Click Cancel."],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."], ['The "Schedule work order" card opens.'],
   ["The card closes.", "No drop card opens.", "No shift is placed.", "The work order is still in the sidebar."]],
  ["S6-R4", "S6-R1"])
C("S6-03", S, "Schedule on the question books the shift and makes the technician lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, DROP_B, "Click Schedule.", CREATE, OPEN_WO, CLICK_ALL, LIST, SEARCH],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."], ['The "Schedule work order" card opens.'],
   ["The drop card opens."],
   ["A shift is booked on § Tech B's row tomorrow.", "The shift's own message shows first.",
    'Under it a second card reads "§ Tech B is now the lead technician." with an X and no Undo; the two cards do not overlap.'],
   ["The Work Orders screen opens."], ["All work orders are listed."], ["The List shows."], ['The row\'s lead technician reads "§ Tech B".']],
  ["S6-R5", "S6-R6", "M5", "S6-R6a"], pics=fig(50))
C("S6-04", S, "Schedule shift only books the shift and leaves the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, DROP_B, 'Click "Schedule shift only".', CREATE, OPEN_WO_PAGE],
  [["The Schedule opens."], ["The card moves with the pointer."], ['The "Schedule work order" card opens.'], ["The drop card opens."],
   ["A shift is booked on § Tech B's row tomorrow.", "No lead technician message shows."], [lead_reads("A")]],
  ["S6-R5"])
C("S6-05", S, "The lead message closes after 4 seconds, waits while pointed at, and has an X",
  [WO_SCHED, WIDE, cust(), techs("A", "B", "C"),
   'Have two work orders for "§ Customer", each with 2 approved lines and led by "§ Tech A", with no shifts on the Schedule.'],
  [SCHED, "Drag the first work order's card from the Schedule sidebar.", DROP_B, "Click Schedule.", CREATE,
   "Wait 5 seconds without pointing at the messages.", "Drag the second work order's card from the Schedule sidebar.",
   "Drop it onto § Tech C's cell for tomorrow.", "Click Schedule.", CREATE, "Point at the lead technician message and keep pointing for 6 seconds.",
   "Click the message's X."],
  [["The Schedule opens."], ["The card moves with the pointer."], ['The "Schedule work order" card opens.'], ["The drop card opens."],
   ['"§ Tech B is now the lead technician." shows.'], ["The lead technician message has closed by itself."], ["The card moves with the pointer."],
   ['The "Schedule work order" card opens.'], ["The drop card opens."], ['"§ Tech C is now the lead technician." shows.'],
   ["The message stays open while you point at it."], ["The message closes."]],
  ["S6-R6a"])
C("S6-06", S, "Assigning a whole work order from a cell's menu also asks about the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, "Click § Tech B's cell for tomorrow.", 'In the cell\'s menu, pick the work order of "§ Customer".'],
  [["The Schedule opens."], ["The cell's menu opens."], ASK],
  ["S6-R1"])
C("S6-07", S, "Switching the drop card to Choose lines keeps the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, DROP_B, "Click Schedule.", 'Click "Choose lines" on the drop card.', 'Tick "§ Line 1".', CREATE, OPEN_WO_PAGE],
  [["The Schedule opens."], ["The card moves with the pointer."], ['The "Schedule work order" card opens.'], ["The drop card opens."],
   ["The drop card lists the lines."], ['"§ Line 1" is ticked.'],
   ["A shift for § Line 1 is booked on § Tech B's row.", "No lead technician message shows."], [lead_reads("A")]],
  ["S6-R7"])
# ---- moving a shift ------------------------------------------------------------------------------------------------------------
C("S6-08", S, "Moving a whole-work-order shift to another technician asks Reassign shift",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [SCHED, TOMORROW, "Drag § Tech A's shift onto § Tech B's row.", "Click Reassign.", OPEN_WO_PAGE],
  [["The Schedule opens."], ["Tomorrow shows."],
   ['A card titled "Reassign shift" opens.', 'It notes "Reassign also makes § Tech B the work order’s lead technician."',
    'Its buttons read "Cancel", "Reassign shift only" and "Reassign".'],
   ["The shift moves to § Tech B's row.", '"§ Tech B is now the lead technician." shows under the shift\'s message.'], [lead_reads("B")]],
  ["S6-R8", "S6-R9", "M5"], pics=fig(63))
C("S6-09", S, "Reassign shift only moves the shift and leaves the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [SCHED, TOMORROW, "Drag § Tech A's shift onto § Tech B's row.", 'Click "Reassign shift only".', OPEN_WO_PAGE],
  [["The Schedule opens."], ["Tomorrow shows."], ['The "Reassign shift" card opens.'],
   ["The shift moves to § Tech B's row.", "No lead technician message shows."], [lead_reads("A")]],
  ["S6-R8"])
C("S6-10", S, "Moving a work order's series to another technician asks Reassign series",
  [WO_SCHED, WIDE, cust(), techs("A", "B"), wo(lead="A"),
   "Have a shift series for § Tech A on this work order that repeats over several days next week, booked for the entire work order."],
  [SCHED, "Click Week in the Schedule toolbar.", "Go to next week with the forward arrow next to Today.", "Drag the series banner onto § Tech B's row.",
   "Click Cancel."],
  [["The Schedule opens."], ["Week view shows."], ["Next week shows the series on § Tech A's row."],
   ['A card titled "Reassign series" opens.', 'It notes "Reassign also makes § Tech B the work order’s lead technician."',
    'Its buttons include "Cancel" and "Reassign".'],
   ["The card closes and the series stays on § Tech A's row."]],
  ["S6-R8", "S6-R9"], pics=fig(64))
C("S6-11", S, "A shift on every approved line chosen one by one counts as the whole work order",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"),
   'Have a shift for § Tech A on this work order tomorrow at 12:00 noon, booked with "Choose lines" and both lines ticked.'],
  [SCHED, TOMORROW, "Drag § Tech A's shift onto § Tech B's row.", "Click Cancel."],
  [["The Schedule opens."], ["Tomorrow shows."],
   ['A card titled "Reassign shift" opens with the note "Reassign also makes § Tech B the work order’s lead technician."'],
   ["The card closes and the shift stays on § Tech A's row."]],
  ["T-WHOLE", "S6-R8"])
# ---- changing the lead elsewhere: the move prompt ---------------------------------------------------------------------------
C("S6-12", S, "Changing the lead on the work order screen offers to move upcoming shifts",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(2)],
  [OPEN_WO_PAGE, 'Change Lead Technician to "§ Tech B".', "Click Move shifts.", SCHED, TOMORROW],
  [["The work order opens."],
   [MOVE_TITLE,
    'It reads "§ Tech A has 2 upcoming shifts on the Schedule for this work order. Shifts that have started or ended stay with § Tech A."',
    'Its buttons read "Cancel", "Keep shifts" and "Move shifts".'],
   ['A toast reads "Moved 2 upcoming shifts to § Tech B."', lead_reads("B")], ["The Schedule opens."],
   ["Tomorrow's shift for this work order is on § Tech B's row, not § Tech A's."]],
  ["S6-R10", "S6-R11", "S6-R14", "M8"])
C("S6-13", S, "Reassigning the lead from the List menu offers to move one upcoming shift",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  OL + [ROW_MENU, 'Click "Reassign lead technician".', 'Pick "§ Tech B".', "Click Move shifts."],
  OL_R + [["The row's menu opens."], ["The list of technicians opens."],
          [MOVE_TITLE,
           'It reads "§ Tech A has 1 upcoming shift on the Schedule for this work order. Shifts that have started or ended stay with § Tech A."'],
          ['A toast reads "Lead technician changed."', 'Then a toast reads "Moved 1 upcoming shift to § Tech B."',
           'The row\'s lead technician reads "§ Tech B".']],
  ["S6-R10", "S6-R11", "S6-R14", "M8", "S1-R9"], pics=fig(56, 57, 58))
C("S6-14", S, "Moving a Board card to another technician offers to move upcoming shifts",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  OB + ["Drag the card from § Tech A's column into § Tech B's column.", "Click Move shifts.", SCHED, TOMORROW],
  OB_R + [[MOVE_TITLE, 'It reads "§ Tech A has 1 upcoming shift on this work order."', 'Under the text is a link "Clear shifts instead".',
           'Its buttons read "Cancel", "Keep shifts" and "Move shifts".'],
          ['A toast reads "Moved 1 upcoming shift to § Tech B."', "The card is in § Tech B's column."], ["The Schedule opens."],
          ["Tomorrow's shift for this work order is on § Tech B's row."]],
  ["S6-R12", "S6-R13", "S6-R14", "M8"], pics=fig(54, 55))
C("S6-15", S, "Reassigning the lead in Tech View offers to move two upcoming shifts",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(2)],
  [OPEN_WO, CLICK_ALL, TECH, SEARCH, TROW_MENU, 'Click "Reassign lead technician".', 'Pick "§ Tech B".', "Click Move shifts."],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["Tech View shows."], ['Only the row of "§ Customer" shows.'],
   ["The row's menu opens."], ["The list of technicians opens."],
   [MOVE_TITLE, 'It reads "§ Tech A has 2 upcoming shifts on this work order."', 'A link "Clear shifts instead" is under the text.'],
   ['A toast reads "Moved 2 upcoming shifts to § Tech B."', "The row now sits under § Tech B."]],
  ["S6-R12", "S6-R13", "S6-R14", "M8"])
C("S6-16", S, "Keep shifts changes the lead and leaves the shifts where they are",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [OPEN_WO_PAGE, 'Change Lead Technician to "§ Tech B".', "Click Keep shifts.", SCHED, TOMORROW],
  [["The work order opens."], [MOVE_TITLE], [lead_reads("B")], ["The Schedule opens."], ["Tomorrow's shift is still on § Tech A's row."]],
  ["S6-R15"])
C("S6-17", S, "Cancel on the move question changes nothing",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  OB + ["Drag the card from § Tech A's column into § Tech B's column.", "Click Cancel.", SCHED, TOMORROW],
  OB_R + [[MOVE_TITLE], ["The question closes.", "The card is still in § Tech A's column."], ["The Schedule opens."],
          ["Tomorrow's shift is still on § Tech A's row."]],
  ["S6-R15"])
C("S6-18", S, "Clear shifts instead changes the lead and clears the old lead's shifts",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  OB + ["Drag the card from § Tech A's column into § Tech B's column.", 'Click "Clear shifts instead".', SCHED, TOMORROW],
  OB_R + [[MOVE_TITLE], ["The card moves to § Tech B's column."], ["The Schedule opens."],
          ["§ Tech A's shift on this work order is gone.", "No shift was added for § Tech B."]],
  ["S6-R16"])
C("S6-19", S, "Line technicians follow the shifts that Move shifts moves",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"),
   'Make sure "§ Line 1" and "§ Line 2" have no technician of their own (they follow the lead).', upcoming(1)],
  [OPEN_WO_PAGE, 'Change Lead Technician to "§ Tech B".', "Click Move shifts.", "Look at the technician on each line."],
  [["The work order opens."], [MOVE_TITLE], ['A toast reads "Moved 1 upcoming shift to § Tech B."'],
   ["Both lines show § Tech B and neither shows § Tech A."]],
  ["S6-R14"], ticket="SV-9529")
C("S6-20", S, "The Schedule sidebar card and its peek show the work order's lead",
  [WO_SCHED, WIDE, techs("A"),
   'Have a customer named "§ Customer" with two work orders and no shifts: one led by "§ Tech A", one with no lead technician.'],
  [SCHED, "Point at the sidebar card of the work order led by § Tech A.", "Point at the sidebar card of the work order with no lead."],
  [["The Schedule opens.", "The card of the work order led by § Tech A shows § Tech A's name.",
    "The card of the work order with no lead shows no technician name and no avatar."],
   ["The hover peek names § Tech A as the lead technician."], ['The hover peek reads "No lead technician assigned".']],
  ["S6-R17"], pics=fig(49))
# ---- permissions and status --------------------------------------------------------------------------------------------------
C("S6-21", S, "Without Work orders Create & Edit the drop question offers only the shift",
  [signin(WOV, SCV, SCE, lacks=WOE), WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, DROP_B],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ['The "Schedule work order" card says "You don’t have permission to change the lead technician."',
    'Its only buttons are "Schedule shift only" and "Cancel".']],
  ["S6-N1", "M6"])
C("S6-22", S, "Without Work orders Create & Edit the Reassign card offers only the shift",
  [signin(WOV, SCV, SCE, lacks=WOE), WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [SCHED, TOMORROW, "Drag § Tech A's shift onto § Tech B's row."],
  [["The Schedule opens."], ["Tomorrow shows."],
   ['The "Reassign shift" card says "You don’t have permission to change the lead technician."',
    'Its only buttons are "Reassign shift only" and "Cancel".']],
  ["S6-N1", "M6"])
C("S6-23", S, "On an Invoiced work order the drop question says the lead cannot change",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A", status="Invoiced"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, DROP_B],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ['The card says "The lead technician can’t change: this work order is Invoiced."', 'Its only buttons are "Schedule shift only" and "Cancel".']],
  ["S6-N2", "M7"])
C("S6-24", S, "On a Paid work order the Reassign card says the lead cannot change",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A", status="Paid"), upcoming(1)],
  [SCHED, TOMORROW, "Drag § Tech A's shift onto § Tech B's row."],
  [["The Schedule opens."], ["Tomorrow shows."],
   ['The card says "The lead technician can’t change: this work order is Paid."', 'Its only buttons are "Reassign shift only" and "Cancel".']],
  ["S6-N2", "M7"])
C("S6-25", S, "On a Declined work order the drop question says the lead cannot change",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A", status="Declined"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, DROP_B],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ['The card says "The lead technician can’t change: this work order is Declined."', 'Its only buttons are "Schedule shift only" and "Cancel".']],
  ["S6-N2", "M7"])
C("S6-26", S, "Moving a line shift or an event never asks about the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"),
   'Have a shift for § Tech A tomorrow at 12:00 noon covering only "§ Line 1" (booked with "Choose lines").',
   'Have an event (not a shift) on § Tech A\'s row tomorrow at 3:00 PM, named "§ Event".'],
  [SCHED, TOMORROW, "Drag the line shift onto § Tech B's row.", 'Drag "§ Event" onto § Tech B\'s row.', OPEN_WO_PAGE],
  [["The Schedule opens."], ["Tomorrow shows."],
   ["No question mentions the lead technician.", "The line shift moves to § Tech B's row (confirm any time question that opens)."],
   ["No question mentions the lead technician.", '"§ Event" moves to § Tech B\'s row.'], [lead_reads("A")]],
  ["S6-N3"])
C("S6-27", S, "With no upcoming shifts the work order screen asks nothing about shifts",
  [WO_SCHED, WIDE, cust(), techs("A", "B"), wo(lead="A"), 'Make sure "§ Tech A" has no shift on the Schedule for this work order.'],
  [OPEN_WO_PAGE, 'Change Lead Technician to "§ Tech B".'],
  [["The work order opens."], ["No question about shifts opens.", lead_reads("B")]],
  ["S6-N4"])
C("S6-28", S, "Board with no upcoming shifts shows the clear-shifts question, not the move",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"),
   "Have a shift for § Tech A on this work order, booked for the entire work order, that started an hour ago and ends in an hour (under way now), and no later shift."],
  OB + ["Drag the card from § Tech A's column into § Tech B's column.", "Click Keep shifts."],
  OB_R + [['A question "Clear § Tech A\'s scheduled shifts?" opens.', "No question about moving upcoming shifts opens."],
          ["The card moves to § Tech B's column."]],
  ["S6-N4", "S6-E1"], pics=fig(53))
C("S6-29", S, "A user without Schedule Create & Edit is never offered Move shifts",
  [signin(WOV, WOE, SCV, lacks=SCE), WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [OPEN_WO_PAGE, 'Change Lead Technician to "§ Tech B".'],
  [["The work order opens."], ['No "Move shifts" button is offered.', lead_reads("B")]],
  ["S6-N4a"])
C("S6-30", S, "Started and past shifts never move with the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"),
   "Have these shifts for § Tech A on this work order, each booked for the entire work order: yesterday at 12:00 noon, one under way now (started an hour ago), and tomorrow at 12:00 noon."],
  [OPEN_WO_PAGE, 'Change Lead Technician to "§ Tech B".', "Click Move shifts.", SCHED, "Click Day in the Schedule toolbar.",
   "Click the back arrow next to Today once, to go to yesterday.", "Click the forward arrow twice, to go to tomorrow."],
  [["The work order opens."], [MOVE_TITLE, 'It reads "§ Tech A has 1 upcoming shift on the Schedule for this work order. Shifts that have started or ended stay with § Tech A."'],
   ['A toast reads "Moved 1 upcoming shift to § Tech B."'], ["The Schedule opens."], ["Today shows: the shift under way is still on § Tech A's row."],
   ["Yesterday's shift is still on § Tech A's row."], ["Tomorrow's shift is on § Tech B's row."]],
  ["S6-N5", "S6-R11"])
C("S6-31", S, "Unassign on the List shows the clear-shifts question, not the move",
  [WO_SCHED, WIDE, TZ, cust(), techs("A"), wo(lead="A"), upcoming(1)],
  OL + [ROW_MENU, 'Click "Unassign".', "Click Keep shifts."],
  OL_R + [["The row's menu opens."], ['A question "Clear § Tech A\'s scheduled shifts?" opens.', "No question about moving upcoming shifts opens."],
          ['A toast reads "Lead technician removed."']],
  ["S6-E1", "S1-R9"], pics=fig(59, 60))
C("S6-32", S, "Moving a Board card to Unassigned shows the clear-shifts question",
  [WO_SCHED, WIDE, TZ, cust(), techs("A"), wo(lead="A"), upcoming(1)],
  OB + ["Drag the card from § Tech A's column into the Unassigned column.", "Click Cancel."],
  OB_R + [['A question "Clear § Tech A\'s scheduled shifts?" opens.', "No question about moving upcoming shifts opens."],
          ["The card stays in § Tech A's column."]],
  ["S6-E1"])
C("S6-33", S, "Dropping a several-line work order on its lead opens the drop card directly",
  [WO_SCHED, WIDE, cust(), techs("A"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, "Drop it onto § Tech A's cell for tomorrow."],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ["No lead question opens.", "The drop card opens straight away."]],
  ["S6-E2"], pics=fig(49))
C("S6-34", S, "Dropping a one-line work order on its lead places it directly",
  [WO_SCHED, WIDE, cust(), techs("A"), wo(lines=1, lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, "Drop it onto § Tech A's cell for tomorrow.", OPEN_WO_PAGE],
  [["The Schedule opens."], ["The card moves with the pointer."], ["No lead question and no drop card open.", "The shift is placed on § Tech A's row."],
   [lead_reads("A")]],
  ["S6-E2"])
C("S6-35", S, "Moving a whole-work-order shift onto its lead asks nothing about the lead",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1, who="B")],
  [SCHED, TOMORROW, "Drag § Tech B's shift onto § Tech A's row.", "Click Reassign."],
  [["The Schedule opens."], ["Tomorrow shows."],
   ['A "Reassign shift" card opens with only "Cancel" and "Reassign" buttons.', "It says nothing about the lead technician."],
   ["The shift moves to § Tech A's row.", "No lead technician message shows."]],
  ["S6-E2a"], pics=fig(61, 62))
C("S6-36", S, "A user who cannot view or edit work orders gets the permission card",
  [signin(SCV, SCE, lacks=WOV), WIDE, TZ, cust(), techs("A"), wo(lead="A"), "Make sure the work order has no shift on the Schedule."],
  [SCHED, DRAG, "Drop it onto § Tech A's cell for tomorrow."],
  [["The Schedule opens."], ["The card moves with the pointer."],
   ['The "Schedule work order" card opens before anything is placed and says "You don’t have permission to change the lead technician."',
    'Its only buttons are "Schedule shift only" and "Cancel".']],
  ["S6-E3", "S6-N1", "M6"])
C("S6-37", S, "Scheduling a second technician on another day keeps the first one's shifts",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, "Drop it onto § Tech B's cell for the day after tomorrow.", "Click Schedule.", CREATE],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."], ['The "Schedule work order" card opens.'],
   ["The drop card opens."],
   ["§ Tech B's shift is booked the day after tomorrow.", "§ Tech A's shift tomorrow is still there.", '"§ Tech B is now the lead technician." shows.']],
  ["S6-R5"], ticket="SV-9529")
NOT_TESTABLE["EH-S6-1"] = ("needs the lead change to fail after the shift is placed, in one action; a manual tester cannot make only the lead save fail. "
                           "For the developers' or the automation owner's check.")
NOT_TESTABLE["EH-S6-2"] = ("needs the shift move to fail after the lead has changed on the List, Board View or Tech View; a manual tester cannot make "
                           "only the second save fail. For the developers' or the automation owner's check.")
NOT_TESTABLE["M9"] = NOT_TESTABLE["EH-S6-2"]
NOT_TESTABLE["EH-S6-3"] = ("needs the shift move to fail after the lead has changed on the work order screen; a manual tester cannot make only the "
                           "second save fail. For the developers' or the automation owner's check.")

# ---- Rule 147 (14 Dec 2026): choosing the lead the work order already has -------------------------------------------------------
C("S6-38", S, "Reassigning the lead to the same technician on the List changes nothing",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  OL + [ROW_MENU, 'Click "Reassign lead technician".', 'Pick "§ Tech A".', SCHED, TOMORROW],
  OL_R + [["The row's menu opens."], ["The list of technicians opens."],
          ["No question about upcoming shifts opens.", "No message and no error toast show.", 'The row\'s lead technician still reads "§ Tech A".'],
          ["The Schedule opens."], ["Tomorrow's shift for this work order is still on § Tech A's row."]],
  ["S6-E4", "S6-R10", "S1-R9"])
C("S6-39", S, "Reassigning the lead to the same technician in Tech View changes nothing",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [OPEN_WO, CLICK_ALL, TECH, SEARCH, TROW_MENU, 'Click "Reassign lead technician".', 'Pick "§ Tech A".'],
  [["The Work Orders screen opens."], ["All work orders are listed."], ["Tech View shows."], ['Only the row of "§ Customer" shows.'],
   ["The row's menu opens."], ["The list of technicians opens."],
   ["No question about upcoming shifts opens.", "No message and no error toast show.", "The row still sits under § Tech A."]],
  ["S6-E4", "S6-R12"])
C("S6-40", S, "Picking the same lead on the work order screen changes nothing",
  [WO_SCHED, WIDE, TZ, cust(), techs("A", "B"), wo(lead="A"), upcoming(1)],
  [OPEN_WO_PAGE, "Open the Lead Technician field.", 'Pick "§ Tech A" again.'],
  [["The work order opens."], ["The list of technicians opens."],
   ["No question about upcoming shifts opens.", "No message and no error toast show.", lead_reads("A")]],
  ["S6-E4", "S6-R10"])
