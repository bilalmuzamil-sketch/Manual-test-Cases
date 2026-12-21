# PO and Receiving — design cases checked again against the whole PRD (21 Dec 2026)

**Feature squad:** PO and Receiving ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714) · **PO:** Ammar Mughamis · **PRD:** Confluence 943128585 v146 ("Draft v1.3", 20 Dec 2026) · **Design:** claude.ai artifact EGZySpWd8PyEb7DSxmiHsV, version 1797792174-b3a8 · **Ordered by:** the QA lead ("Full PRD re-read", 21 Dec 2026) · **File changed:** `drafts/DRAFTS-W9-2026-12-21.json` only (top-level keys unchanged).

## Result

| Verdict | Count |
|---|---|
| CONFIRMED | 62 (including the 23 held design versions PR-D-60..77 and 80..84, whose questions are still open) |
| CHANGE | 22 |
| NEW | 3 (held design versions PR-D-85, PR-D-86, PR-D-87) |
| New PO questions | 3 (148, 149, 150) in `drafts/PO-QUESTIONS-DESIGN-REREAD-2026-12-21.md` |

Total design cases: 84 → 87. Gates after the edit: `merge_drafts.py` reports 0 problems (1,189 drafts, 161 held, 30 developer-only); `tester_readiness_check.py build/po-receiving --sample 0` exits 0; `timing_coverage_check.py … --proposals` reports RESULT: PASS.

## Reading coverage (Rule 119: every line read)

| File | Size | Lines | Line ranges read | Read |
|---|---|---|---|---|
| `sources/split/PRD-part1-header-to-story5.md` | 106,233 bytes | 495 | 1-99, 100-222, 223-316, 317-458, 459-495 | 100% |
| `sources/split/PRD-part2-story6-to-story13.md` | 107,530 bytes | 446 | 1-77, 78-223, 224-375, 376-395, 396-420, 421-446 | 100% |
| `sources/split/PRD-part3-story14-to-end.md` | 157,308 bytes | 538 | 1-146, 147-313, 314-429, 430-466, 467-482, 483-500, 501-521, 522-538 | 100% |
| PRD v146 in total | 371,071 bytes | 1,479 | all | 100% |
| `drafts/DRAFTS-W9-2026-12-21.json` (all 84 design drafts, as a readable extract of 1,419 lines / 122,652 bytes) | 180,317 bytes before the edit | 84 cases | 1-480, 480-1419 | 100% |

Two reads came back too long and were cut off (part 2, lines 376-446, and part 3, lines 430-538). Both were read again in smaller ranges, as listed above.

Targeted reads to settle CHANGE versus QUESTION:
- `DESIGN-DIVERGENCE-REGISTER.json`: all 48 differences, 8 settled and 5 not-shown rows, searched by topic.
- `PO-QUESTIONS-ALL-2026-12-21.md`: questions 50, 57, 75, 132 and 146-147, plus the layout; every topic searched.
- `design-2026-12-21/TEXT-INVENTORY-CLASSIFIED.json`: rows for every topic.
- `design-2026-12-21/DESIGN-VISUAL-INVENTORY.md`: button styles and the "No part lines on this PO yet." row.
- Design pictures looked at: 20.2, 20.11, 2.3, 14.4 and 16.9.
- `ALL-DRAFTS-2026-12-21.json`, checked by script for the requirement coverage of every PRD look item.

## How each case was judged

For each look item in the PRD (layout, order, colour, words on screen, focus, placement), I checked which design case uses it and whether that case's expected result matches the PRD. Expected results come from the PRD. The design is the source only for the look the PRD leaves open, and the app was never used.

A PRD look item with no design case was checked against every draft (story, invariant and design) by script. Every such item already has a story case, for example:
- New pill: PR-S1-139
- No Parts Yet: PR-S1-142/143
- Overdue: PR-S1-34..42
- Expand All: PR-S1-69
- Highlight fade: PR-S1-91/99/138
- Received By: PR-S13-65
- Blue information alert: PR-S13-101
- Vendor invoice ⋮ order: PR-S13-66
- History pages: PR-S15-33/34
- Empty Inventory message: PR-S2-44
- Every §8 message

So no new PRD-version design case was needed. The three NEW cases are the held design versions that Rule 130 requires for the three new design-vs-PRD differences.

