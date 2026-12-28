# Notes, group 6 (design tests and "stays as today" tests), 28 Dec 2026

228 tests read. 189 confirmed, 34 to change, 5 to retire, 6 new. 11 held design tests are released, 5 held ones retired. One test is newly held on a question (PR-INV-090). PR-INV-084 and PR-INV-084-2 stay held as before (they need Open API calls).

## (a) Where his own statements differ
1. **Receive Parts, Destination and PO columns.** PRD Review R40 (27 Dec 19:06): "The PRD is right in all 14 points. The design follows the PRD." PRD S6-R26: "There is no destination column." Question page Q99 (26 Dec): "Receive Parts has its own Destination and PO columns, as in the design." The PRD comment (27 Dec 21:59, item 37) is newest: "Destination and PO are two columns, as in the design." The two columns hold (PR-D-71).
2. **Quick Receive's first row.** PRD S6-R43: "Quick Receive opens an empty receive window". Q111 and comment item 37: "Quick Receive opens with one row". The row holds (PR-D-41, PR-D-87).
3. **Create Return and Create Credit.** PRD S7-R19: "They are grey". Q110 (26 Dec): "They are standard white secondary buttons, on the vendor invoice page only". White holds (PR-D-50).
4. **Cost on PO detail.** PRD S2-R32 shows no cost there. Comment item 17: "Staff with See Financial Data see Cost and Total Cost after State". The comment holds and says so itself (PR-D-43).
5. **Next PO number.** PRD S3-R3: "Where a next-number preview is available ... refresh it each time the new PO action opens." Comment item 16: "The New PO window shows no next-number preview (S3-R3). Only the "Save now and add the details later?" confirm shows one". The comment holds (PR-D-42).
6. **Toolbar while parts are ticked.** PRD S2-R30 puts the bar in place of the toolbar. Comment item 33: "Search, Group By and Assignee stay usable, and the bar replaces only Drafts, Quick Receive, Add Part and ⋮." The comment holds (PR-D-23).
7. **PO of a deleted job.** PRD S5-R7: "the work order and its PO are deleted". Comment item 7 and Q88 make an exception when every received part was returned. The exception holds (PR-INV-018).
8. **Alternate numbers.** PRD S14-R1 says staff "link numbers in the Part Library". Comment item 54: "Staff link them from the Inventory page, not the Part Library." The comment holds (PR-D-51).

## (b) Question still open
**NEW-6-1. PO and Receiving: may a job part be received while its part number is still empty?** (holds PR-INV-090, "A part with no part number ...", run on staging)
- Example: a work order holds "Custom Bracket", quantity 1, with no part number, ordered from Napa. It arrives and staff open Receive Parts.
- On staging today (picture of 21 Dec) "Missing part number" shows in red and "Receive Parts (1)" is greyed out until a number is typed. PRD S6-R38 lists the reasons that keep the button off, and a missing part number is not one of them. For Quick Receive he did give "Part number is required ..." (Q33), but not for Receive Parts.
- a. **(recommended)** As today: it cannot be received until a part number is typed. "Missing part number" shows. It matches Quick Receive and keeps parts without a number out of the records. If he picks this, please also ask where it comes in S6-R38's order of tooltips.
- b. It can be received without a number. Nothing is added to Inventory.
- The draft is written for a.

