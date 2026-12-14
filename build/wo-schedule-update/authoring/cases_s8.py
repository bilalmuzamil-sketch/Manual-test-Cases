"""Story 8 - Schedule improvements (SV-13658)."""
from wsr_lib import C, fig, PO_HOLD
from common import *

S = "S8"
SC = signin(SCV, SCE, WOV)
CAP_ON = 'Make sure "Capacity Planning" is on in the Schedule\'s View options.'
HOURS_A = "Give § Tech A working hours of 8:00 AM to 4:00 PM (8 hours) on every weekday."
TOMORROW_WD = "Use a weekday as \"tomorrow\": if tomorrow is a Saturday or Sunday, run this test on another day."
DAYV = ["Click Day in the Schedule toolbar.", "Go to tomorrow with the forward arrow next to Today."]
DAYV_R = [["Day view shows."], ["Tomorrow shows."]]
EST = lambda h: (f'Have a work order for "§ Customer" in Approved status, led by "§ Tech A", with two approved lines, "§ Line 1" and "§ Line 2", '
                 f'whose labor adds up to {h} hours ({h/2:g} hours each), and no shifts on the Schedule, so {h} hours are left to schedule. '
                 f'(Two lines, because a one-line work order dropped on its own lead is placed straight away with no drop card.)')
DRAG = "Drag the work order's card from the Schedule sidebar."
OFF = "Turn off your computer's network connection (for example switch Wi-Fi off)."

C("S8-01", S, "With Capacity Planning on each technician row shows booked over available hours",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), wo(lead="A"), CAP_ON,
   "Have two shifts for § Tech A tomorrow on this work order: 9:00 AM to 1:00 PM (4 hours) and 1:30 PM to 4:00 PM (2.5 hours)."],
  [SCHED] + DAYV,
  [["The Schedule opens."]] + DAYV_R[:1] + [['§ Tech A\'s row reads "6.5 / 8h".']],
  ["S8-R1", "S8-R3b"], pics=fig(76))
C("S8-02", S, "Week view counts only the days shown and leaves out hidden weekends",
  [SC, WIDE, TZ, techs("A"), HOURS_A, cust(), wo(lead="A"), CAP_ON,
   'Make sure "Show Saturday" and "Show Sunday" are off in View options.',
   "Have two shifts for § Tech A on this work order next week, each at 12:00 noon: one on Tuesday for 4 hours and one on Saturday for 3 hours."],
  [SCHED, "Click Week in the Schedule toolbar.", "Go to next week with the forward arrow next to Today.", VIEWOPT, 'Turn on "Show Saturday".'],
  [["The Schedule opens."], ["Week view shows."], ['§ Tech A\'s row reads "4 / 40h": Saturday\'s shift is not counted.'], ["View options opens."],
   ["Saturday shows.", '§ Tech A\'s row reads "7 / 40h": Saturday\'s 3-hour shift now counts, and Saturday adds no available hours because § Tech A does not work Saturdays.']],
  ["S8-R2"])
C("S8-03", S, "Booked hours count shifts only, each whole on its start day, never events",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), wo(lead="A"), CAP_ON,
   "Have a shift for § Tech A on this work order that starts tomorrow at 10:00 PM and ends the next day at 2:00 AM (4 hours).",
   'Have an event (not a shift) on § Tech A\'s row tomorrow from 12:00 noon to 3:00 PM, named "§ Event".'],
  [SCHED] + DAYV + ["Click the forward arrow once more, to go to the next day."],
  [["The Schedule opens."]] + DAYV_R[:1] + [['§ Tech A\'s row reads "4 / 8h": the whole 4-hour shift counts on the day it starts and "§ Event" does not count.'],
   ["The next day § Tech A's row shows 0 booked: none of the overnight shift counts there."]],
  ["S8-R3"])
C("S8-04", S, "The booked figure matches on the row, capacity bar, its tooltip and the card",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), wo(lead="A"), CAP_ON,
   "Have shifts for § Tech A on this work order tomorrow adding up to 7 hours (for example 8:00 AM to 12:00 noon and 1:00 PM to 4:00 PM).",
   'Have an event (not a shift) on § Tech A\'s row tomorrow, 12:00 noon to 1:00 PM, named "§ Event".'],
  [SCHED] + DAYV + ["Point at the capacity bar.", "Open the capacity card."],
  [["The Schedule opens."]] + DAYV_R[:1] + [['§ Tech A\'s row reads "7 / 8h".'], ["The tooltip shows 7h for § Tech A."], ["The capacity card shows 7h for § Tech A."]],
  ["S8-R3a"], pics=fig(77, 78))
