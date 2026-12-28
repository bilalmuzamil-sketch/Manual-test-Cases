# Sales by Technician: what the answers of 28 Dec 2026 and SV-15130 change (section 1 WRITTEN 28 Dec 2026, sections 2 and 3 wait)

Live run 90 read 28 Dec 2026 about 14:38 UTC: 353 tests, 335 passed, 17 untested, 1 skipped.

## 1. DONE 28 Dec 2026 (QA lead: "Yes, do all of it for Sales by Technician"): the ten wordings, new 10008394, 10008395 (SV-15130), 10008396 (My Timesheets)
- Nine untested staging tests say "switched on for that shop": take those words out (no switch any more, answer 27): 10008149, 10008150, 10008158, 10008160, 10008164, 10008165, 10008166, 10008167, 10008168.
- 10006205: HOLD reason changes from "question 27" to "waits for the version without the switch on the QA site".
- New, from SV-15130 (rule S4-E5a, PRD v42; 10008155 to 10008157 never edit the line after the delete):
  1. Editing a never-finished line after its only technician was deleted does not put them back: hours go to Unassigned.
  2. The same after a new lead technician was chosen: the new lead keeps the line and its hours.
- New, My Timesheets (PRD v42 Story 11 error handling, kept by answer 14): when Completed and Invoiced Hours cannot load, the general message shows and Clocked Hours still shows. No live test covers it.

## 2. When the version without the switch is on the QA site
- New: a new shop's My Timesheets has the summary card with no setting to turn on (partner of 10006205).
- Retire 10008151 and 10008152 ("With Technician Production switched off ..."): the switch will not exist. Both passed 26 Dec, so ask first.
- Run 10006205.

## 3. DONE for question 13 (C10008397 to C10008402) - When the PRD has the new text and the build change is on the QA site
Question 13 (a finished line reopened after its technician was deleted), six new tests:
  1. Reopened and completed again with nothing else changed: the deleted technician keeps the share.
  2. Edit Line on the reopened line shows "Deleted technician" with an X; X and save with another technician on the line: that technician gets everything.
  3. X and save with nobody left: Unassigned.
  4. Another technician added, deleted one left on: shared evenly.
  5. Only the title saved, or X then closed without saving: the share stays.
  6. Clocked time of the deleted technician stays credited after the X.
Question 14, one new test: the card says "Too many production hours are loading at once. Please try again in a moment." and Clocked Hours still shows. Setup is hard by hand (the limit is 2 loads per person and 6 per company, the QA site allows ten times more); find a runnable way when the PRD text is there.
Existing tests: none becomes wrong. 10008153 (saving a finished line again keeps the share) and 10006388 (reopened line moves to its new date) still hold.

## 4. PROPOSED after PRD v43 and T12 to T16 (28 Dec 2026, 15:40 UTC; DONE 28 Dec 2026: written as C10008397 to C10008406, see tms-2026-12-28b/result.json)
Existing tests: none becomes wrong.
New, ten: six for question 13 (section 3; PRD text S4-E5c now there, marked not available until the build change is on QA); two for S5-E1 (Unassigned, and Deleted technician, come in unselected after a Lines or tab change with a narrowed filter; runnable today); one for S8-R3 (a download made after a line changed has the newer figures, the screen after a reload; runnable today); one on staging for S4-E5b (technician only on the line from the Schedule, deleted before the release: Unassigned; record to be made on staging BEFORE the feature is deployed there).
Question 14 message (S11-N5): still needs a way to do it by hand; not in the ten.
Written on the QA lead's "Yes, do all of it for Sales by Technician". Run 90: 366 tests, no result or edit lost (tms-2026-12-28b/snap-before.json, snap-after.json).
When the version with the change is on the QA site: take HOLD off C10008397 to C10008402 (ask first). S11-N5 (limit message of the My Timesheets card) stays without a hand test: three loads by one person at the same moment cannot be done by hand (tp_lib NOT_TESTABLE).
