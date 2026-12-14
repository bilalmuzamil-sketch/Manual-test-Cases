# Design coverage proof: Price/Category — Fixed Rules sorting (epic SV-11258, Story 3 SV-10136), 14 Dec 2026

Scope: on the QA lead's rulings of 14 Dec 2026 ("Full pass (Recommended)", "Fixed Rules; park other 24 (Recommended)") this pass covers
Story 3 (Fixed Rules). Stories 1 (Categories) and 2 (Pricing Matrices) moved to Tiered Pricing; their 24 cases are parked, kept, and PO
question 1 asks Chris Ward to confirm.

Design: claude.ai artifact UMNdojKWhYhRyJrjdgZa4P (export in `sources/design-2026-10-13-artifact/`, byte-identical to the 13 Oct export;
md5 in `board-files-md5.txt`). Also the Tiered Pricing design's board 10.12 "Click the Fixed Rules tab" (`FR01-Fixed.dc.html`), because the
Tiered Pricing PRD redraws the Pricing page around this tab. PRD: Confluence 578781186 **v23** (14 Oct 2026, Chris Ward), re-checked as v23
on 14 Dec 2026 just before the TMS write.

## 1. Files read (Rule 119)
| File | Size | Read |
|---|---|---|
| `canvas.json` | 1,743 B | 100% |
| `Main.dc.html` | 5,394 B | 100% |
| `FixedRules.dc.html` (before and after) | 8,098 B | 100% |
| `Behaviour.dc.html` ("The three rules that bite") | 7,129 B | 100% |
| `CategoriesBefore.dc.html` | 4,276 B | 100%: Story 1 only (parked); not in the text inventory below because no case of this release tests it |
| `Matrices.dc.html` | 8,064 B | 100%: Story 2 only, plus the tab label "Fixed rules (30)" (in question 2) |
| Tiered Pricing `FR01-Fixed.dc.html` | 8,335 B | 100% |
| PRD v23 `sources/CONFLUENCE-578781186-v23-read-2026-12-14.md` | 27,442 B | 100% |
| Epic tickets `sources/JIRA-SV-11258-children-read-2026-12-14.md` | 39,720 B | 100% (9 tickets with comments) |
| Tech plan `sources/tech-plan-Parts-Settings-Sorting-2026-10-13.md` (23 Sep 2026, the only one we hold) | 60,249 B | 100% on 13 Oct; Story 3, decisions, Phase 4 and verification re-read 14 Dec against v23 (two differences, questions 8 and 9) |
| Tiered Pricing PRD `sources/CONFLUENCE-938213378-TieredPricing-read-2026-12-14.md` | 189,204 B | see section 8 |

## 2. One-click sweep
The boards are static pictures (no click handler); the canvas's own navigation reaches all 5 boards. Every board was rendered whole
(`authoring/render_pictures.js` → `pictures/fixed-rules-board.png`, `behaviour-board.png`, `tiered-pricing-fixed-rules-tab.png`).

## 3. Text inventory (`design-drive-2026-12-14/text-inventory-final.md`, `classify.py`)
64 texts: COVERED 16 · OUT-OF-SCOPE 43 · DATA 1 · SPEC-CONFLICT 4 (questions 5 and 6, held cases D-03, D-06). **UNCLASSIFIED 0.**

## 4. Visual inventory
| What the design shows | Case |
|---|---|
| Opening state: blue up arrow on Part number, bold headers, blue active tab, Search and blue "Add Fixed Rule" on the right | D-01 |
| Real part numbers in order | D-02 (PRD rule), D-03 (design order, held on Q5) |
| Header capitals "Part Number" / "Fixed Price" / "Add Fixed Rule" | Q6 (CASE-DIFFERS); cases use the screen's labels |
| Part numbers in a fixed-width font | D-07 (held on Q6) |
| Tiered Pricing board: Description column, prices right-aligned, info icon, bold part numbers, no Search/Add | D-06 (held on Q6) |
| Three-tab row "Tiers (6) Matrices (7) Fixed Rules (2)" | S3-07 (held on Q2), S3-21 (held on Q3) |
| Two-decimal prices ($12.50, $6.00) | S3-28 (SV-10387) |
| Long text, special characters; layout stays put when sort or search changes | D-04, D-05 |

