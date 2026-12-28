# Notes, group 2 (receiving): Q128, Q131, Q136, Q137, Q138, Q143, Q144, Q145, Q150, PRD Review q27, q36, q45

## Totals
33 drafts: 3 changed (PR-INV-090 released from hold, PR-S6-71, PR-TP-C-06), 30 new (PR-F6-2-01 to 30), 0 retired. q36 needs nothing: the 28 Dec tests already follow it.

## Retire proposals
None.

## Live tests that were untrue
| Test | Live wording | Answer |
|---|---|---|
| PR-INV-090 (10007655) | HOLD, waiting on question 128 | Q128: "a part with no part number can't be received until staff type one." The tooltip is added at step 8. "Before" pictures stay valid (greyed button, "Missing part number"); the tooltip is new wording, so it is not compared with them. |
| PR-S6-71 (10006987) | On an Inventory row: "Sell Price" fills in with $15.00, then is changed to $18.00 | Q143: "While Destination is Inventory, the Sell Price box is empty and read-only, even after a cost is typed." |
| PR-TP-C-06 (10007969) | "Its price still reads $60.00" on a No Charge work order | Q138: "On internal or no-charge work, the customer price stays $0.00." Internal Work Orders PRD v1.4 S2-R4: such a work order shows "no sell prices". |

## Contradictions between statements
1. **What a No Charge or Internal work order shows.** Q138: "the customer price stays $0.00". Internal Work Orders PRD v1.4 S2-R4: "no sell prices". Read together: nothing is charged and no sell price is displayed. PR-TP-C-06 and PR-S9-34 check that no sell price shows. PR-TP-C-07 (one no-charge line on a billable work order) keeps $0.00, from S12-R3.
2. **Design and Q143.** The design lets staff type a price on an Inventory row in Quick Receive. Ammar says to follow the note. The picture kept on PR-S6-71 shows a work order row, so it agrees.
3. **Order of two messages.** Q128: the part number message "comes last in S6-R38's order". Q144: the quantity message "shows after the other messages in S6-R38". Which of the two shows first when both are wrong is only implied (part number first), so no test checks it.

## Open questions (not guessed)
1. **Bulk receive page (Q128):** the answer says a part there "can't be received until staff type one". The design picture of that page (flow9-9-5) shows part numbers as plain text, with no box. Can the number be typed on the bulk page itself, or only in Receive Parts, Tasks or PO detail? PR-F6-2-03 checks only the disabled button, its tooltip and unticking.
2. **Bulk receive page (Q144):** the answer names Receive Parts and Save to Saved Invoice. It does not name the bulk page for a quantity of 0. No test written for it.

## Points for the coordinator to know
- PR-TP-D-10 (group outside mine) clicks "Receive Parts (1)" in Continue Receiving; S6-R38 calls that button "Save to Saved Invoice (N)". Not changed.
- PR-F6-2-15 uses today's return window labels ("Return", "Return Reason", "Quantity") from the app playbook. The PRD does not name them.
- PR-F6-2-30 does not name the edit button or window for bin quantities, because no source gives today's exact label.
- PR-F6-2-28 needs sign-ins for two organizations.

## Not possible by hand
- q45: "Staff don't add -1 or -2 to the number" is an instruction to staff; the app shows nothing.

## Staging "before" pictures
No new test needs them. PR-INV-090 already has its three.

## QuickBooks US and Canada
Only q27 and q45 touch QuickBooks. The duplicate check compares organization, books, vendor and number before anything is sent, so tax and country cannot change it; PR-S17-12 covers one shared QuickBooks company. For q45, whether a correction waits depends on Accounting Hub period closing only; PR-S9-45 covers QuickBooks. PR-F6-2-05, 26, 28 and 29 use locations with no connection.

## What I read
| Source | Read |
|---|---|
| BRIEF.md, AMMAR-ANSWERS-127-152.md, AMMAR-PRD-REVIEW-NEWER.md, fifth-list WORKER-BRIEF.md and OPEN-QUESTIONS.md | in full |
| PRD comment of 27 Dec 2026 (62 items) | in full |
| Case format rules (117 amendments, 134 to 137 and later) | RULES-61-96.md lines 2947-3060 and 3582-3700 |
| PRD v146 | story 6 in full (lines 515-578, 1269, 1315-1320); the named rules of stories 1, 3, 5, 7, 9, 10, 13, 14 and 17 only |
| Internal Work Orders PRD v1.4 | S2-R4, S2-R11, S2-R19 only, as quoted in our repository |
| cases-all.txt (1,540 tests) | searched by rule number, screen wording and record type; the tests on these points read in full, the rest seen by title or not at all |
| Design pictures | flow3-3-1, 9-9-5, 20-20-13, 8-8-3 opened |

Searches: S6-R38, S6-R37, S6-R9, S6-R40, S1-R43, S5-R5/R6/R10, S9-R20/R21/R30/R36, S13-R16/R18, S17-R3, S3-R7; "Quick Receive" with Sell Price, bin or part sale; "Save to Saved Invoice"; "Fixed Line Total"; "Fixed Labor"; "Discard entered"; "Qty Received" changes; "Accounting Hub" with locations. A script listed every test that types a Sell Price in Quick Receive: only PR-S6-71 did it on an Inventory row.
