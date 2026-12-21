# Text inventory — classified (PO and Receiving, design 1797792174-b3a8)

Made 21 Dec 2026 by the W9 design worker. Feature squad: **PO and Receiving** (epic SV-13714, PRD Confluence 943128585 v146 "Draft v1.3", 20 Dec 2026, PO Ammar Mughamis). Full file: `TEXT-INVENTORY-CLASSIFIED.json` (one entry per row of `TEXT-INVENTORY.json`, with class and reason).

## Result

**3042 rows, 0 unclassified.**

| Class | Rows | Meaning |
|---|---|---|
| PRD | 940 | The text is the PRD's own (cited ids) or today's unchanged screen the PRD keeps (PRD:AS-TODAY, owned by W8 "What must not change") |
| CASE-NEEDED | 367 | A look/layout point the story cases do not check; covered by a W9 "Design:" case (key in the row) |
| SPEC-CONFLICT | 112 | Differs from the PRD; a register row and a PO question (W9-Qn) close it |
| DATA | 443 | Sample data (part numbers, names, money, dates, counts) |
| OUT-OF-SCOPE | 1180 | Design-tool files, board captions/annotations, prototype scaffolding, input names for screen readers, simulation controls — no screen the tester sees |

Of the PRD rows, 277 are PRD:AS-TODAY and 663 cite PRD requirement ids.

## SPEC-CONFLICT rows per register difference

| Register id | Rows |
|---|---|
| D-01 | 14 |
| D-02 | 1 |
| D-04 | 1 |
| D-05 | 1 |
| D-06 | 1 |
| D-09 | 1 |
| D-13 | 11 |
| D-14 | 1 |
| D-16 | 1 |
| D-16b | 1 |
| D-22 | 5 |
| D-24 | 14 |
| D-25 | 41 |
| D-27 | 2 |
| D-28 | 1 |
| D-29 | 13 |
| D-30 | 2 |
| D-31 | 1 |

## CASE-NEEDED rows per W9 case

| Case key | Rows |
|---|---|
| PR-D-01 | 1 |
| PR-D-02 | 1 |
| PR-D-04 | 1 |
| PR-D-05 | 1 |
| PR-D-07 | 3 |
| PR-D-08 | 1 |
| PR-D-10 | 33 |
| PR-D-12 | 22 |
| PR-D-14 | 9 |
| PR-D-15 | 2 |
| PR-D-20 | 6 |
| PR-D-21 | 3 |
| PR-D-22 | 2 |
| PR-D-23 | 5 |
| PR-D-24 | 73 |
| PR-D-26 | 3 |
| PR-D-31 | 22 |
| PR-D-32 | 4 |
| PR-D-34 | 36 |
| PR-D-37 | 2 |
| PR-D-38 | 1 |
| PR-D-39 | 4 |
| PR-D-40 | 1 |
| PR-D-41 | 4 |
| PR-D-42 | 3 |
| PR-D-43 | 3 |
| PR-D-46 | 7 |
| PR-D-47 | 8 |
| PR-D-48 | 48 |
| PR-D-49 | 2 |
| PR-D-50 | 17 |
| PR-D-51 | 6 |
| PR-D-52 | 6 |
| PR-D-53 | 4 |
| PR-D-54 | 3 |
| PR-D-55 | 3 |
| PR-D-56 | 2 |
| PR-D-57 | 1 |
| PR-D-78 | 6 |
| PR-D-79 | 8 |

## Rows per design file

