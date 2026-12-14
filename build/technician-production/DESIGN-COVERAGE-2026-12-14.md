# Design coverage proof: Technician Production / Sales By Technician (epic SV-12778), 14 Dec 2026

Design: claude.ai artifact 7XW1BTKejUkiwrjgyqxrBf (export in `sources/design-7XW1BTKe/`). PRD: Confluence 1042710552 v21 (13 Dec 2026,
Chris Ward, "Story 11 Jira key"; re-checked as v21 on 14 Dec 2026 before the TMS write).

## 1. Files read (Rule 119: 100% read)
| File | Size | Read |
|---|---|---|
| `index.html` (canvas viewer, page pills) | 40,998 B | 100% |
| `SKILL.md` (the design tool's own notes) | 25,745 B | 100% |
| `project/canvas.json` + 38 `*.dc.html` boards | 90,548 B together | 100% (each board = captioned pictures; no button or click handler) |
| 60 picture slots | — | 100%: every word and the look transcribed in `sources/DESIGN-IMAGE-TRANSCRIPTION-part-A-2026-12-14.md` (74,645 B) and `part-B` (76,050 B) |
| PRD `sources/CONFLUENCE-1042710552-read-2026-12-14.md` | 64,363 B | 100% (219 requirement lines) |
| Epic and 11 stories `sources/jira-epic-SV-12778-2026-12-14.md` | 51,885 B | 100% |

## 2. One-click sweep
The boards are image-only; the only clickables are the canvas page pills, used to reach every page and board. Image-only rule applied: every
picture's words transcribed (60/60).

## 3. Text inventory (`design-drive-2026-12-14/text-inventory-final.md`, `classify.py`)
Files: 130 texts (COVERED 69 · OUT-OF-SCOPE 59 · SPEC-CONFLICT 2). Pictures: 1,074 texts (DATA 871 · COVERED 142 · OUT-OF-SCOPE 57 ·
SPEC-CONFLICT 4). **UNCLASSIFIED 0. CASE-NEEDED 0.**

## 4. Visual inventory (`design-drive-2026-12-14/visual-inventory.md`)
60 pictures, 60 attached to at least one case. Picture 45 (a shared link asking for Tech time opens on Estimated time) was unattached on the
first run and is now on S5-08 (PRD S5-N2, which matches the design).

## 5. PRD → design (`spec_to_design_check.py`) and the register (`DESIGN-DIVERGENCE-REGISTER.json`)
29 PRD words not literally in the design files (1 only in other letter case, "Time Clock", a caption sentence) + 7 rows found by hand =
36 rows: DESIGN-SILENT 23 · SHOWN-WHEN-DRIVEN 5 · QUESTION-READY 8 (PO questions 1-8 on the question page
https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci). **The check exits 1 on S1-R2 (menu icon, question 1) until the QA lead shares the page
with Chris Ward**; then the 8 rows become QUESTION-SENT. Not design differences, also on the page: questions 9-13 (epic notes vs PRD, PRD
internal points, and question 13: how an invoiced work order is reopened while its invoice stays valid).

## 6. Flows
Every flow the design draws was followed picture by picture: find the report (menu, title, tab), the two tabs, every filter panel (Date,
Hours, Lines, Technician, Labor Rate, Location), expand and expand all, pinned row, tooltips, Column Selection, sorting, sideways scroll,
exports (four downloads, PDF too large), empty state and Clear all filters, deleted technician, dark mode, My Timesheets card (Full View,
Tech view, phone width). None left undriven.

## 7. Design-case checklist (skill 21 §6d)
1. Every screen and state drawn has a "Design:" case with its picture: ✔ D-01…D-50 (50 cases) plus 8 held design-version cases D-90…D-97.
2. Every menu, panel, tooltip, toast and empty state compared row by row: ✔ menu D-01/D-24; panels D-06…D-11, D-42; tooltips D-03, D-14;
   toast D-28; empty state D-29/D-30. Differences: Select all / Clear selection, punctuation order → questions 4-5.
3. Labels letter for letter: ✔ "Work Order" vs "Invoice" (question 3), "All technicians" vs "Select all" (question 4).
4. Every design behaviour that differs has a held design-version case and a question: ✔ D-90 (Q1), D-91 (Q2), D-92 (Q3), D-93 (Q4),
   D-94 (Q5), D-95 (Q6), D-96 (Q7), D-97 (Q8). Sent: when the page is shared.
5. Both directions: ✔ sections 3-5.
6. Sizes, colours, icons, widths 1440/1536, no overlap: ✔ D-01 (icon), D-05 (1,600 px), D-23 (1,920 px), D-40 (1,440 and 1,536 px),
   D-12/D-15 (colours), D-91.
7. Every PRD look sentence has a case: ✔ build.py coverage 258 of 272 PRD items, 14 not testable by hand with reasons.
8. Written down: ✔ this file, the register, both inventories.
9. Stress data: ✔ D-41 (long names with and without spaces and special characters on the report), D-42 (in the filter panels), D-43 (in the
   exports).
10. Layout stays put: ✔ D-44 (open and close a technician), D-45 (expand all and collapse all), D-46 (sorting), D-47 (a filter change). The
   design's own pictures of each state were compared first (column order and headings unchanged).

## 8. Lessons register applied (build/LESSONS-REGISTER.md, L-01…L-25)
L-25 (zero bug leaks, Rule 147): no-op save and way back do not apply (the report is read-only: "No impact. The report only reads existing
data."); every new figure checked on every surface (screen, Summary and Expanded PDF and CSV, My Timesheets); "unchanged" checked by INV-01…
INV-11; the PRD-vs-epic conflicts are questions 9 and 10. Special rows in the CSV exports were found missing and added (S8-23, D-50).