## Verdict for every design case

| Key | Title | Verdict | Why (PRD id) |
|---|---|---|---|
| PR-D-01 | Design: Tasks is listed under Supply Chain in the Parts menu | CONFIRMED | Matches PRD v146 (S1-R1, S1-R36); the design is the source only for the look the PRD leaves open. |
| PR-D-02 | Design: Tasks shows four tabs in order and opens on Requested | CONFIRMED | Matches PRD v146 (S1-R2, S1-R36); the design is the source only for the look the PRD leaves open. |
| PR-D-03 | Design: Auth To Order tab is hidden when ordering is not required | CONFIRMED | Matches PRD v146 (S1-R2, S1-R15); the design is the source only for the look the PRD leaves open. |
| PR-D-04 | Design: Tasks toolbar shows its controls in the right order | CONFIRMED | Matches PRD v146 (S1-R36, S1-R42, S3-R15, S1-R33, S1-R45); the design is the source only for the look the PRD leaves open. |
| PR-D-05 | Design: Requested tab shows its columns in order | CHANGE | S1-R30. The setup gave the part a $25.00 sell price and also said "no sell price entered". The sell price was removed, and a line now checks that Margin is blank. |
| PR-D-06 | Design: Auth To Order tab shows its columns in order | CONFIRMED | Matches PRD v146 (S1-R46, S1-R47, S1-R29); the design is the source only for the look the PRD leaves open. |
| PR-D-07 | Design: Inventory tab shows its columns in order | CONFIRMED | Matches PRD v146 (S2-R27, S1-R18, S1-R46, S1-R47); the design is the source only for the look the PRD leaves open. |
| PR-D-08 | Design: Receive tab shows PO, PO Created and Status and has no Margin | CHANGE | S1-R47, S1-R54, S1-R39. The draft followed the design order (Vendor, Status, PO). The case now checks that PO is directly after Vendor, PO Created is directly after PO, and Status shows on Receive only. Question 135 / PR-D-72 keeps the design order. |
| PR-D-09 | Design: Tasks column headers are grey, bold and not in capitals | CONFIRMED | Matches PRD v146 (S1-R37); the design is the source only for the look the PRD leaves open. |
| PR-D-10 | Design: A work order group row shows its number, vehicle and count | CONFIRMED | Matches PRD v146 (S1-R18); the design is the source only for the look the PRD leaves open. |
| PR-D-11 | Design: An open group has a light background and a line between groups | CONFIRMED | Matches PRD v146 (S1-R37, S1-R18); the design is the source only for the look the PRD leaves open. |
| PR-D-12 | Design: Opening and closing a group does not move any column | CONFIRMED | Matches PRD v146 (S1-R37); the design is the source only for the look the PRD leaves open. |
| PR-D-13 | Design: Changing Group By does not move any column | CHANGE | S1-R45. The chip reads "Group By: Work Order", then "Group By: Vendor" (the PRD words). |
| PR-D-14 | Design: Sorting by PO Created does not move any column | CONFIRMED | Matches PRD v146 (S1-R54, S1-R10, S1-R37); the design is the source only for the look the PRD leaves open. |
| PR-D-15 | Design: Searching Tasks does not move any column | CONFIRMED | Matches PRD v146 (S1-R38, S1-R37); the design is the source only for the look the PRD leaves open. |
| PR-D-16 | Design: An open group row stays pinned under the headers while scrolling | CHANGE | S1-R18. The group row is pinned under the table header until the next group row reaches it. A second 15-part group was added, and both behaviours are now checked. |
| PR-D-17 | Design: Every Tasks tab fits 1440 and 1536 px with no sideways scroll | CHANGE | S1-R30. Same contradictory precondition as PR-D-05 (WO 1). The sell price was removed. |
| PR-D-18 | Design: Long texts on Tasks wrap or end with ... and show in full on hover | CONFIRMED | Matches PRD v146 (S1-R37, S1-R39); the design is the source only for the look the PRD leaves open. |
| PR-D-19 | Design: Long names keep the Drafts window readable | CONFIRMED | Matches PRD v146 (S3-R15); the design is the source only for the look the PRD leaves open. |
| PR-D-20 | Design: Long vendor names keep the Purchase Orders list readable | CONFIRMED | Matches PRD v146 (S15-R20); the design is the source only for the look the PRD leaves open. |
| PR-D-21 | Design: Assignee chip lists Unassigned first and shows the first choice | CONFIRMED | Matches PRD v146 (S1-R33, S1-R57); the design is the source only for the look the PRD leaves open. |
| PR-D-22 | Design: Group By chip turns blue for Vendor and shows an x on hover | CHANGE | S1-R45. The chip reads "Group By: Work Order" by default and again after the x. The draft gave only its colour. |
| PR-D-23 | Design: The black selection bar counts parts in collapsed groups | CHANGE | S2-R25. The exact bar words are now checked: "2 parts selected", then "5 parts selected, 3 in collapsed groups". |
| PR-D-24 | Design: Checkboxes are indented by level and show a minus when partly ticked | CONFIRMED | Matches PRD v146 (S2-R19); the design is the source only for the look the PRD leaves open. |
| PR-D-25 | Design: An edited row shows an amber Unsaved label beside Save | CONFIRMED | Matches PRD v146 (S1-R51, S1-R21); the design is the source only for the look the PRD leaves open. |
| PR-D-26 | Design: A row's Save is greyed out with a tooltip saying what is missing | CHANGE | S1-R21. Same contradictory precondition as PR-D-05. The case depends on the missing sell price. |
| PR-D-27 | Design: Sell Price amounts are centred in their column on Tasks | CONFIRMED | Matches PRD v146 (S1-R37); the design is the source only for the look the PRD leaves open. |
| PR-D-28 | Design: A partly received part shows remaining count with Cancel under it | CONFIRMED | Matches PRD v146 (S1-R39, S1-R6, S5-R5); the design is the source only for the look the PRD leaves open. |
| PR-D-29 | Design: Messages after an action on Tasks show at the bottom right | CONFIRMED | Matches PRD v146 (S1-R36, S2-R14); the design is the source only for the look the PRD leaves open. |
| PR-D-30 | Design: + Add Part link sits under work order groups but not vendor groups | CONFIRMED | Matches PRD v146 (S1-R44, S1-R48); the design is the source only for the look the PRD leaves open. |
| PR-D-31 | Design: The Tasks Add Part row asks for the destination first | CHANGE | S1-R48. Destination is focused when the row opens. A check that the cursor is in the destination box was added. |
| PR-D-32 | Design: Drafts button opens a window with Open PO on each row | CHANGE | S3-R15. The row now shows, in the PRD order, the PO number, "Parts Missing", the vendor, Created By and today's Created On date. This is the PRD version of question 132; PR-D-69 is the design version. A midday line was added for the date. |
| PR-D-33 | Design: Drafts button is hidden when no purchase order is a draft | CONFIRMED | Matches PRD v146 (S3-R15); the design is the source only for the look the PRD leaves open. |
| PR-D-34 | Design: Receive Parts from Tasks has no Purchase Order Details card | CONFIRMED | Matches PRD v146 (S6-R25, S6-R7, S6-R19, S6-R27); the design is the source only for the look the PRD leaves open. |
| PR-D-35 | Design: Receive Parts from a PO keeps the Purchase Order Details card | CONFIRMED | Matches PRD v146 (S6-R25); the design is the source only for the look the PRD leaves open. |
| PR-D-36 | Design: Receive Parts button stays pale until the invoice number is typed | CONFIRMED | Matches PRD v146 (S6-R38); the design is the source only for the look the PRD leaves open. |
| PR-D-37 | Design: Tax opens a box on hover and totals line up at the right | CHANGE | S13-R6. The PRD link is "+ Vendor charge", with the tooltip "To enter a discount, type a negative amount.", and Tax and the link show as soon as Receive Parts opens. The draft used the design label "+ Add Vendor Charge". New question 148; PR-D-85 is the design version. |
| PR-D-38 | Design: An empty cost box on Receive Parts is outlined in amber | CHANGE | S13-R70. The amber outline is "not red". Ref S13-R70 added. |
| PR-D-39 | Design: Record Carrier Invoice box has four fields and no tax field | CONFIRMED | Matches PRD v146 (S10-R3, S10-R26, S6-R7, S6-R27); the design is the source only for the look the PRD leaves open. |
| PR-D-40 | Design: Quick Receive sits left of Add Part and beside Inventory Search | CONFIRMED | Matches PRD v146 (S1-R36, S6-R42); the design is the source only for the look the PRD leaves open. |
| PR-D-41 | Design: Quick Receive opens with today's date and its buttons in one row | CHANGE | S6-R43. Invoice Date defaults to today and the cursor is in Vendor. The draft said the date was empty, and the design pictures 20.2 and 20.11 also show today's date. The draft no longer counts the part rows on open (see question 150). A midday line was added. |
| PR-D-42 | Design: New PO shows Please add parts to order before a part is added | CONFIRMED | Matches PRD v146 (S3-R14); the design is the source only for the look the PRD leaves open. |
| PR-D-43 | Design: PO detail shows its parts columns in order | CONFIRMED | Matches PRD v146 (S2-R32, S1-R7); the design is the source only for the look the PRD leaves open. |
| PR-D-44 | Design: A draft PO with no lines says No part lines on this PO yet. | CHANGE | S3-R20, S2-R4. Open PO in the Drafts window opens the New Purchase Order window over Tasks, not the PO page. The empty PO page (board 2.3) is now reached from Purchase Orders. The text "No part lines on this PO yet." comes from the design, because the PRD is silent. |
| PR-D-45 | Design: Purchase Orders ⋮ sits right of New PO with Audit Log first | CONFIRMED | Matches PRD v146 (S15-R23, S3-R15); the design is the source only for the look the PRD leaves open. |
| PR-D-46 | Design: Purchase Order Log keeps its columns as more events load | CONFIRMED | Matches PRD v146 (S15-R23); the design is the source only for the look the PRD leaves open. |
| PR-D-47 | Design: Vendor Invoices shows Status pills and its two filters | CONFIRMED | Matches PRD v146 (S13-R53, S13-R23); the design is the source only for the look the PRD leaves open. |
| PR-D-48 | Design: Vendor Invoices shows Note on hover and ⋮ right after the last column | CONFIRMED | Matches PRD v146 (S13-R55, S13-R56); the design is the source only for the look the PRD leaves open. |
| PR-D-49 | Design: A vendor invoice with no line cost shows Needs Export Review | CHANGE | S13-R53, S13-R63. The reason "Line cost missing" is now named under the badge, the next-step button "Edit Vendor Invoice" is checked, and Status reads "Pending/Held". |
| PR-D-50 | Design: Create Return and Create Credit sit beside Edit Vendor Invoice | CHANGE | S7-R19, S15-R19. Create Return and Create Credit are grey, at the top right, beside the blue Edit Vendor Invoice. The draft said "white". History is now checked on its own page (row ⋮ › History; Who, Event, Date, Time, Search), not as a section of the page. New question 149; PR-D-86 is the design version. |
| PR-D-51 | Design: Part Numbers window shows Number and Status with Current in green | CONFIRMED | Matches PRD v146 (S14-R1, S14-R9); the design is the source only for the look the PRD leaves open. |
| PR-D-52 | Design: Look up a part at another location shows four columns | CONFIRMED | Matches PRD v146 (S14-R1); the design is the source only for the look the PRD leaves open. |
| PR-D-53 | Design: Alternate purchase order numbering sits below the parts switches | CHANGE | S3-R12. The switch is now named "Alternate purchase order numbering". |
| PR-D-54 | Design: Undo Placement stays pale until a reason is typed | CHANGE | S5-R16, S5-R2. The dialog lists only the ticked part, under its PO and vendor, with "No order was given to the vendor for these parts." and a required reason. Refs were changed from S5-R19/S5-N5 to S5-R16, S5-R2 and S5-R19. |
| PR-D-55 | Design: Delete PO asks with a plain box and a red Delete PO button | CHANGE | S5-R13 (§8). The exact confirmation text "2 unreceived lines will be removed. Received lines and their vendor invoices stay." is now checked. |
| PR-D-56 | Design: Esc on a filled Add Part row asks to discard it | CONFIRMED | Matches PRD v146 (S1-R48); the design is the source only for the look the PRD leaves open. |
| PR-D-57 | Design: Waiting On Parts shows a blue N Parts Waiting link | CHANGE | S12-R9. The link text is "2 Parts Waiting" (capitals), as the PRD and the master design show it. |
| PR-D-58 | Design: Parts lists and Quick Receive fit 1440 and 1536 px wide | CONFIRMED | Matches PRD v146 (S1-R38, S6-R25); the design is the source only for the look the PRD leaves open. |
| PR-D-59 | Design: Page and window titles use the design's sizes and weights | CONFIRMED | Matches PRD v146 (S1-R36, S6-R25); the design is the source only for the look the PRD leaves open. |
| PR-D-78 | Design: Mark Reviewed clears Needs Freight Review on the work order | CHANGE | S11-R17, S11-R20. The draft used a freight raise made with Edit Vendor Invoice, which the PRD does not name as a trigger. The case now uses a posted $10.00 freight credit on an invoiced job (design board 4.6), plus a Work Order Log check (board 17.18). It is now held as the design version of question 75, which asks exactly how the credit is entered and where the flag and Mark Reviewed show. |
| PR-D-79 | Design: A core row on Receive Parts follows its part and cannot be ticked | CHANGE | S6-R32. The core row now shows its status read-only, "Not OK · charged". The setup marks the core Not OK on the work order. |
| PR-D-60 | Design: A failed receipt save ends its message with Try again. | CONFIRMED | Held design version; its question stays open (question 123). |
| PR-D-61 | Design: A used part number shows This part number already exists. | CONFIRMED | Held design version; its question stays open (question 124). |
| PR-D-62 | Design: Status tooltip names Location shares above the printed total | CONFIRMED | Held design version; its question stays open (question 125). |
| PR-D-63 | Design: The Group By chip reads only Group By while Work Order is chosen | CONFIRMED | Held design version; its question stays open (question 126). |
| PR-D-64 | Design: Leaving Tasks with unsaved lines shows the designed warning | CONFIRMED | Held design version; its question stays open (question 127). |
| PR-D-65 | Design: The bulk receive page blocks a vendor invoice number used before | CONFIRMED | Held design version; its question stays open (question 129). |
| PR-D-66 | Design: Choosing another vendor on Receive Parts keeps what was typed | CONFIRMED | Held design version; its question stays open (question 130). |
| PR-D-67 | Design: Quick Receive's greyed-out button names what is missing | CONFIRMED | Held design version; its question stays open (question 50). |
| PR-D-68 | Design: The numbering switch is labelled Use alternate PO numbering | CONFIRMED | Held design version; its question stays open (question 131). |
| PR-D-69 | Design: The Drafts window shows PO, Missing, Vendor, Created, Created By | CONFIRMED | Held design version; its question stays open (question 132). |
| PR-D-70 | Design: The receive windows head their part list Receive parts | CONFIRMED | Held design version; its question stays open (question 133). |
| PR-D-71 | Design: Receive Parts has Destination and PO columns | CONFIRMED | Held design version; its question stays open (question 134). |
| PR-D-72 | Design: The Receive tab puts Status between Vendor and PO | CONFIRMED | Held design version; its question stays open (question 135). |
| PR-D-73 | Design: Receive Parts cuts off long descriptions inside their box | CONFIRMED | Held design version; its question stays open (question 136). |
| PR-D-74 | Design: The New PO parts table is wider than its window | CONFIRMED | Held design version; its question stays open (question 137). |
| PR-D-75 | Design: Turning a parts switch shows a confirmation line | CONFIRMED | Held design version; its question stays open (question 138). |
| PR-D-76 | Design: A blue New pill shows beside the new window titles | CONFIRMED | Held design version; its question stays open (question 139). |
| PR-D-77 | Design: The Tasks Add Part row shows a message for an empty field | CONFIRMED | Held design version; its question stays open (question 140). |
| PR-D-80 | Design: The cost notice on an inventory line names the Average Cost | CONFIRMED | Held design version; its question stays open (question 143). |
| PR-D-81 | Design: The PO column header tooltip says the cell is blank until ordered | CONFIRMED | Held design version; its question stays open (question 144). |
| PR-D-82 | Design: A Tasks search with no match says No work orders match. | CONFIRMED | Held design version; its question stays open (question 23). |
| PR-D-83 | Design: The which-line window says Choose the line for and the part name | CONFIRMED | Held design version; its question stays open (question 145). |
| PR-D-84 | Design: With picking off, an approved stock part shows Picked | CONFIRMED | Held design version; its question stays open (question 147). |
| PR-D-85 | Design: Receive Parts adds a vendor charge with + Add Vendor Charge | NEW | Design version for question 148 ("+ Add Vendor Charge" with an info icon). Held. |
| PR-D-86 | Design: Create Return and Create Credit are white, also on the history page | NEW | Design version for question 149 (white Create Return and Create Credit, also on the history page). Held. |
| PR-D-87 | Design: Quick Receive opens with one blank part row ready | NEW | Design version for question 150 (Quick Receive opens with one blank part row). Held. |

