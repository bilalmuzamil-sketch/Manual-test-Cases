# Notes, group 3 (freight, vendor invoices, credits, QuickBooks, reports), 28 Dec 2026

15 live tests change (13 come off HOLD), 65 new tests, no retire proposal.

## Retire proposals
None. Every live test found for these points stays true.

## Contradictions (the later statement is followed)
1. First cost on a part that already has a typed price. PRD S9-R24 names only a line with no price. PRD comment of 27 Dec, item 6: "A price typed before the part had a cost is replaced at its first cost by the price from the work order's tier, Default included". PR-F6-3-65 follows item 6.
2. Freight after an edit. PRD S10-R6: "An edit doesn't re-split". Question 142: "Only a change to the freight amount changes them, so that they still add up to the freight (S10-R7)." The answer explains the PRD sentence. PR-S10-17 (quantity change) stays true.
3. Question 40 on "Fast POs PRD Review" (key q76) says the design differs from the PRD in 15 places, and the PRD wins. Pictures attached to PR-S6-77 and PR-S13-46 can still show the design's version.

## Open questions
1. Question 132: "The tech plan names only three of these reports, so engineering still has to confirm that the build covers the rest." The 12 tests are released because the answer says "you can start the 12 tests from it". If a report other than Sales By Customer, Sales By Representative or Parts Velocity shows a number instead of Cost Pending, that needs engineering's confirmation, not only a defect.
2. Question 132: one row that adds up several parts (a tier, a category, an advisor) with one known and one missing cost. Is that row "a total" (number with Cost Pending beside it) or a value (Cost Pending only)? Not stated. No test mixes the two in one row. Only the report total in PR-F5-5-23 does.
3. Question 127: does a US correction that is only tax show on Reports › QB Unexported? The answer says only "no QB Unexported badge". No test claims anything about the report.

## For Build Verification (words or places the sources do not give)
- PR-F6-3-28: the button that adds freight on the Edit Vendor Invoice form is called "+ Add Freight" here, as on Receive Parts.
- PR-F6-3-54 and -55: whether Cancel Return and Delete Return ask to confirm. Step 8 is worded for both.
- PR-F6-3-63 and -64: where the Vendor Credit Memo export and the Vendor Bill Export are opened. Our staging "before" check found no Vendor Bill Export entry in the Reports menu.
- PR-F5-5-23: that the Sales report has a Parts Cost total and a Margin total, and how many decimals Margin shows. The live test read only the revenue and Profit totals. The rule is in PRD comment item 59: "Cost, profit and margin totals count only items with a known cost".
- PR-F6-3-46 and PR-F6-3-02: the name of the vendor payment action in the row menu. The live tests use the same words.
- PR-F6-3-04 and -09 and PR-F5-5-31 need Settings › Work Orders › "Internal Work Orders". Question 84 on the review page (q102, point 4): "The Internal and No Charge part starts once Internal Work Orders is released."

## QuickBooks countries
- Question 127: US (PR-F5-5-40, PR-F6-3-01, -02) and Canada (PR-F6-3-03), because Canada sends the tax.
- Question 147: US (PR-F6-3-32) and Canada (PR-F6-3-33). The discount row is checked in Accounting Hub (PR-F6-3-35). In QuickBooks it uses the same mapping row, with no tax, so the country cannot change it.
- Questions 133, 148 and 149: the country cannot matter. They are about the number, a badge, buttons, a report, or sending nothing, and the examples have no tax.
- Questions 132, 141, 142 and 151: ShopView only.

## Not possible by hand
- S13-R15, "the Open API": needs a program.
- Question 149, "Staff make the same change in QuickBooks themselves": a work instruction, not app behaviour.

## Staging "before" needs
- None new. PR-F5-5-33 keeps its record (work order S2-62710, invoiced 12/28/2026) and its "Before files" block.

## For whoever writes the updates
- Field `live_preconditions_tail_html` on PR-F5-5-33, PR-S6-77 and PR-S13-46 holds the picture or "Before files" block that stands below the preconditions in the live test. Keep it as it is.
- PR-S13-46 gets a new title, because the test now covers three buttons.
- To make a send to QuickBooks fail, the tests clear the Freight account mapping. Map it again after the run, and do not run these tests beside other QuickBooks tests at the same location.

## What I read
- BRIEF.md, AMMAR-ANSWERS-127-152.md and AMMAR-PRD-REVIEW-NEWER.md: all.
- questions-2026-12-28b/seed/q132 to q152, OPEN-QUESTIONS.md 127 to 131, PRD-REVIEW-QUESTIONS.json: the keys the brief names, q76 and q102.
- PRD v146: the requirements named in the drafts' source and refs fields. PRD comment of 27 Dec: the matching items, mainly 6, 9, 48 and 59.
- fifth-list WORKER-BRIEF.md (Work, Output 1 to 3), Rule 117 fourteenth to seventeenth amendments, Rules 134 to 137.
- cases-all.txt: searched by script over all 1,540 tests, not read whole. Final check of the search terms, with the number of live tests each finds: S7-R8 10, S7-R9 2, S9-R14 14, S9-R24 6, S10-R6 18, S10-R7 10, S10-R17 2, S11-R17 9, S11-R20 20, S11-R25 12, S13-R15 14, S13-R19 9, S13-R44 11, S13-R57 31, S13-R62 3, S13-R64 8, S13-R67 4, S13-N4 3, S17-R1 12, S17-R4 15, S18-R13 3, S18-R14 2, Cost Pending 14, Mark as Exported 2, Unapplied 9, return or credit 0, Needs Freight Review 10, Don't split 5, Edit Freight 9, Not A Separate 16, Correct Number 8, Cancel Return 0, Delete Return 0, Credit Memo 0, Vendor Bill Export 10, 21 char 4, Redo parts cost 0.
