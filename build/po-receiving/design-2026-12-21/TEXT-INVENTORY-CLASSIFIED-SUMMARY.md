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


## Reclassified 22 Dec 2026 (coverage audit, Rule 155)

20 rows changed (old Q23 / D-29, Q59, Q141). Counts now: CASE-NEEDED 375, COVERED 4, DATA 441, OUT-OF-SCOPE 1186, PRD:AS-TODAY 277, PRD:S1-E3,S5-E3,S6-E4,S19-E2,S19-E3 2, PRD:S1-N2 3, PRD:S1-R1,S1-R45,S1-R2,S1-R29,S1-R3 2, PRD:S1-R1,S1-R45,S1-R41,S1-R2,S1-R29 1, PRD:S1-R1,S1-R48,S2-R20,S3-R7,S14-R1 1, PRD:S1-R1,S16-R11 1, PRD:S1-R10,S1-R54 1, PRD:S1-R15,S1-R48,S2-E4,S3-R27,S3-R17 1, PRD:S1-R18,S1-R29,S1-R37,S16-R11,S2-R13 1, PRD:S1-R18,S1-R53,S5-R17,S9-R13,S13-R16 1, PRD:S1-R2,S1-R48,S1-R22,S3-R10,S4-R9 1, PRD:S1-R20,S1-E3,S9-R30 1, PRD:S1-R21 4, PRD:S1-R21,S1-R33,S2-R16,S2-R31,S2-R19 1, PRD:S1-R21,S1-R35,S2-R23,S2-R28,S6-R42 1, PRD:S1-R21,S6-R46 1, PRD:S1-R24 1, PRD:S1-R24,S1-R18,S1-E5 1, PRD:S1-R24,S1-R18,S1-E5,S3-R2,S3-R12 2, PRD:S1-R24,S2-R14,S2-R15,S3-R12,S3-E4 1, PRD:S1-R25,S2-R20 1, PRD:S1-R25,S2-R20,S4-N3,S4-R12,S6-R15 2, PRD:S1-R29 1, PRD:S1-R29,S1-R17,S1-R48,S2-R29,S2-R16 1, PRD:S1-R29,S1-R18,S2-R30,S2-R31,S2-R19 1, PRD:S1-R29,S1-R3,S1-R49,S1-R7,S1-R15 1, PRD:S1-R29,S1-R3,S1-R7,S1-R15,S1-R16 2, PRD:S1-R29,S1-R48,S3-R21,S6-R6,S8-R17 2, PRD:S1-R29,S1-R7,S1-R48,S1-R22,S1-R39 1, PRD:S1-R29,S16-R2,S5-R10,S5-R24,S5-R5 1, PRD:S1-R29,S2-R29,S3-R18,S8-R17,S9-R30 2, PRD:S1-R29,S9-R32,S9-R12 1, PRD:S1-R3,S1-R9,S1-R15,S1-R16,S1-R25 3, PRD:S1-R35,S1-R48,S1-R33,S2-R4,S2-R29 1, PRD:S1-R36 1, PRD:S1-R36,S1-R56,S2-R21,S3-R3,S3-R5 2, PRD:S1-R36,S3-R14,S4-R17 1, PRD:S1-R36,S6-R42,S6-R50,S6-R43,S6-R46 1, PRD:S1-R42,S1-R22,S2-R4,S2-R10,S3-R12 2, PRD:S1-R42,S1-R22,S2-R4,S3-R15,S5-R15 1, PRD:S1-R42,S1-R49,S1-R44,S1-R48,S1-R36 3, PRD:S1-R42,S4-R14,S4-R17,S5-R13,S6-R15 1, PRD:S1-R43,S1-R48,S2-R20,S6-R2 1, PRD:S1-R43,S2-R18,S5-R5,S5-R6,S6-R26 1, PRD:S1-R44,S1-R48,S3-R5,S3-R12,S3-R27 1, PRD:S1-R44,S1-R49,S3-R15 1, PRD:S1-R45,S1-R2,S1-R29,S1-R10,S1-R17 1, PRD:S1-R45,S1-R29,S1-R48,S1-R33,S3-R12 1, PRD:S1-R46,S1-R4,S1-R24,S1-R17,S1-R19 1, PRD:S1-R48 4, PRD:S1-R48,S1-R33,S2-R4,S2-R29,S2-R24 2, PRD:S1-R48,S14-R12 1, PRD:S1-R48,S5-R25,S5-R20,S5-R13,S5-R14 1, PRD:S1-R48,S6-R4,S19-E3 1, PRD:S1-R49 1, PRD:S1-R49,S1-R18 1, PRD:S1-R5,S1-E1,S2-R32,S2-E4,S3-R11 5, PRD:S1-R5,S1-E1,S8-R4 1, PRD:S1-R5,S2-R29,S3-R15,S3-R25,S4-R13 2, PRD:S1-R5,S4-R19,S5-R25,S5-R24,S5-R14 1, PRD:S1-R52 8, PRD:S1-R54,S15-R4,S15-R5,S17-R11 1, PRD:S1-R54,S3-R13,S3-R20,S5-R13,S6-R47 1, PRD:S1-R54,S3-R15,S15-R19,S15-R23 1, PRD:S1-R56,S6-R37,S6-E11 1, PRD:S1-R7 1, PRD:S1-R7,S2-R4,S2-N2,S3-R7,S3-R10 1, PRD:S1-R7,S3-R18,S4-R1,S5-R24,S6-R2 1, PRD:S1-R8 2, PRD:S10-R1 1, PRD:S10-R1,S10-R2,S10-R16 1, PRD:S10-R1,S10-R2,S10-R6,S10-R7,S10-R10 1, PRD:S10-R1,S10-R2,S11-R1 1, PRD:S10-R1,S11-R1 1, PRD:S10-R1,S13-R16 1, PRD:S10-R18 2, PRD:S10-R3 3, PRD:S10-R6 3, PRD:S10-R6,S11-R21,S18-R5,S18-R13,S18-R14 1, PRD:S10-R7,S13-R3,S13-R40,S13-R15 1, PRD:S11-R12,S11-R17 1, PRD:S11-R17 5, PRD:S11-R17,S11-E2,S13-R16,S13-R57 1, PRD:S11-R17,S13-R57 1, PRD:S11-R17,S13-R57,S6-R37,S6-R13,S6-R19 1, PRD:S11-R20 6, PRD:S11-R21 3, PRD:S11-R21,S1-R5,S1-E1,S2-R32,S2-E4 1, PRD:S11-R21,S11-R12 1, PRD:S11-R21,S11-R25 3, PRD:S11-R22 5, PRD:S11-R25 5, PRD:S11-R25,S13-R57,S13-R59 1, PRD:S11-R25,S15-R18 3, PRD:S12-R1,S12-R9 4, PRD:S12-R9 2, PRD:S12-R9,S12-R10 2, PRD:S13-N4 2, PRD:S13-R1,S13-R4,S15-R26,S6-R25 1, PRD:S13-R10 3, PRD:S13-R11 2, PRD:S13-R11,S13-R15 1, PRD:S13-R15 3, PRD:S13-R16 19, PRD:S13-R16,S13-R61 1, PRD:S13-R16,S13-R61,S13-R67 1, PRD:S13-R16,S13-R62,S13-R63,S15-R28,S17-R4 1, PRD:S13-R16,S16-R5 1, PRD:S13-R16,S17-R1 1, PRD:S13-R16,S9-R12 1, PRD:S13-R19 2, PRD:S13-R23 2, PRD:S13-R23,S13-R53,S18-R2,S18-R13,S18-R14 1, PRD:S13-R23,S13-R53,S18-R2,S18-R14,S18-R15 1, PRD:S13-R3,S17-R1 1, PRD:S13-R3,S6-E2,S6-R11,S6-R25 1, PRD:S13-R31 1, PRD:S13-R32 5, PRD:S13-R39,S13-R45,S13-R40,S13-R47,S13-R48 3, PRD:S13-R39,S13-R47 1, PRD:S13-R39,S13-R53 1, PRD:S13-R4,S13-R10 4, PRD:S13-R41 1, PRD:S13-R41,S13-R63 1, PRD:S13-R42,S17-R3 1, PRD:S13-R45,S13-R15,S13-R16,S13-R56 1, PRD:S13-R45,S13-R15,S13-R16,S13-R61,S13-R64 3, PRD:S13-R45,S13-R16,S13-R61,S13-R64,S13-R52 1, PRD:S13-R48 1, PRD:S13-R48,S13-R63 1, PRD:S13-R5,S13-R39,S13-R42,S13-R19,S13-R44 1, PRD:S13-R53 1, PRD:S13-R53,S13-R56,S13-R63 1, PRD:S13-R53,S13-R63,S13-R57 1, PRD:S13-R53,S13-R63,S18-R14 1, PRD:S13-R53,S13-R63,S18-R14,S18-R15 2, PRD:S13-R56 2, PRD:S13-R56,S13-R57 1, PRD:S13-R57 10, PRD:S13-R57,S13-N4,S13-R19,S13-R44,S13-R49 2, PRD:S13-R57,S17-R4 1, PRD:S13-R61,S13-R64,S13-R56,S13-R57,S13-R69 6, PRD:S13-R61,S14-R1 1, PRD:S13-R63 2, PRD:S13-R63,S13-R19 2, PRD:S13-R64 4, PRD:S13-R67 6, PRD:S13-R69,S13-R59 1, PRD:S13-R71 2, PRD:S13-R72 1, PRD:S14-E2 1, PRD:S14-R1 10, PRD:S14-R6 2, PRD:S14-R7 1, PRD:S14-R8 1, PRD:S15-R18 4, PRD:S15-R18,S15-R23,S15-R24 104, PRD:S15-R23 1, PRD:S15-R23,S15-R26 1, PRD:S15-R24 5, PRD:S15-R25,S15-R9 1, PRD:S15-R26 1, PRD:S15-R28 2, PRD:S15-R4 2, PRD:S15-R4,S15-R9,S3-R9 1, PRD:S15-R9 2, PRD:S16-E2,S16-R11 1, PRD:S16-E2,S16-R11,S16-R12 1, PRD:S16-E2,S16-R11,S2-R19 1, PRD:S16-R12 2, PRD:S16-R14 1, PRD:S17-R1 1, PRD:S17-R2 1, PRD:S17-R7 1, PRD:S18-R12 1, PRD:S18-R14 1, PRD:S18-R5 1, PRD:S18-R7 1, PRD:S2-E4,S3-R2,S6-E7 1, PRD:S2-N4 1, PRD:S2-R14 1, PRD:S2-R15 2, PRD:S2-R15,S15-R18 1, PRD:S2-R16 1, PRD:S2-R19 1, PRD:S2-R20 1, PRD:S2-R20,S3-R7,S14-R1,S14-R7,S16-R11 1, PRD:S2-R21,S5-R5,S5-R20 1, PRD:S2-R23,S6-R42,S6-R50,S6-R46,S9-R1 1, PRD:S2-R24 1, PRD:S2-R25 1, PRD:S2-R29 1, PRD:S2-R29,S3-R14 2, PRD:S2-R29,S3-R15,S3-R25,S4-R13,S4-R14 2, PRD:S2-R29,S3-R23 1, PRD:S2-R29,S4-R3,S4-R14,S5-R13,S6-R15 1, PRD:S2-R29,S9-R32,S15-E4 1, PRD:S2-R31 1, PRD:S2-R32,S6-R26,S6-R36 1, PRD:S2-R4 1, PRD:S2-R4,S2-R11,S2-R18,S2-R23,S2-R21 1, PRD:S2-R4,S2-R29 1, PRD:S2-R4,S2-R29,S2-R14,S3-R15,S3-R23 2, PRD:S2-R4,S2-R9,S2-R20,S5-R18,S6-R36 1, PRD:S2-R9,S5-R5,S5-R13,S5-R14,S5-N4 1, PRD:S3-E3,S5-R13,S5-R14,S6-R25,S6-R10 1, PRD:S3-R11,S10-R25,S13-R61,S13-R18 1, PRD:S3-R11,S5-E1,S10-R6 1, PRD:S3-R13,S3-R14,S3-R20 1, PRD:S3-R14 4, PRD:S3-R14,S6-E6 1, PRD:S3-R14,S6-R15 1, PRD:S3-R15 2, PRD:S3-R15,S13-R23,S13-R54,S17-R1,S17-R4 1, PRD:S3-R15,S13-R53,S13-R63,S18-R5,S18-R12 2, PRD:S3-R15,S3-R20 1, PRD:S3-R15,S4-E4 1, PRD:S3-R15,S9-R13,S10-R6,S11-R21,S13-R3 1, PRD:S3-R15,S9-R3,S10-R2,S10-R3,S10-R4 1, PRD:S3-R17 2, PRD:S3-R17,S6-R4,S6-R15,S12-R9 1, PRD:S3-R4,S3-E1 1, PRD:S3-R5 4, PRD:S3-R8 1, PRD:S3-R9 3, PRD:S4-N4,S6-R25,S6-R37 1, PRD:S4-R10 1, PRD:S4-R13 1, PRD:S4-R13,S4-R14 1, PRD:S4-R13,S4-R17 1, PRD:S4-R14 1, PRD:S4-R14,S5-R13,S6-R15,S15-R11,S15-R13 2, PRD:S4-R18 1, PRD:S4-R19 1, PRD:S4-R3,S5-R20 1, PRD:S4-R4 1, PRD:S5-E2,S6-R9,S9-R33 1, PRD:S5-N4,S7-R8,S7-R9,S7-R17,S11-R20 2, PRD:S5-N5 1, PRD:S5-N6 1, PRD:S5-R1 1, PRD:S5-R10,S2-R32 2, PRD:S5-R11,S5-N4,S5-N7,S7-R8,S7-R19 1, PRD:S5-R13 5, PRD:S5-R13,S5-R14,S15-R31 1, PRD:S5-R16 1, PRD:S5-R16,S6-R47,S13-R16,S13-R57 1, PRD:S5-R17 1, PRD:S5-R18 2, PRD:S5-R19 1, PRD:S5-R2,S5-R16,S13-R16,S13-R23,S13-R53 1, PRD:S5-R20 10, PRD:S5-R24,S8-R17,S8-E4,S13-R65 1, PRD:S5-R25 2, PRD:S5-R25,S5-R14 1, PRD:S5-R4 2, PRD:S5-R5 4, PRD:S5-R5,S5-N5,S5-E2,S13-N5 1, PRD:S5-R5,S5-R14,S6-R9,S13-N5 1, PRD:S5-R5,S5-R6 1, PRD:S5-R5,S9-R32,S13-R15,S15-R25,S15-R9 1, PRD:S5-R6,S5-E2 1, PRD:S5-R6,S5-E2,S5-E4 1, PRD:S5-R7 2, PRD:S6-E2 1, PRD:S6-E6,S15-R11,S16-R20,S19-E3 1, PRD:S6-E8 1, PRD:S6-E8,S9-R25,S10-R6,S13-R4,S13-R72 1, PRD:S6-R1 1, PRD:S6-R1,S6-R25,S6-R38,S6-R43,S6-R46 2, PRD:S6-R10 1, PRD:S6-R10,S13-R31,S17-R7,S18-R7 1, PRD:S6-R11 2, PRD:S6-R15 1, PRD:S6-R2 2, PRD:S6-R25 16, PRD:S6-R25,S6-R37,S6-R44,S6-R27,S6-R7 1, PRD:S6-R25,S6-R38,S6-R2,S8-R17,S9-R25 1, PRD:S6-R25,S6-R44,S6-R27,S6-R7,S10-R1 2, PRD:S6-R26,S6-R29 1, PRD:S6-R26,S6-R37,S6-R29,S6-R13,S9-R18 1, PRD:S6-R31 2, PRD:S6-R32 2, PRD:S6-R33 2, PRD:S6-R33,S13-R16 1, PRD:S6-R36,S9-R32,S9-R12,S9-R13,S10-R10 1, PRD:S6-R37 1, PRD:S6-R37,S6-R13,S6-R19,S6-R49,S10-R1 1, PRD:S6-R38 4, PRD:S6-R38,S13-R10 2, PRD:S6-R38,S13-R10,S1-R5,S1-E1,S2-R32 1, PRD:S6-R38,S13-R3 1, PRD:S6-R38,S8-R17 1, PRD:S6-R38,S8-R17,S9-R25,S13-R3,S13-R4 1, PRD:S6-R4 1, PRD:S6-R42 2, PRD:S6-R42,S7-R19,S13-R16,S13-R61,S13-R56 1, PRD:S6-R43,S6-R46,S6-R27,S13-R10 1, PRD:S6-R44 1, PRD:S6-R46,S6-R50 1, PRD:S6-R48,S17-R2 1, PRD:S6-R9 3, PRD:S7-R10,S11-R25 1, PRD:S7-R14,S11-R17,S13-R16,S13-R56 1, PRD:S7-R4 1, PRD:S7-R8 3, PRD:S7-R8,S7-R9 2, PRD:S8-R17 6, PRD:S9-R1 2, PRD:S9-R1,S9-R2 1, PRD:S9-R1,S9-R32 1, PRD:S9-R13 3, PRD:S9-R13,S13-R56 1, PRD:S9-R13,S13-R56,S13-R63 1, PRD:S9-R20 2, PRD:S9-R20,S15-R18,S19-E2 1, PRD:S9-R20,S9-E2 1, PRD:S9-R21,S11-R1,S13-R59,S13-R66,S14-R1 2, PRD:S9-R25,S13-R10 1, PRD:S9-R29,S10-R1,S10-R17,S11-R1,S11-R22 1, PRD:S9-R30 4, PRD:S9-R32 2, SPEC-CONFLICT 96. Unclassified: 0.