## Rule 134 proof: each part of each changed case

Every changed case was rewritten top to bottom. The table shows which parts changed. A part that is "re-checked" was compared with the PRD and kept, because it was already right.

| Key | Parts |
|---|---|
| PR-D-05 | title re-checked, **preconditions changed**, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-08 | **title changed**, preconditions re-checked, steps re-checked, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-13 | title re-checked, preconditions re-checked, **steps changed**, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-16 | **title changed**, **preconditions changed**, **steps changed**, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-17 | title re-checked, **preconditions changed**, steps re-checked, expected re-checked, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-22 | title re-checked, preconditions re-checked, **steps changed**, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-23 | title re-checked, preconditions re-checked, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-26 | title re-checked, **preconditions changed**, steps re-checked, expected re-checked, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-31 | title re-checked, preconditions re-checked, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-32 | title re-checked, **preconditions changed**, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-37 | title re-checked, preconditions re-checked, **steps changed**, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-38 | title re-checked, preconditions re-checked, steps re-checked, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-41 | **title changed**, **preconditions changed**, steps re-checked, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-44 | **title changed**, preconditions re-checked, **steps changed**, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-49 | title re-checked, preconditions re-checked, steps re-checked, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-50 | **title changed**, **preconditions changed**, **steps changed**, **expected changed**, **refs changed**, **pictures changed**, automation re-checked, **basis changed** |
| PR-D-53 | **title changed**, preconditions re-checked, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-54 | title re-checked, preconditions re-checked, steps re-checked, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |
| PR-D-55 | title re-checked, preconditions re-checked, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-57 | **title changed**, preconditions re-checked, steps re-checked, **expected changed**, refs re-checked, pictures re-checked, automation re-checked, basis re-checked |
| PR-D-78 | title re-checked, **preconditions changed**, **steps changed**, **expected changed**, **refs changed**, pictures re-checked, **automation changed**, **basis changed** |
| PR-D-79 | title re-checked, **preconditions changed**, steps re-checked, **expected changed**, **refs changed**, pictures re-checked, automation re-checked, **basis changed** |

