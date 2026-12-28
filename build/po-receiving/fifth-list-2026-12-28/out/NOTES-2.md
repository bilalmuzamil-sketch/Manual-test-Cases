# Notes, group 2 (New PO, ordering, undo and cancel, returns, completing jobs, parts waiting, permissions)

234 tests: 179 confirmed, 55 changed, 0 retired. 24 new tests (PR-F5-2-01 to -24). Seven tests released from hold: PR-S3-07, PR-S3-08, PR-S4-27, PR-S4-28, PR-S5-65, PR-S5-66, PR-S7-09. Nothing in this group stays on hold.
"Item" is a point of his PRD comment of 27 Dec 2026 21:59. "Question" and "Review" are the two answer pages.
13 of the 55 changes come from no answer: they correct "Add Part" on PO detail and the Drafts window, which is a window, not a row (part c). They have the point "WORDING".

## (a) Where his statements contradict each other or the PRD, and which one holds

| Older statement | Later statement | Holds | Why |
|---|---|---|---|
| S3-R3: New PO shows a preview of the number when it opens | Item 16, question 21: only the "Save now and add the details later?" confirm shows one | Later | Question 21 was saved again 27 Dec 21:25 |
| S3-R15: a Draft leaves Drafts once nothing is missing | Item 16, review 58: it stays until ordered, as "Not Ordered" | Later | Same subject, later date |
| Question 27 (first answer): nothing changes | Question 27 (27 Dec 19:06): Save & Close on a complete Draft places the order | Later | He reworded it himself |
| Question 29 (first answer): Order Details Complete waits for the save | Question 29 (27 Dec 00:26): it stays disabled until the part has saved | Later | He reworded it himself |
| S5-R25 and today: the PO goes when its only line is removed | Item 9, review 47: the PO stays, with Parts Missing. Deleting the part from the job still removes an empty PO, unless it has a vendor invoice | Later | He calls it "a change from today" |
| S5-R7: deleting a job deletes its PO | Item 7, question 88, review 4: a PO that still holds another job's part stays | Later | More exact, later date |
| S7-R18: "Moving, splitting or reassigning" a received part | Item 61, question 35: only Split work order | Later | Item 61 also asks Milan if his plan matches. The product decision is firm |
| S7-R14: a credit is listed as unapplied | Item 43, review 63: Unapplied while any is left, then Applied | Later | More exact, later date |
| S12-R10: Parts Waiting opens the work order's PO | Item 21, review 24: every waiting part, whichever PO | Later | Review 24 saved 27 Dec 21:25 |
| S14-R1: numbers are linked in the Part Library | Item 54, review 61: in "Part Numbers" on the Inventory page | Later | He names the page |
| Design: the "Which line" question on Save & Close, with "Choose the line for Hose." | Item 22, question 117: on Add. PRD text: "Choose the line this part goes on." | Comment and PRD | He says "not on Save & Close as in the design" |

One point is still open between two of his statements: NEW-2-1 below.

## (b) Open questions

**NEW-2-1. Delete PO when the vendor invoice line is 0. Does the part line leave the PO?**
Example: a PO has one hose. It was received on vendor invoice 321, then the received quantity was corrected to 0. Staff choose Delete PO.
- S5-R14: "Only the unreceived lines are removed". The hose now counts as unreceived, so it would leave and the PO would be empty.
- Review 20: "Its last line can't be removed while a vendor invoice points to the PO."
- Option A (recommended): the hose stays and the PO stays. Reason: review 20 is later, and the vendor invoice keeps something to point at.
- Option B: the hose leaves and the PO stays with Parts Missing.
No test is held. PR-A2-21 and PR-F5-2-11 only check that the PO itself stays.

**NEW-2-2 (small). What do staff see when Remove Item is refused on that last line?**
Example: the same hose, and staff click Remove Item on PO detail.
- Option A (recommended): Remove Item is greyed out with a tooltip that gives the reason, as other blocked actions do.
- Option B: the confirmation opens, then an error message shows.
No wording exists for either. PR-F5-2-09 follows option B's clicks (Remove Item, then the confirmation) and expects the line to stay. If he picks A, its first two steps change.

**NEW-2-3 (small). On Add Part on PO detail, when does "Which line is this part for?" open?**
Item 22 says "on Add" for New PO only. S3-R27 says "saving the part opens" it.
- Option A (recommended): on Add, as on New PO, because the two windows work alike.
- Option B: on Save & Close.
PR-S3-42 and PR-A2-31 follow option A. They are not held.

## (c) Seen in other groups' tests, and overlaps

**Add Part on PO detail is a window** with "Add" and "Save & Close" (PRD S4-R16, design 9.10 and 9.11). I corrected 13 tests: PR-S3-41 to -47, PR-TP-A-17, PR-S4-13, -14, -15, -19 and PR-S16-16, and used the same words in PR-A2-31, PR-S4-20, PR-S4-29 and PR-F5-2-07. Group 1 now uses the same words in its tests (PR-S2-20, -21, -25, PR-TP-A-18, PR-F5-1-01 and -02 checked).