## 5. PRD → design (`spec_to_design_check.py`, `design-drive-2026-12-14/spec-to-design-final.json`) and the register
PRD words not shown by the design: **0** (exit 0). Rows found by hand in `DESIGN-DIVERGENCE-REGISTER.json`: 11 = QUESTION-READY 7 (questions 2,
3, 4, 5, 6) + DESIGN-SILENT 4 (loading, empty list, no permission, empty category). The QUESTION-READY rows close (QUESTION-SENT) when the
QA lead shares the question page https://claude.ai/artifact/DLRzrW9RzvJgE97bgj5Rek with Chris Ward.

## 6. Flows
Open Pricing → Fixed Rules; sort each column both ways and a third click; search by part number, category and price; add, edit, delete and
save-with-no-change keep the sort; leave and return, browser refresh, Back; Matrices and Tiers tab switch; location switch; user without
'Settings - Parts'; user without 'See Financial Data'; empty list; loading (held: cannot be set up by hand). None left undriven.

## 7. Design-case checklist (skill 21 §6d)
1. Every drawn state has a "Design:" case with its picture: ✔ D-01…D-07.
2. Menus, panels, toasts, empty states compared row by row: ✔ the tab row, headers, search and button (D-01, Q2, Q6); the design draws no
   toast or empty state (DESIGN-SILENT rows).
3. Labels letter for letter: ✔ capitals difference in Q6; tab label in Q2.
4. Every differing design behaviour has a held design-version case and a question: ✔ D-03 (Q5), D-06 and D-07 (Q6); S3-07 (Q2), S3-21 (Q3),
   S3-23 (Q4).
5. Both directions: ✔ sections 3 and 5.
6. Sizes, colours, icons, no overlap at 1440/1536 px: ✔ D-01, D-04, D-05.
7. Every PRD look sentence has a case: ✔ build.py: Story 3 + named items 54, covered 45, not testable 9 (with reasons).
8. Written down: ✔ this file, the register, the inventory.
9. Stress data: ✔ D-04.
10. Layout stays put: ✔ D-05 (same sitting, screenshots of both sides).

## 8. Tiered Pricing PRD reading
`sources/CONFLUENCE-938213378-TieredPricing-read-2026-12-14.md`: 189,204 B, 1,241 lines, read 100% (lines 1-1241 in five chunks) by a worker
on 14 Dec 2026, plus a whole-file search for fixed rule / fixed price / Settings › Pricing / feature flag / sort. PRD v0.19, 10 Dec 2026,
Matt Barge. What it says about this tab, and what we did:
- S6-R11: three tabs Tiers / Matrices / Fixed Rules, opens on Tiers, "The Fixed Rules tab lists only fixed rules, as today." Every case
  opens Pricing and then clicks the Fixed Rules tab, so it runs either way. Tab label and count: question 2. Tiers switch: question 3.
- S6-R2: Matrices gets its own search (matrix and category names); no shared box is mentioned: question 4.
- S16-R11: without 'See Financial Data' only the Fixed Rules tab shows; S16-N1: without 'Settings — Parts' the Parts group is hidden and a
  link to Pricing shows "Access restricted". Both agree with S3-25 and S3-24.
- S19-R22: first click on a number column is highest first (binds only that PRD's lists); agrees with PRD v23 S3-R8 and S3-04.
- S19-R9 (Title Case for every new page, dialog and list): the Fixed Rules tab is "as today", so the cases keep the screen's labels; the
  header capitals are in question 6.
- Dependency notes (two places, and the change log of 11 Nov 2026): "Fixed Rules sorting stays on SV-11258 and ships separately." This
  confirms the parking ruling (question 1).
No sentence contradicts a Story 3 case; no case changed.