## New questions (not sent; the coordinator adds them to the question page)

| No. | About | PRD id | Case that follows the PRD (runs) | Held design version |
|---|---|---|---|---|
| 148 | Link "+ Vendor charge" (PRD) or "+ Add Vendor Charge" with an info icon (design) | S13-R6 | PR-D-37 | PR-D-85 |
| 149 | Create Return and Create Credit: "grey" (PRD) or white secondary (design), and whether they also show on the history page (board 14.4) | S7-R19, S15-R19 | PR-D-50 | PR-D-86 |
| 150 | Quick Receive opens with no part row (one reading of "empty") or with one blank row (design 20.2, 20.11) | S6-R43, S6-R44 | PR-D-41 (checks only what both readings share) | PR-D-87 |

## For the coordinator

- **Question 75:** add PR-D-78 to its "Held cases" line. PR-D-78 is now the design version of the answer question 75 recommends. Do not change the question's wording.
- **Question 150 also affects PR-S6-69** (another worker's case), which expects "there are no part lines" when Quick Receive opens. Hold it on question 150 or leave it running; I did not edit it.
- **Another worker's draft uses the design label "+ Add Vendor Charge"** (one case in `DRAFTS-W4-2026-12-21.json`). It is affected by question 148. I did not edit it.
- **The design-divergence register** has no rows for D-49 to D-51 (the three new differences). Questions 148 to 150 close them as SENT once they are on the page. I did not edit the register (outside this task's one file).
