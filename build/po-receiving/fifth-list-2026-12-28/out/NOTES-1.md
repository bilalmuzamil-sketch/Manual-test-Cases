# Notes, group 1 (stories 1 and 2: Tasks and PO detail)

241 tests: 197 confirmed, 44 changed, 0 retired. 44 new tests (PR-F5-1-01 to -44). One test released from hold: PR-TP-A-18.
"Item" is a point of his PRD comment of 27 Dec 2026 21:59. "Question" and "Review" are the two answer pages.

## (a) Where his statements contradict each other or the PRD, and which one holds

| Older statement | Later statement | Holds | Why |
|---|---|---|---|
| S2-R32: PO detail shows no cost per line | Review 67: "PO detail keeps Cost and Total Cost for staff with See Financial Data, on stock and job POs. This replaces the last sentence of S2-R32." (item 17) | Later | He names the sentence it replaces |
| S2-R29: a stock line added with Add Part goes on the open PO | Question 122: "Each save creates a new inventory PO with the vendor of the order staff added the part to. It never joins an existing one." (item 14) | Later, only for stock lines on a job's PO. On an inventory PO the line still goes on that PO | He says so in the same answer |
| S1-R48: a part number "not already used at this location"; the design refuses a second entry | Review 55: "Until a stock part is received, the same new number can be added for Inventory again, each on its own row." (item 31) | Later. A number already in Inventory is still refused (PR-S1-117) | He says "please test against this note" |
| S2-R19: "Clicking one that is ticked or shows a minus clears all its parts" | Review 79: "After one part is ticked, a click ticks the rest of that vendor's parts, even if the box shows a minus." | Later, only on the Receive tab | "This exception to S2-R19 is only on the Receive tab" |
| S2-R30: the bar takes the toolbar's place | Review 75: "Search, Group By and Assignee stay usable next to the bar while parts are ticked" (item 33) | Later | He lists the four items that are hidden |
| S1-R44: + Add Part "works exactly as + Add Part on a work order today" | Review 59: "When the work order has more than one line, + Add Part under its group always asks "Which line is this part for?"" | Later | "This is an exception to S1-R44" |
| S1-R19: an edit shows "at once", costs with two decimals | Question 3: "There are no live updates". Item 29: "saved with up to five decimals" | Later | Direct answer to the same sentence |
| S3-R25: an empty PO stays | Review 80: "If the old PO is left empty, it is deleted, unless it has a vendor invoice. This is an exception to S3-R25." (item 30) | Later, only after a vendor change on Receive | He names the exception |
| S1-R48 table: the messages show "when + Add Part ... has no part number" (after a click) | Question 104: "Save is disabled, with the tooltip "Still needed: [fields]."" | Later. The two part number messages still show, once Destination, Description and Qty are filled | He keeps both messages in the same answer |

**The name of the row's button.** Question 104 calls it "Save". I agree with groups 4 and 6, so 13 tests now click "Save" on the add-part row: PR-S1-108, 109, 112, 113, 114, 115, 116, 117, 118, 119, 121, 122 and 151. "Add Part" stays on the toolbar, on PO detail and inside the "Which line is this part for?" box. PR-S1-117 and PR-S1-121 had no description, so Save would have stayed off; both now type one.

## (b) Open question

**NEW-1-1. A teammate deletes the part while I am editing it on Tasks. Which message shows?**
Example: Ana types a new cost on a hose on Auth To Order. Before Ana clicks Save, a teammate deletes the hose from the work order.
- S1-R21 (PRD): when the save fails, "Couldn't save." shows with Try Again.
- Question 14: "if someone else changed that same part or its PO line since the list loaded, this message shows with Refresh beside the button: "This part changed. Refresh to see the latest details. Your entries will be kept.""
- Option A (recommended): "Couldn't save." Reason: a deleted part cannot be refreshed and its entries cannot be kept, so the other sentence would be untrue.
- Option B: "This part changed..." for a deleted part too.
Tests PR-S1-80 and PR-S1-107 follow option A, as today. They are not held.

## (c) Seen in other groups' tests, and overlaps