| File | Rows |
|---|---|
| project/Main.dc.html | 796 |
| project/Flow1-1.dc.html | 300 |
| SKILL.md | 135 |
| project/Flow2-1.dc.html | 86 |
| project/Flow9-7.dc.html | 56 |
| project/Flow1-31.dc.html | 52 |
| project/Flow16-11.dc.html | 51 |
| project/Flow17-2.dc.html | 46 |
| project/Flow1-24.dc.html | 43 |
| project/Flow17-3.dc.html | 38 |
| project/Flow13-1.dc.html | 34 |
| project/canvas.json | 31 |
| project/Flow9-5.dc.html | 30 |
| project/Flow1-11a.dc.html | 28 |
| project/Flow10-1.dc.html | 27 |
| project/Flow1-12.dc.html | 26 |
| project/Flow16-8.dc.html | 25 |
| project/Flow13-3.dc.html | 22 |
| project/Flow9-2.dc.html | 22 |
| project/sv27-shared.js | 20 |
| project/Flow10-2.dc.html | 19 |
| project/Flow14-1.dc.html | 19 |
| project/Flow4-5.dc.html | 19 |
| project/Flow16-9.dc.html | 18 |
| project/Flow17-10.dc.html | 18 |
| project/Flow17-15.dc.html | 18 |
| project/Flow18-3.dc.html | 18 |
| project/Flow13-2.dc.html | 17 |
| project/Flow1-15.dc.html | 16 |
| project/Flow1-17.dc.html | 16 |
| project/Flow17-22.dc.html | 16 |
| project/Flow5-5.dc.html | 16 |
| project/Flow1-10.dc.html | 15 |
| project/Flow17-1.dc.html | 15 |
| project/Flow17-18.dc.html | 15 |
| project/Flow20-10.dc.html | 15 |
| project/Flow3-1.dc.html | 15 |
| project/Flow4-4.dc.html | 15 |
| project/Flow10-6.dc.html | 14 |
| project/Flow14-5.dc.html | 14 |
| project/Flow16-6.dc.html | 14 |
| project/Flow3-6.dc.html | 14 |
| project/Flow16-4.dc.html | 13 |
| project/Flow17-23.dc.html | 13 |
| project/Flow17-5.dc.html | 13 |
| project/Flow18-1.dc.html | 13 |
| project/Flow8-9.dc.html | 13 |
| project/Flow1-4.dc.html | 12 |
| project/Flow17-11.dc.html | 12 |
| project/Flow17-20.dc.html | 12 |
| project/Flow12-6.dc.html | 11 |
| project/Flow13-4.dc.html | 11 |
| project/Flow15-1.dc.html | 11 |
| project/Flow16-10.dc.html | 11 |
| project/Flow19-1.dc.html | 11 |
| project/Flow9-3.dc.html | 11 |
| project/Flow1-13.dc.html | 10 |
| project/Flow1-20.dc.html | 10 |
| project/Flow16-1.dc.html | 10 |
| project/Flow17-16.dc.html | 10 |
| project/Flow17-9.dc.html | 10 |
| project/Flow20-11.dc.html | 10 |
| project/Flow12-1.dc.html | 9 |
| project/Flow14-3.dc.html | 9 |
| project/Flow16-3.dc.html | 9 |
| project/Flow17-4.dc.html | 9 |
| project/Flow4-1.dc.html | 9 |
| project/Flow4-6.dc.html | 9 |
| project/Flow1-16.dc.html | 8 |
| project/Flow1-18.dc.html | 8 |
| project/Flow10-4.dc.html | 8 |
| project/Flow19-10.dc.html | 8 |
| project/Flow20-7.dc.html | 8 |
| project/Flow3-7.dc.html | 8 |
| project/Flow3-9.dc.html | 8 |
| project/Flow4-3.dc.html | 8 |
| project/Flow5-4.dc.html | 8 |
| project/Flow1-2.dc.html | 7 |
| project/Flow1-27.dc.html | 7 |
| project/Flow1-7.dc.html | 7 |
| project/Flow1-8.dc.html | 7 |
| project/Flow14-2.dc.html | 7 |
| project/Flow14-4.dc.html | 7 |
| project/Flow16-2.dc.html | 7 |
| project/Flow18-6.dc.html | 7 |
| project/Flow19-3.dc.html | 7 |
| project/Flow2-3.dc.html | 7 |
| project/Flow3-3.dc.html | 7 |
| project/Flow3-4a.dc.html | 7 |
| project/Flow8-3.dc.html | 7 |
| project/Flow9-10.dc.html | 7 |
| project/Flow9-11.dc.html | 7 |
| project/Flow1-11.dc.html | 6 |
| project/Flow1-21.dc.html | 6 |
| project/Flow1-38.dc.html | 6 |
| project/Flow2-2.dc.html | 6 |
| project/Flow20-9.dc.html | 6 |
| project/Flow6-2.dc.html | 6 |
| project/Flow8-1.dc.html | 6 |
| project/Flow1-19.dc.html | 5 |
| project/Flow1-36.dc.html | 5 |
| project/Flow1-5.dc.html | 5 |
| project/Flow1-6.dc.html | 5 |
| project/Flow16-5.dc.html | 5 |
| project/Flow17-17.dc.html | 5 |
| project/Flow17-19.dc.html | 5 |
| project/Flow18-9.dc.html | 5 |
| project/Flow20-15.dc.html | 5 |
| project/Flow20-6.dc.html | 5 |
| project/Flow3-10.dc.html | 5 |
| project/Flow3-11.dc.html | 5 |
| project/Flow6-1.dc.html | 5 |
| project/Flow9-4.dc.html | 5 |
| project/Flow9-9.dc.html | 5 |
| project/Flow1-28.dc.html | 4 |
| project/Flow1-29.dc.html | 4 |
| project/Flow1-3.dc.html | 4 |
| project/Flow1-30.dc.html | 4 |
| project/Flow1-34.dc.html | 4 |
| project/Flow10-3.dc.html | 4 |
| project/Flow10-7.dc.html | 4 |
| project/Flow12-3.dc.html | 4 |
| project/Flow12-5.dc.html | 4 |
| project/Flow16-12.dc.html | 4 |
| project/Flow17-12.dc.html | 4 |
| project/Flow17-14.dc.html | 4 |
| project/Flow17-21.dc.html | 4 |
| project/Flow19-11.dc.html | 4 |
| project/Flow19-12.dc.html | 4 |
| project/Flow19-2.dc.html | 4 |
| project/Flow19-6.dc.html | 4 |
| project/Flow19-7.dc.html | 4 |
| project/Flow2-10.dc.html | 4 |
| project/Flow2-4.dc.html | 4 |
| project/Flow2-5.dc.html | 4 |
| project/Flow20-4.dc.html | 4 |
| project/Flow3-5.dc.html | 4 |
| project/Flow3-8.dc.html | 4 |
| project/Flow7-1.dc.html | 4 |
| project/Flow8-4.dc.html | 4 |
| project/Flow1-14.dc.html | 3 |
| project/Flow1-22.dc.html | 3 |
| project/Flow1-23.dc.html | 3 |
| project/Flow1-9.dc.html | 3 |
| project/Flow1-9a.dc.html | 3 |
| project/Flow10-5.dc.html | 3 |
| project/Flow12-4.dc.html | 3 |
| project/Flow18-7.dc.html | 3 |
| project/Flow19-4.dc.html | 3 |
| project/Flow19-5.dc.html | 3 |
| project/Flow19-8.dc.html | 3 |
| project/Flow19-9.dc.html | 3 |
| project/Flow2-6.dc.html | 3 |
| project/Flow2-8.dc.html | 3 |
| project/Flow2-9.dc.html | 3 |
| project/Flow20-1.dc.html | 3 |
| project/Flow20-13.dc.html | 3 |
| project/Flow20-16.dc.html | 3 |
| project/Flow20-2.dc.html | 3 |
| project/Flow20-5.dc.html | 3 |
| project/Flow20-8.dc.html | 3 |
| project/Flow3-13.dc.html | 3 |
| project/Flow3-2.dc.html | 3 |
| project/Flow4-2.dc.html | 3 |
| project/Flow5-2.dc.html | 3 |
| project/Flow5-3.dc.html | 3 |
| project/Flow5-6.dc.html | 3 |
| project/Flow8-2.dc.html | 3 |
| project/Flow8-8.dc.html | 3 |
| project/Flow9-6.dc.html | 3 |
| project/Flow9-8.dc.html | 3 |
| project/Flow1-32.dc.html | 2 |
| project/Flow1-33.dc.html | 2 |
| project/Flow1-35.dc.html | 2 |
| project/Flow1-37.dc.html | 2 |
| project/Flow1-39.dc.html | 2 |
| project/Flow12-2.dc.html | 2 |
| project/Flow17-13.dc.html | 2 |
| project/Flow18-2.dc.html | 2 |
| project/Flow18-4.dc.html | 2 |
| project/Flow18-5.dc.html | 2 |
| project/Flow20-12.dc.html | 2 |
| project/Flow20-14.dc.html | 2 |
| project/Flow20-3.dc.html | 2 |
| project/Flow3-12.dc.html | 2 |
| project/Flow3-14.dc.html | 2 |
| project/Flow3-4.dc.html | 2 |
| project/Flow5-1.dc.html | 2 |
| project/Flow5-7.dc.html | 2 |
| project/Flow5-8.dc.html | 2 |
| project/Flow8-10.dc.html | 2 |
| project/Flow9-1.dc.html | 2 |
| project/Flow1-11b.dc.html | 1 |
| project/Flow17-6.dc.html | 1 |
| project/Flow18-8.dc.html | 1 |
| project/Flow2-7.dc.html | 1 |

