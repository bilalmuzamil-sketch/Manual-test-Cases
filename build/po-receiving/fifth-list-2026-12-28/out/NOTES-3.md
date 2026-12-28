# Notes, group 3 (stories 6, 10, 14: receiving, freight, part numbers), 28 Dec 2026

194 tests read. 150 confirmed, 43 to change, 1 to retire, 32 new. The 5 tests held on the product owner are released (PR-S6-42, PR-S6-82, PR-TP-B-18, PR-S10-05, PR-S10-07). Two more were held because "a save failure cannot be caused by hand" (PR-S10-31, PR-S10-36). They are released too: a tester turns the network off, as in PR-S6-81. Nothing new is held on the product owner. One new test (PR-F5-3-32) waits for the Open API work, like the other API tests.

## (a) Where statements differ, and which holds
1. **Destination and PO columns.** PRD S6-R26: "There is no destination column." Comment item 37: "Destination and PO are two columns, as in the design." The comment is newest and holds.
2. **First row of Quick Receive.** PRD S6-R43: "Quick Receive opens an empty receive window". Comment item 37: "Quick Receive opens with one row: Destination Inventory, Qty 1, and Cost and Sell Price blank." The comment holds. This changes 16 tests that clicked "+ Add Part" first or expected an empty window (PR-S6-69, 71 to 77, 79, 80, 81, 84, PR-TP-B-04, 05, 06, PR-A2-19). Points raised by group 6 on PR-S6-71, 72, 73, 74, 77 and PR-A2-19 were right and are fixed.
3. **Cancel or X in Add Freight.** PRD S10-R1 says it removes the freight. Comment item 40: "Cancel or X in Add Freight keeps freight already added". The comment holds.
4. **Freight on lines received later.** PRD S10-R6 says they carry no share. Comment item 40: that "applies only when no new freight is typed." The comment holds.
5. **Where alternate numbers are linked.** PRD S14-R1: "link numbers in the Part Library". Comment item 54: "Staff link them from the Inventory page, not the Part Library." The comment holds.
6. **Suggestions in Receive Parts.** PRD S6-R6, first sentence. Comment item 36: "Receive Parts has no search or suggestion list, so S6-R6's first sentence doesn't apply". The comment holds.
7. **Changing the vendor.** PRD S6-R37 says the parts being received move to the new vendor. Comment item 35 limits this to a job's PO with one vendor and locks the vendor for stock POs. The comment holds.
8. **After the final receipt.** PRD S6-R10 against S6-R25. Comment item 39: "Vendor Invoices opens only after a PO's final receipt started from PO detail." The comment holds.
9. **Job lines without See Financial Data.** PRD S6-R46 and S6-R50 describe them. Comment item 38: those parts "don't apply." The comment holds.
10. **Parts with no vendor.** The design ticks them. PRD Review question 24: "They start unticked". The answer holds (PR-S6-85).
11. **Vendor charge link.** The design reads "+ Add Vendor Charge" with an info icon. Question 109: "The link reads "+ Vendor charge"." The answer holds (PR-S6-65).
12. **Core charges in the default tax.** The design leaves them out. Comment item 53 keeps them in. PR-A2-28 already says so.

## (b) Questions
**No test of this group waits on a question.** One small point can go in the next list:
- **PO and Receiving: when do unsaved carrier invoice details make Receive Parts ask "Discard entered details?"** PRD Review question 70 counts "Carrier invoice details typed but not saved". The carrier invoice box has its own Cancel and X. Example: staff open "+ Record Carrier Invoice", type $45.00, click Cancel on the box, then click X on Receive Parts.
  - a. **(recommended)** Details dropped with the box's own Cancel no longer count. Details added to the receipt that is not saved yet do count. This is how freight works.
  - b. Anything ever typed in the box counts.