C("S8-05", S, "A technician with no working hours uses the shop's business hours",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), "Make sure § Tech A has no working hours of their own.",
   "Make sure the shop's business hours are 8:00 AM to 5:00 PM (9 hours) on weekdays.", cust(), wo(lead="A"), CAP_ON,
   "Have a shift for § Tech A on this work order tomorrow from 9:00 AM to 12:00 noon (3 hours)."],
  [SCHED] + DAYV,
  [["The Schedule opens."]] + DAYV_R[:1] + [['§ Tech A\'s row reads "3 / 9h".']],
  ["S8-R3b"])
C("S8-06", S, "An over-booked row shows the overage in the orange warning tone, never red",
  [SC, WIDE, LIGHT, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), wo(lead="A"), CAP_ON,
   "Have shifts for § Tech A on this work order tomorrow adding up to 9.5 hours (for example 7:00 AM to 12:00 noon and 1:00 PM to 5:30 PM)."],
  [SCHED] + DAYV,
  [["The Schedule opens."]] + DAYV_R[:1] + [['§ Tech A\'s row reads "9.5 / 8h · +1.5h".',
                                           "The figure is in the orange warning tone (the design value is #b54708), not red."]],
  ["S8-R4", "CC-WARN"], pics=fig(76))
C("S8-07", S, "With no working hours and no business hours the row shows booked only",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), "Make sure § Tech A has no working hours of their own.",
   "Make sure the location has no business hours set.", cust(), wo(lead="A"), CAP_ON,
   "Have shifts for § Tech A on this work order tomorrow adding up to 6.5 hours."],
  [SCHED] + DAYV,
  [["The Schedule opens."]] + DAYV_R[:1] + [['§ Tech A\'s row reads "6.5h", with no available hours.']],
  ["S8-R5"], pics=fig(91))
C("S8-08", S, "A department row shows time booked with no technician, apart from technicians",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), wo(lead="A"), CAP_ON,
   "Have a shift on this work order booked tomorrow to the Service department row with no technician, 10 hours in total.",
   "Make sure § Tech A belongs to the Service department and has no shift tomorrow."],
  [SCHED] + DAYV,
  [["The Schedule opens."]] + DAYV_R[:1] + [['The Service department row reads "10h unassigned".', '§ Tech A\'s row reads "0 / 8h": the 10 hours are not added to it.']],
  ["S8-R6"], pics=fig(92))
C("S8-09", S, "Capacity Planning off shows no hours on the rows",
  [SC, WIDE, techs("A"), HOURS_A, 'Make sure "Capacity Planning" is off in the Schedule\'s View options.'],
  [SCHED],
  [["The Schedule opens.", "No technician row shows booked or available hours."]],
  ["S8-N1"], pics=fig(75))
C("S8-10", S, "Month view shows no hours",
  [SC, WIDE, techs("A"), HOURS_A, CAP_ON],
  [SCHED, "Click Month in the Schedule toolbar."],
  [["The Schedule opens."], ["Month view shows no booked or available hours."]],
  ["S8-N2"])
C("S8-11", S, "The Hours + can go past the time left, in quarter hours up to 24h",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A", "B"), cust(), EST(2)],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, "Drop it onto § Tech A's cell for tomorrow.", "Click the Hours + once.",
   "Keep clicking the Hours + until it stops.", "Keep clicking the Hours − until it stops."],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."], ["The drop card opens with Hours at 2."],
   ["Hours reads 2.25: the + is not disabled at the time left."], ["Hours stops at 24."], ["Hours stops at 0.25."]],
  ["S8-R7"], pics=fig(79, 80))
C("S8-12", S, "Under Hours the drop card says how far you are from the time left",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), cust(), EST(2)],
  [SCHED, DRAG, "Drop it onto § Tech A's cell for tomorrow.", "Click the Hours − twice.", "Click the Hours + twice.", "Click the Hours + twice more."],
  [["The Schedule opens."], ["The card moves with the pointer."], ["The drop card opens with Hours at 2 and no text under Hours."],
   ['Hours reads 1.5 and under it "0.5h left to schedule".'], ["Hours reads 2 and no text shows under Hours."],
   ['Hours reads 2.5 and under it "0.5h over what’s left to schedule".']],
  ["S8-R8", "M19"], pics=fig(80))
C("S8-13", S, "Day view opens the drop card's Start time on the time you dropped on",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), EST(2)],
  [SCHED] + DAYV + [DRAG, "Drop it onto § Tech A's row at 2:00 PM.", "Click the Create button on the drop card."],
  [["The Schedule opens."]] + DAYV_R + [["The card moves with the pointer."], ['The drop card has a "Start time" field reading 2:00 PM.'],
                                        ["One shift is booked from 2:00 PM to 4:00 PM, exactly as the card opened."]],
  ["S8-R9", "S8-R10", "S8-R12", "S8-E1"], pics=fig(81))