- I left out my own versions of tests that other groups already have in out/, after comparing the steps: PR-F5-2-14, PR-F5-3-13, PR-F5-3-14, PR-F5-4-40, PR-F5-4-42, PR-F5-4-44, PR-F5-4-45, PR-F5-5-03, PR-F5-5-05, PR-F5-5-13, PR-F5-5-14, PR-F5-5-15 and PR-F5-6-04. POINTS-1 names them, so they must not be dropped.
- **PR-F5-4-41 and my PR-F5-1-37** overlap. Mine also proves that a line not yet approved is offered from the group's link. Keep mine if only one is wanted.
- PR-F5-5-02 and my PR-F5-1-10 both move the shares on a Fixed Line Total line. Theirs does it at receipt, mine on the Requested tab with the amounts worked out. Keep both.
- PR-F5-2-07 and my PR-F5-1-36: theirs uses Add Part on PO detail, mine the + Add Part link on Tasks. Keep both.
- PR-INV-080 (group 6) has the same flow as PR-F5-1-43, without the exact failure message, "Retry" and the success message. One of the two is enough if PR-INV-080 gets those words.
- PR-S6-32 (group 3): its tooltip on one part is "Receive one vendor at a time. Untick the other vendor to pick this one." Review 79 gives the short "Receive one vendor at a time." only for select all and group checkboxes. Both can be true; no change asked.
- PR-D-95 (group 6): its step still clicks "Add Part" on the row, if group 6 has not changed it.
- PR-D-81 (group 6) is the design version of the PO column tooltip. His new sentence is in PR-F5-1-29.
- PR-S1-62 (mine, confirmed) lists the Receive columns. Question 100 (group 6) decides where Status sits; compare the two.

## (d) Not possible by hand

- **R17, Open API:** 0 still to come after a Cancel can only be read through the API. PR-A2-07 stays as it is, waiting for SV-14670.
- **PR-S1-33** stays held: the loading moment is too short to see by hand.
- **PR-F5-1-43** needs a developer to break and restore the Accounting Hub connection on staging, as PR-INV-080 does.
- **PR-S1-95 and PR-F5-1-31** need quick typing while a save runs.
- **RT3** (the last line of a PO with a vendor invoice) can be done by hand: group 2's PR-F5-2-09. My PR-F5-1-15 uses the same set-up, a receipt whose "Qty Received" is changed to 0 with "Edit Vendor Invoice". The PRD gives no message for RT3.

QuickBooks US and Canada: none of my points changes what is sent to QuickBooks. C58.13 is for shops on Accounting Hub only.

## (e) Pictures now out of date (still attached)

- flow9-9-2 on PR-S2-56: PO detail without Cost and Total Cost.
- Pictures that show the bar over the whole toolbar, on the tests about ticked parts.
- flow1-1-36 on PR-S1-100: I did not open it again; compare its words with the new one-line text.

## (f) Staging "before" records needed

- **PR-F5-1-44:** before the feature reaches staging, a work order part with quantity 3, 1 received with "Receive As Order Fulfilled", so its PO closed while 2 are still Awaiting. Not made yet. Write its PO number into the test.
- **PR-S1-139:** the exact end time of the "New" pill, from Engineering at release.
- PR-S1-34's method is needed for PR-F5-1-14: an order placed 11 days ahead.

## (g) Reading coverage

| File | Lines | 100% |
|---|---|---|
| WORKER-BRIEF.md | all | yes |
| COMMENT-1105199142-2026-12-27.md | 1-180 | yes |
| ANSWERS-CHANGED.md | 1-1074 | yes |
| cases-1.txt (241 tests) | 1-7966 | yes |
| CONFLUENCE-943128585-v146 (PRD) | 180-340 (stories 1 and 2) | those stories yes, other stories only the requirements cited: **no** |
| RULES-61-96.md | Rule 117 amendments 14 to 17, Rules 134 to 138 | those parts yes |
| LESSONS-REGISTER.md | L-36 to L-44 | those rows yes |
| cases-2 to cases-6.txt | searched by words | **no** |
| NOTES-4.md and NOTES-6.md | part (c) | part (c) only |
| DRAFTS-2 to DRAFTS-6 | all new titles, 23 tests read in full | **no** |
| Design pictures | 1-1-17, 1-1-19, 20-20-10 opened | the others **not** opened again |