**NEW-6-1 (group 6): may a job part be received while its part number is empty?** I looked in all his answers, the PRD comment and PRD stories 6 and 14. **Nothing settles it, so the question should be asked.** What is written:
- S6-R38 lists what keeps the button off on Receive Parts, in order. A missing part number is not in the list.
- S14-R1 says staff fill in a missing number on an inventory line, and "the number can't be edited once any of the line is received". It does not say the number must be filled in first.
- S6-R46 and question 33 require a part number, but only in Quick Receive.
- I support group 6's option a (as on staging today, it cannot be received until a number is typed). If it could be received empty, it would stay empty, because the number locks at receipt.
- If he picks a, he must also give the tooltip and its place in S6-R38's order, and say whether it covers inventory lines and the bulk receive page too.
- **No test of mine contradicts PR-INV-090.** PR-S6-26, PR-S14-10, PR-S14-11 and PR-S14-44 fill the number in before receiving. PR-S14-07 and PR-S14-17 only check whether the empty number can be edited and never receive the part.

## (c) Seen in other groups' tests (not changed by me)
- Group 4, PR-S13-80: right about which work orders are offered, but needs an approved line, an authorized part sale and no first "+ Add Part" step.
- Group 4, PR-S13-14: starts Quick Receive with "+ Add Part" and an "empty window".
- Group 4, PR-S13-01: shows destination and PO under the description. They are now columns.
- Group 6, PR-D-41: "+ Add Part" and the first row. PR-D-71 and PR-D-85: settled by questions 99 and 109 (group 6 has handled them).
- Group 2, PR-S3-07 and PR-S3-08: comment item 22 settles what they waited for (the question opens on Add).
- Group 2, PR-S16-27: numbers are linked in the Inventory page's "Part Numbers" window.
- Group 2, PR-S16-34: Receive Later for staff without purchasing rights. Check it against comment item 38.
- Group 5, PR-S15-56: tooltip wording, check against question 33.
- Group 1, PR-S2-14 and PR-S2-20 to 25: they treat Add Part on PO detail as a row with "Save". The design (boards 9.2 and 9.11) shows an Add Part window with "Add" and "Save & Close". My PR-S6-50, PR-S6-58 and PR-F5-3-23 follow the design. The two groups must match.
- Group 6 says the button on the Tasks add-part row reads "Save" (question 104). I use "Save" in PR-S14-42 and PR-F5-3-24.
- PR-S9-58, the job-line test he asked to remove, is already gone.

## (d) Not possible by hand
- PR-F5-3-32 (the number without periods in the Open API) needs an API tool. It waits for SV-14670 like the other API tests.
- Question 69: no user can be set up who can link numbers but not see the other part. He says it needs no test, so PR-S14-31 is retired.

## (e) Pictures now out of date (still attached, as the brief asks)
- flow5-5-7 and flow5-5-8: "+ Add Vendor Charge" with an info icon, and a vendor that can be changed for several jobs.
- flow3-3-3, flow4-4-1 and flow4-4-2: the same link name.
- flow20-20-2: check its first part row against comment item 37.

## (f) Staging "before" records needed (before the feature reaches staging)
- **PR-F5-3-30:** inventory part "PR-F5-3-30-332.34", a work order part typed as "PR-F5-3-30-33234", received on vendor invoice "PR-F5-3-30-INV". Picture: the Part Library page of 332.34 with the location's row open and the receipt listed.
- **PR-F5-3-31:** inventory part "PR-F5-3-31-332.34" at 3, then 2 received on a stock PO line typed as "PR-F5-3-31-33234". Picture: Inventory showing 5 on one part.
- Both must be made on staging. His own example is on production and cannot be used.

## (g) Reading coverage
| File | Lines read | 100% |
|---|---|---|
| WORKER-BRIEF.md, POINTS.json, groups.json | all | yes |
| COMMENT-1105199142-2026-12-27.md | all | yes |
| ANSWERS-CHANGED.md | all | yes |
| cases-3.txt (194 tests) | all | yes |
| CONFLUENCE-943128585-v146 (PRD) | 515-578, 744-767, 962-989, the message table rows of stories 6, 10 and 14, and each requirement my tests name | **no**, other stories only where named |
| CONFLUENCE-943128585-comments-read-2026-12-24.md | 1-174 | yes |
| NOTES-6.md | all | yes |
| Cases of groups 1, 2, 4, 5, 6 | searched by word, the tests named above read in full | **no**, not my group |
| Design pictures | boards 9.11, 5.8, 20.16, 4.1, 4.2, 12.2 | **no**, only those my points needed |