C("S8-14", S, "Week view opens Start time on the technician's first free time that day",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), EST(2),
   'Have a shift for § Tech A tomorrow from 8:00 AM to 10:00 AM on another work order of "§ Customer".'],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, "Drop it onto § Tech A's cell for tomorrow.", "Click the Create button on the drop card."],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."], ['The drop card\'s "Start time" reads 10:00 AM, § Tech A\'s first free time.'],
   ["One shift is booked from 10:00 AM to 12:00 noon."]],
  ["S8-R10", "S8-E1"])
C("S8-15", S, "Week view on a day with nothing booked starts at the technician's day start",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), EST(2), "Make sure § Tech A has nothing booked tomorrow."],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, "Drop it onto § Tech A's cell for tomorrow."],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."], ['"Start time" reads 8:00 AM, the start of § Tech A\'s day.']],
  ["S8-R10"])
C("S8-16", S, "Week view on a fully booked day starts on the next working day and says so",
  [SC, WIDE, TZ, techs("A"), HOURS_A, cust(), EST(2),
   "Have a shift for § Tech A on another work order of \"§ Customer\" next Monday from 8:00 AM to 4:00 PM, filling the day; nothing booked next Tuesday."],
  [SCHED, "Click Week in the Schedule toolbar.", "Go to next week with the forward arrow next to Today.", DRAG, "Drop it onto § Tech A's cell for Monday.",
   "Click the Create button on the drop card."],
  [["The Schedule opens."], ["Week view shows."], ["Next week shows."], ["The card moves with the pointer."],
   ['The drop card says "Nothing is free that day. Starts …" with next Tuesday\'s day and date in place of the dots, in the location\'s time zone.',
    '"Start time" reads 8:00 AM.'],
   ["The shift is booked on Tuesday from 8:00 AM to 10:00 AM."]],
  ["S8-R11", "M18"], pics=fig(90))
C("S8-17", S, "A job longer than the rest of the day carries to the next working day",
  [SC, WIDE, TZ, techs("A"), HOURS_A, cust(), EST(5), "Make sure § Tech A has nothing booked next Friday or next Monday."],
  [SCHED, "Click Day in the Schedule toolbar.", "Go to next Friday with the forward arrow next to Today.", DRAG, "Drop it onto § Tech A's row at 1:00 PM.",
   "Click the Create button on the drop card.", "Click the forward arrow once."],
  [["The Schedule opens."], ["Day view shows."], ["Next Friday shows."], ["The card moves with the pointer."],
   ['"Start time" reads 1:00 PM.', 'The checkbox "Book it all on this day (past the end of the day)" is off.'],
   ["A shift is booked on Friday from 1:00 PM to 4:00 PM (3 hours), the close of § Tech A's day."],
   ["Monday shows (the weekend is skipped as non-working days).", "A shift is booked on Monday from 8:00 AM to 10:00 AM: the other 2 hours, from the day's opening."]],
  ["S8-R13", "S8-R14", "S8-R9"], pics=fig(81, 82, 83))
C("S8-18", S, "Book it all on this day books one shift past the end of the day",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), HOURS_A, cust(), EST(5), "Make sure § Tech A has nothing booked tomorrow."],
  [SCHED] + DAYV + [DRAG, "Drop it onto § Tech A's row at 1:00 PM.", 'Tick "Book it all on this day (past the end of the day)".',
                    "Click the Create button on the drop card."],
  [["The Schedule opens."]] + DAYV_R + [["The card moves with the pointer."], ["The drop card opens with Start time 1:00 PM."], ["The box is ticked."],
                                        ["One shift is booked tomorrow from 1:00 PM to 6:00 PM.", "No shift is added on the next working day."]],
  ["S8-R14", "S8-R13"])
C("S8-19", S, "A shift can be dragged out of a day's +N more list in Week view",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A", "B"), cust(), wo(lead="A", lines=1),
   "Have enough shifts for § Tech A tomorrow that Week view shows a \"+N more\" link in that cell, one of them on this work order.",
   "Make sure § Tech A and § Tech B are not the same person and the work order's lead is § Tech A."],
  [SCHED, "Click Week in the Schedule toolbar.", "Click the +N more link in § Tech A's cell for tomorrow.",
   "Drag this work order's shift out of the list.", "Drop it onto § Tech B's cell for tomorrow.", "Click Reassign shift only.", "Click Undo in the toast."],
  [["The Schedule opens."], ["Week view shows."], ["The list of that day's shifts opens."], ["The shift moves with the pointer."],
   ['The "Reassign shift" card opens, as for any move to another technician.'], ["The shift moves to § Tech B's cell.", "A toast with Undo shows."],
   ["The shift goes back to § Tech A's cell."]],
  ["S8-R15"], pics=fig(85, 86))
