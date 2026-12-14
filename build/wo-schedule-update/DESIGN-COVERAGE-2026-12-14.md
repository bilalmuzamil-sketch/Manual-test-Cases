# Design coverage proof — Work Order / Scheduler Relationship (epic SV-13008), 14 Dec 2026

Design: claude.ai artifact UzkFwP41uQBcHqnjLNRQPg (export in `sources/design-UzkFwP41/`). PRD: Confluence 826802177 v16 (2 Dec 2026).

## 1. Files read (Rule 119: 100% read)
| File | Size | Read |
|---|---|---|
| `index.html` (canvas viewer, page pills, 12 listeners) | 40,637 B | 100% |
| `SKILL.md` (the design tool's own notes) | 30,364 B | 100% |
| `project/canvas.json` + 54 `*.dc.html` boards | 1.7–4.5 KB each | 100% (each board = captioned screenshots; 0 buttons, 0 click handlers) |
| 104 distinct picture blobs (106 picture slots) | — | 100%: every word transcribed in `sources/DESIGN-IMAGE-TRANSCRIPTION-2026-12-14.md` |

## 2. One-click sweep
The boards are image-only (no button, link or handler in any `.dc.html`); the only clickables are the canvas page pills, used to reach all 11
pages and 54 boards. Image-only rule applied: every picture's words transcribed (106/106).

## 3. Text inventory (`design-drive-2026-12-14/text-inventory-final.md`, `classify.py`)
695 distinct on-screen strings: COVERED 173 · DATA 400 · OUT-OF-SCOPE 116 (unchanged app chrome and existing messages) · SPEC-CONFLICT 6 ·
**UNCLASSIFIED 0**.

## 4. Visual inventory (`design-drive-2026-12-14/visual-inventory.md`)
106 pictures: 105 attached to at least one case; 1 not testable by hand (entry 71, the Add technician loading spinner; M21 in NOT_TESTABLE).

## 5. PRD → design (`spec_to_design_check.py`) and the register (`DESIGN-DIVERGENCE-REGISTER.json`)
38 PRD words not literally in the design files + 7 rows found by hand = 45 rows: SHOWN-WHEN-DRIVEN 21 · DESIGN-SILENT 13 · PO-RULED 5 (§8
Title Case for buttons) · QUESTION-READY 6 (PO questions 1-6 on the question page https://claude.ai/artifact/MKfmv6xrwcYoVZ4fLyX5Cu,
published 14 Dec 2026). **Unsent questions: 6 until the QA lead shares the page with Chris Ward**; then they become QUESTION-SENT and the
check exits 0 (today it exits 1 on S8-R9 "Start time" only).

## 6. Flows
Every flow the design draws was followed picture by picture (11 pages): colors on the List, Change color (pick, rename, order, read-only,
default name, rename clash), Color column sort, Board / Tech View, Sync colors, lead technician on the Schedule and on the List/Board,
Add technician, the eight Schedule fixes, outside screens (AccountingHub), dark mode. None left undriven.

## 7. Design-case checklist (skill 21 §6d)
1. Every screen/state drawn has a "Design:" case with its picture — ✔ D-01…D-29 (33 cases incl. 4 held); look also checked by S9-01…S9-08 (dark mode) and S10-08 (AccountingHub).
2. Every menu, dialog, tooltip, toast, prompt and empty state listed and compared row by row — ✔ menus D-02/D-10/D-11/D-22; dialogs D-03, D-05…D-07, D-16…D-21, D-23; toasts D-03, D-15…D-18, D-23; empty states D-24 and S7 cases. Differences: Reset Order, Start Time, M22 full stop, the red rename toast → questions 2-5.
3. Labels letter for letter — ✔ Keep Shifts / Move Shifts / Add Technicians (PO-RULED §8), Reset Order (Q2), Start Time (Q3).
4. Every design behaviour that differs has a held design-version case and a question — ✔ D-90 (Q2), D-91 (Q3), D-92 (Q4), D-93 (Q5); PRD-internal S6-36 (Q1); ticket-vs-PRD S8-24 (Q6). Sent: when the page is shared.
5. Both directions — ✔ sections 3-5.
6. Sizes, colours, icons, widths 1440/1536, no overlap — ✔ D-01, D-09, D-11, D-15, D-25 (PRD color values), D-27 (1440 and 1536 px).
7. Every PRD look sentence has a case — ✔ §2 Color codes (CC-* rows), S1-R1, S4-R1, S5-R13, S9-R1…R5, S10-R2 all covered (build.py coverage 216/226, 10 not testable by hand with reasons).
8. Written down — ✔ this file, the register, both inventories.
9. Stress data — ✔ D-28 (60-character color name with and without spaces, special characters & " ' < > in the Change color list, the tooltip and the Schedule's list), D-29 (long technician names with and without spaces and a 60-character customer in Add technician).
10. Layout stays put — ✔ D-08 (sort by Color, both directions), D-03 (a row's color change). Design's own pictures compared: entries 23-26 (sort) and 2/6 (recolor) keep headings and column order.