## Most common reasons (DATA and OUT-OF-SCOPE)

| Class | Reason | Rows |
|---|---|---|
| OUT-OF-SCOPE | prototype bar: flow page name or board title | 382 |
| OUT-OF-SCOPE | board caption or board title (design annotation, not ShopView text); read in full, differences it states are in the register | 268 |
| OUT-OF-SCOPE | design-tool file (canvas editor instructions), no ShopView screen | 135 |
| DATA | sample record, number, date or event row | 133 |
| DATA | sample data (design-vs-PRD category) | 103 |
| DATA | sample person, vendor, customer or vehicle name | 88 |
| OUT-OF-SCOPE | code fragment: a piece of a run-time sentence in the master code; the assembled sentence as drawn on a board is classified on its own row | 82 |
| DATA | pre-marked by the inventory tool (date, amount, VIN or time) | 69 |
| OUT-OF-SCOPE | design annotation (board note), read in full; behaviour it describes is in the PRD; any difference is in the register | 63 |
| OUT-OF-SCOPE | design annotation (board note) or prototype-only text, read in full; behaviour it describes is in the PRD, any difference is in the register | 63 |
| OUT-OF-SCOPE | prototype simulation, prototype-only page, design note or code fragment (not ShopView text) | 51 |
| OUT-OF-SCOPE | screen-reader name of a text box (not shown on screen); the box itself is checked in the look cases | 39 |
| OUT-OF-SCOPE | prototype-only control or simulation panel text (pattern report item 13; not in ShopView) | 34 |
| DATA | sample bin location | 34 |
| OUT-OF-SCOPE | canvas board title or note (design annotation, not an app screen); behaviour from the PRD | 31 |

## How it was classified

Scripts in `work/w9/` (`classify_pass1.py`, `rules.py`, `extra_rules.py`, `manual_overrides.py`, `classify_final.py`). Order: per-row decisions by hand for the last 314 rows → sample-data patterns → register text matches → caption/annotation and screen-reader rules → today's-screen files → PRD id match (exact, then with sample values removed, then fuzzy) → case keyword map. The final script asserts every CASE-NEEDED key exists in `drafts/DRAFTS-W9-2026-12-21.json` and every SPEC-CONFLICT id exists in `DESIGN-DIVERGENCE-REGISTER.json`. Expected results in every case come from the PRD; the design supplies only the look (Rule 126).