| Row | Text | Was | Now |
|---|---|---|---|
| 437 | Added Wiper blade to S2-1057, line 1. It is in Auth To Order. | SPEC-CONFLICT | CASE-NEEDED: PR-D-95: the message after Add Part to a work order on Tasks |
| 1788 | Created PO by Quick Receive (Dana Wells) | DATA | COVERED: PR-S6-75 step 19 (History of the new work-order PO made by Quick Receive) |
| 1792 | Created inventory PO by Quick Receive (Dana Wells) | DATA | COVERED: PR-S6-75 step 15 (History of the new inventory PO made by Quick Receive) |
| 2242 | The parts below were not refreshed. | SPEC-CONFLICT | SPEC-CONFLICT: D-29: question 114 (is this sentence how S1-R8 "identified as not refreshed" is met?); design case PR-D-96 held on it |
| 2253 | No work orders match. | SPEC-CONFLICT | CASE-NEEDED: PR-D-88 (Tasks Add Part Destination search with no match) |
| 2404 | Added to PO by Quick Receive: | OUT-OF-SCOPE | COVERED: PR-S6-75 step 17 ("Added to PO by Quick Receive: [work order] ([user])"; no board draws the assembled sentence) |
| 2410 | Tick parts first. | SPEC-CONFLICT | OUT-OF-SCOPE: "Tick parts first." never shown in the master: the bulk bar renders only while at least one part is ticked (hasSelection), and the BulkActionsBar tip shows only on a disabled button (Main.dc.html 1934-1935; ds/shopview/components/index.d.ts: "tip says why a disabled one can't run") |
| 2418 | Receive into bin | SPEC-CONFLICT | COVERED: PR-S6-40 step 3 (bin choice row "Receive into bin", S6-R4) |
| 2473 | Vendor has not yet confirmed. | SPEC-CONFLICT | OUT-OF-SCOPE: retired follow-up panel: uoActive/authLabel are computed but no template element renders them (Main.dc.html 2237, 3119-3121); Unowned Vendor Follow-up (S7-R15) is not in PRD v146 |
| 2474 | Vendor collected | SPEC-CONFLICT | OUT-OF-SCOPE: retired follow-up panel: never rendered (Main.dc.html 2238); not in PRD v146 |
| 2527 | No part found for | SPEC-CONFLICT | CASE-NEEDED: PR-D-94 (Look up a part at another location, unknown number) |
| 2540 | No vendors match. | SPEC-CONFLICT | CASE-NEEDED: PR-D-93 (Record Carrier Invoice, Carrier search with no match) |
| 2568 | No parts to receive. | SPEC-CONFLICT | CASE-NEEDED: PR-D-90 (approve a line with no parts, Require Ordering Parts off) |
| 2569 | No parts to order. | SPEC-CONFLICT | CASE-NEEDED: PR-D-89 (approve a line with no parts, Require Ordering Parts on) |
| 2629 | This invoice has no delivery items yet. | SPEC-CONFLICT | CASE-NEEDED: PR-D-92 (carrier invoice page, Delivery items empty) |
| 2700 | Tick Auth To Order parts. | SPEC-CONFLICT | OUT-OF-SCOPE: "Tick Auth To Order parts." never shown in the master: the bulk bar renders only while at least one part is ticked (hasSelection), and the BulkActionsBar tip shows only on a disabled button; on the Auth To Order tab every ticked part is an Auth To Order part (Main.dc.html 1790-1793, 2901-2902) |
| 2808 | Tick the purchase orders to receive, then choose Receive. | SPEC-CONFLICT | OUT-OF-SCOPE: never shown in the master: poMenuReceive is defined but no template element calls it (Main.dc.html 3106); Receive Selected is disabled with "Nothing to receive on the ticked POs." instead (S15-R26) |
| 2817 | No vendor invoices yet. Save a receipt to create one. | SPEC-CONFLICT | OUT-OF-SCOPE: never shown in the master: billsHint is computed but no template element renders it (Main.dc.html 3118) |
| 2818 | No active follow-ups. | SPEC-CONFLICT | OUT-OF-SCOPE: retired follow-up panel: uoEmptyLabel is never rendered (Main.dc.html 3121); not in PRD v146 |
| 2919 | Nothing left to receive on the selected purchase orders. | SPEC-CONFLICT | CASE-NEEDED: PR-D-91 (bulk receive page opened for a PO received meanwhile in a second tab) |