C("S8-20", S, "Month view's +N more list cannot be dragged from",
  [SC, WIDE, techs("A"), cust(), wo(lead="A", lines=1),
   "Have enough shifts for § Tech A on one day next week that Month view shows a \"+N more\" link on that day."],
  [SCHED, "Click Month in the Schedule toolbar.", "Click the +N more link on that day.", "Try to drag a shift out of the list onto another day."],
  [["The Schedule opens."], ["Month view shows."], ["The list of that day's shifts opens."], ["The shift cannot be dragged: it stays where it was."]],
  ["S8-N2"], pics=fig(84))
C("S8-21", S, "A saved shift note shows on the open card at once",
  [SC, WIDE, TZ, techs("A"), cust(), wo(lead="A", lines=1), "Have a shift for § Tech A on this work order tomorrow at 12:00 noon."],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", "Click the shift to open it.", "Click Add Note.", 'Type "§ note".',
   "Click the note's save button.", "Delete all the text of the note.", "Click the note's save button."],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift card opens."], ["A note field opens."], ['The field reads "§ note".'],
   ['A toast reads "Note saved."', 'The open card shows "§ note" at once, without closing and reopening it.'],
   ["The field is empty."], ['A toast reads "Note cleared."', "The open card shows no note."]],
  ["S8-R16", "M20"], pics=fig(88, 89))
C("S8-22", S, "While a long note is edited its save and discard buttons stay visible",
  [SC, WIDE, TZ, techs("A"), cust(), wo(lead="A", lines=1), "Have a shift for § Tech A on this work order tomorrow at 12:00 noon."],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", "Click the shift to open it.", "Click Add Note.",
   "Paste a note of about 40 lines of text."],
  [["The Schedule opens."], ["Tomorrow shows."], ["The shift card opens."], ["A note field opens."],
   ["The note field scrolls.", "The save and discard buttons stay visible at the bottom of the card."]],
  ["S8-R17"], pics=fig(87))
C("S8-23", S, "If a note cannot be saved the card shows the note as it was",
  [SC, WIDE, TZ, techs("A"), cust(), wo(lead="A", lines=1), 'Have a shift for § Tech A on this work order tomorrow at 12:00 noon, with the note "§ first".'],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", "Click the shift to open it.", "Click the note to edit it.", 'Type " second" at its end.',
   OFF, "Click the note's save button."],
  [["The Schedule opens."], ["Tomorrow shows."], ['The shift card opens showing "§ first".'], ["The note field opens."],
   ['The field reads "§ first second".'], ["The computer is offline."],
   ["The app's standard error toast shows.", 'The card shows the note as it was: "§ first".']],
  ["EH-S8-1"])
C("S8-24", S, "A work order with no time left to schedule still opens the drop card",
  [SC, WIDE, TZ, TOMORROW_WD, techs("A"), cust(),
   'Have a work order for "§ Customer" in Approved status, led by "§ Tech A", with two approved lines, "§ Line 1" and "§ Line 2", whose labor '
   "adds up to 2 hours (1 hour each).",
   "Have a 2-hour shift for § Tech A on this whole work order today at 12:00 noon, so no time is left to schedule on it."],
  [SCHED, "Click Week in the Schedule toolbar.", DRAG, "Drop it onto § Tech A's cell for tomorrow.", "Click the Hours + once."],
  [["The Schedule opens."], ["Week view shows."], ["The card moves with the pointer."],
   ["The drop is not silently ignored: the drop card opens."],
   ['Under Hours the card says how far Hours is over the time left, for example "0.5h over what’s left to schedule" when Hours reads 0.5.']],
  ["S8-R7", "S8-R8", "M19"], ticket="SV-9356", marker=PO_HOLD(6), held=True)

# ---- Rule 147 (14 Dec 2026): saving a note with nothing changed ----------------------------------------------------------------
C("S8-25", S, "Saving a shift note with nothing changed keeps the note",
  [SC, WIDE, TZ, techs("A"), cust(), wo(lead="A", lines=1), 'Have a shift for § Tech A on this work order tomorrow at 12:00 noon, with the note "§ first".'],
  [SCHED, "Go to tomorrow with the forward arrow next to Today.", "Click the shift to open it.", "Click the note to edit it.", "Click the note's save button."],
  [["The Schedule opens."], ["Tomorrow shows."], ['The shift card opens showing "§ first".'], ['The note field opens, reading "§ first".'],
   ["No error toast shows.", 'The card still shows "§ first".']],
  ["S8-R16"], marker=PO_HOLD(7), held=True)