Duplicates:
- **PR-F5-4-38 (group 4) can be dropped.** PR-S3-07 now has the same four lines (two approved, one waiting, one Complete) and also saves the PO and checks the job. Point C22 should then name PR-S3-07.
- PR-F5-4-39 (group 4) is not covered by mine. Keep it.
- PR-F5-2-14 covers both sides of review 81 (Ordered, then Partial Delivery after the receipt) and the Vendor column. PR-F5-1-46 and PR-F5-1-47 (group 1) check the same two states. Keep mine or those two, not all three. I recommend mine: one test shows the change happen.
- The test "A part added to a PO whose only line was removed is a Draft" (group 1, PR-F5-1-40 when I last looked) starts from Tasks. My PR-F5-2-07 starts from PO detail and also checks that Parts Missing goes. Both can stay.

Question 112, exact messages: not Complete is PR-INV-041-4 (group 6). A Complete work order is PR-S13-128 step 5 (group 4). The review case had no test: PR-F5-2-19 is new.

Points raised by group 3 on my tests:
- PR-S3-07 and -08: released, the question opens on Add.
- PR-S16-27: rewritten to the Inventory page's "Part Numbers" window.
- PR-S16-34: confirmed. Item 38 takes Receive Later away from staff without See Financial Data. This tester has it, and Order parts too. Only purchasing Create & Edit is missing.

Still to fix by the owner:
- **PR-INV-060 (group 6, confirmed there), step 9:** "shows as closed (fully applied)". Review 63 says the marker reads "Applied".
- **PR-S13-85 (group 4, confirmed there), step 7:** "is listed, open". Review 63 says the marker reads "Unapplied".
- **PR-S15-S20** is not live and is in no group's list. It is a held draft that closes a PO with a work order as fulfilled. Question 118 asks to remove that test: "Receive As Order Fulfilled" is gone. Please drop the draft. PR-S15-S19 covers the stock case.

## (d) Not possible by hand

- Item 12, "can't be deleted" on an invoiced job: the test checks that the screen offers no delete. That the server refuses it too cannot be seen by hand.
- Item 58, line 9 (the Undo tooltip "to staff who can receive the line"): PR-S5-52 proves it for a user without Delete. The role editor has no user who can undo but not receive, so the other side cannot be shown.

QuickBooks US and Canada: none of my points changes what is sent to QuickBooks.

## (e) Pictures now out of date (still attached)

- flow1-1-7 on PR-S16-23 and -24: shows four tabs, Vendor and Cost boxes and Add Part. Now only Inventory and Receive show, read-only.
- flow2-2-6 on PR-S3-07, -08 and -42: "Choose the line for Hose." and no Cancel button.
- flow14-14-3 on PR-S7-11: the Credits list has no Unapplied or Applied marker.
- flow2-2-1 on PR-S3-01, -03, -22, -23 and -52: the picture is right (no number in the window), only its file name says "number assigned at once". It also shows Parts Missing in the Work Order column of the list behind it. He now wants it in the Vendor column (item 9).
- flow8-8-10 on PR-S5-23 and -63: the question shows inside the row, with "Keep".
I opened these and boards 8.3, 9.8, 9.10 and 9.11 again. I did not open the other attached pictures again.

## (f) Staging "before" records needed

None for my changed and new tests. Old POs that were closed as fulfilled with a work order (question 118) belong to item 10, group 5.

## (g) To check on the build (labels, not decisions)

- PR-S3-28 and -29 click "Save settings" after the switch, taken from the live PR-S3-30. Some tests of groups 1 and 6 turn a parts switch with no such step.
- PR-F5-2-12 expects no delete icon that can be clicked. The exact look (missing or greyed) is not written anywhere.

## (h) Reading coverage

| File | Lines | 100% |
|---|---|---|
| WORKER-BRIEF.md | all | yes |
| COMMENT-1105199142-2026-12-27.md | all | yes |
| ANSWERS-CHANGED.md | 1-1074 | yes |
| cases-2.txt (234 tests) | all | yes |
| CONFLUENCE-943128585-v146 (PRD) | 65-113, 324-496, 580-668, 822-840, 1066-1111, 1251 to about 1330, plus the requirements cited | **no** |
| Tech plan | only the parts cited | **no** |
| Other groups' drafts | the tests named above, NOTES-1, -3, -4 and -6 part (c) | **no** |
| All 66 of my first drafts, then every one changed later | all | yes |

Checks run: the proof script passes with 0 errors (234 verdicts, 55 changes that differ from the live tests, 47 points, steps and results paired, titles at most 80 characters). The tester-readiness check passes with 0 hard problems.