## (c) Seen in other groups' tests (not changed by me)
- **Group 1, the "unsaved changes" window (Q94, my point, their tests):** PR-S1-100, 102, 103 and 104 accept "1 lines also passes", and PR-S1-102 has "1 line need finishing before they can be saved. Finish them or keep editing." Now exact: "You have unsaved changes on 1 line." and "1 line needs finishing before it can be saved. Finish it or keep editing." There is no subtitle. **Please make sure group 1 makes this change; Q94 is not fully covered without it.**
- Group 1, PR-S1-32: the parts are "marked as not refreshed". He says the rows look as before and the red box also reads "The parts below were not refreshed." (Q114).
- Group 1, PR-S2-46: "The bar takes the toolbar's place, full width" (comment item 33).
- Group 1, PR-S2-56: "no cost per line" on PO detail (comment item 17).
- Group 1, the Add Part row on Tasks (PR-S1-108, 114, 117, 118, 122 and others): the tests click "Add Part" on the row. The design (board 1.16) and Q104 call that button "Save". My drafts use "Save".
- Group 1, PR-S1-117 and PR-S1-118: they type no description, or no number, and expect a message after a click. Q104 says Save is off until Destination, Description and Qty are filled, so PR-S1-117 needs a description before its message can show.
- Group 2, PR-S3-22: checks the next number in the New PO window. It now shows only in the "Save now and add the details later?" question (comment item 16).
- Group 2, PR-S8-01 and Q112: no test checks the message for a Complete work order ("Cannot create invoice. All vendor parts must be received before completing the work order.") or the review case ("Complete every line and review this work order before invoicing."). PR-INV-041-4 checks the not-Complete case. Group 4's PR-S13-128 step 5 could carry the first message word for word.
- Group 3, PR-S6-74 steps 7 to 9, PR-S6-71 and PR-S6-77: Quick Receive opens with one blank row, so "+ Add Part" adds a second one (Q111).
- Group 4, PR-S13-26: the discount tooltip belongs to the "+ Vendor charge" link, not to the amount box (Q109).
- Another worker's files in the shared scratch folder and mine clashed once (names c04 to c07). No repository file was touched.

## (d) Not possible by hand, or not fully
- Nothing owned by this group is left out for this reason.
- PR-F5-6-02: he says a negative cost "shows today's own message". The words are not recorded anywhere we hold, so the test checks only that the part is refused with a message about the cost. A staging picture would give the words.

## (e) Pictures now out of date (still attached, kept as the brief asks)
- flow2-2-1 (New PO with its number showing): PR-D-42, and also attached to PR-INV-009, 009-2, 035 and 037.
- flow9-9-2 (PO detail with no Cost columns): PR-D-43.
- flow1-1-1 and flow1-1-9a (black bar over the whole toolbar): PR-D-23.
- main-tasks-drafts and flow2-2-8 (Drafts columns in the old order): PR-D-69, PR-D-32, PR-D-19.
- main-tasks-receive (Status before PO, narrow Qty): PR-D-72, PR-D-08.
- main-receive-modal-from-po, flow3-3-1 and flow20-20-11 ("Receive parts", cut-off descriptions, $0.00 in the first row): PR-D-70, 71, 73, 87.
- main-new-po (table wider than the window): PR-D-74, PR-D-42.
- flow3-3-3 ("+ Add Vendor Charge" with an info icon): PR-D-85, PR-D-37.
- flow16-16-9 and flow14-14-4 (button colours, buttons on the history page): PR-D-50.
- flow1-1-19 (dialog titled "Discard Part"): PR-D-56.
- flow14-14-3 (Credits with no marker): PR-INV-022-2, 064 and 064-2.
- flow3-3-6 (Receive from a PO) on PR-INV-032 does not show the Purchase Orders search. flow9-9-1 would suit it better.

## (f) Staging "before" records needed
- PR-INV-062: vendor invoice PR-INV-62-1 with no receiver does not exist yet.
- PR-INV-074: only one of its three purchase orders exists.
- PR-INV-049-3 and PR-INV-063: no "Vendor Bill Export" entry was found under Reports on staging today.
- PR-INV-083: no "before" pictures attached.
- Useful extra: a picture of today's message for a negative cost (PR-F5-6-02).

## (g) Reading coverage
| File | Lines read | 100% |
|---|---|---|
| WORKER-BRIEF.md | all | yes |
| COMMENT-1105199142-2026-12-27.md | 1-180 | yes |
| ANSWERS-CHANGED.md | 1-1074 | yes |
| cases-6.txt (228 tests) | all | yes |
| RULES-61-96.md, Rule 117 amendments 14 to 17 | 2947-3043 | yes, those sections |
| LESSONS-REGISTER.md, L-36 to L-44 | rows 44-52 | yes |
| CONFLUENCE-943128585-v146 (PRD) | only the requirement lines my tests and points name, searched by number | **no** |
| CONFLUENCE-943128585-comments-read-2026-12-24.md | 1-174 | yes (no further change to a test of this group) |
| RULES-61-96.md, Rules 134 to 137 | full text | yes |
| Cases of groups 1 to 5 | searched by word, about 60 tests read in full | **no**, not my group |
