# Design-case checklist (skill 21 §6d, Rule 133) — PO and Receiving

Feature squad **PO and Receiving** (epic SV-13714) · design artifact EGZySpWd8PyEb7DSxmiHsV version 1797792174-b3a8 · PRD Confluence 943128585 v146 "Draft v1.3" (20 Dec 2026) · made 21 Dec 2026 by the W9 design worker.

Cases are drafts in `build/po-receiving/drafts/DRAFTS-W9-2026-12-21.json` (keys PR-D-01 … PR-D-83, folder "Design — how it looks"). There are 61 runnable cases and 22 held design-version cases. Register: `build/po-receiving/DESIGN-DIVERGENCE-REGISTER.json` (47 differences, 26 questions W9-Q1 … W9-Q26).

✅ = done, with the cases or register rows that cover it. ⚠️ = done as far as this worker can go; the open part is named.

## §6d lines 1–10

| # | Line | Status | Covered by / explanation |
|---|---|---|---|
| 1 | Every screen and state the design draws has a "Design:" case with its picture | ✅ | **Screens:** Tasks, all four tabs (PR-D-01…08); group rows (10, 11, 16); toolbar chips (21, 22); selection bar (23); checkboxes (24); edited row (25, 26); Add Part row (31, 56, 77); Drafts (32, 33, 69); Receive Parts from Tasks or a PO (34–39, 70, 71, 73, 79); Quick Receive (40, 41, 67); New PO (42, 74); PO detail (43, 44); Purchase Orders ⋮ and Log (45, 46); Vendor Invoices and the invoice page (47–50); Part Numbers (51, 61); Look up (52); Settings (53, 68, 75); Undo Placement (54); Delete PO (55); Waiting On Parts (57); Mark Reviewed (78).<br>**States:** rest, hover (22, 26, 37, 48, 81), open/closed (11, 12), empty (33, 42, 44, 82), disabled (26, 36, 54, 67), error (60, 61, 77), partly received (28), amber cost missing (38).<br>Every case names its board picture under `design-2026-12-21/shots/`.<br>**Not drawn:** dark theme, phone and tablet widths, and other densities. These are register `not_shown` rows (DESIGN-SILENT); the PRD asks for none of them. |
| 2 | Every menu, dialog, tooltip, toast, prompt and empty state listed by hand and compared row by row with the PRD | ✅ | The PRD → design check (`work/spec-to-design-check.json`, 43 rows) and the design → PRD check (`DESIGN-VS-PRD.md`; 219 texts match word for word) were both run. Every dialog's title, rows and buttons are compared in the cases above.<br>Differences in rows or buttons are in the register: the unsaved-changes dialog (D-06…09), Drafts columns (D-15), Receive Parts columns (D-17), Receive tab order (D-18), the which-line dialog (D-30) and "Add to This Vendor Invoice" (D-31). |
| 3 | Every label compared letter for letter, capitals included | ✅ | The letter-case differences are register rows: "Receive parts" and "Total cost" (D-16, D-16b), "Average Cost" vs "Avg Cost" (D-27), the switch label (D-14) and the Group By chip (D-05). Exact-match labels are checked in the runnable cases. |
| 4 | Every design behaviour that differs from the PRD has a held design-version case and a SENT PO question | ⚠️ | **Held cases:** 43 of the 47 differences have a held case (PR-D-60…77 and 80…83, `AUTOMATION: HOLD - waiting on the PO (question W9-Qn)`).<br>**No held case:** D-10 and D-32…D-35 have only PRD wording, so the design has nothing to draw a case from. D-25 (left-over code texts) is never shown to the tester. D-26 (stock pill colours) and D-31 are covered by the story workers' PRD cases. Each has a question.<br>**Open:** none of the 26 questions has been **SENT** yet. They are drafted in `drafts/PO-QUESTIONS-W9.md` for the claude.ai question page. Sending them is the coordinator's step. |
| 5 | Both directions checked | ✅ | Design → cases: text inventory (3,042 rows, 0 unclassified, `TEXT-INVENTORY-CLASSIFIED.json`) and the visual inventory (`DESIGN-VISUAL-INVENTORY.md`).<br>PRD → design: all 43 spec-to-design rows are closed in the register as differences, settled or not shown. |
| 6 | Sizes, spacing, colours, icons, column order, 1440/1536 px, no overlap, no truncation; library "always/never" sentences | ✅ | **Column order:** 05–08, 43, 46, 47, 52.<br>**Colours and icons:** 09, 11, 22, 25, 38, 49, 51, 57.<br>**Title sizes:** 59.<br>**Centring:** 27.<br>**Fit at 1440/1536 px:** 17 and 58. The design defects the boards show at those widths are held as 73 (description cut off) and 74 (New PO table wider than its window), with 72 for the 40 px Qty.<br>**Library sentence:** the design's own note "the DS skill says no release badges" conflicts with its blue New pill. That is D-23 / W9-Q18, case 76. |
| 7 | Every PRD look sentence has a design case | ✅ | PRD look sentences (position, order, style) are mapped in `PICTURE-MAP.json` (116 of 510 PRD ids have pictures). The look sentences W9 owns are cases 01–59, 78 and 79. Behaviour sentences stay with the story workers. |
| 8 | Result written down | ✅ | `DESIGN-DIVERGENCE-REGISTER.json`, `TEXT-INVENTORY-CLASSIFIED.json` with its summary, this checklist and `PICTURE-MAP.json`. Not committed (the coordinator commits). |
| 9 | Stress data wherever typed text shows | ✅ | **Cases:**<br>- PR-D-18: Tasks part, description, vendor and work order texts.<br>- PR-D-19: the Drafts window.<br>- PR-D-20: the Purchase Orders list.<br>Each uses a long name with spaces, a long name with no spaces, and `& " ' < >`. The tester must see the text wrap inside its own row or end with "...", never run over the next row, with every column still visible.<br>**Elsewhere:** other typed text (the invoice note on Vendor Invoices, PR-D-48; the Undo reason, PR-D-54) is shown in a tooltip or box that the same cases check. Print and export are not drawn by the design; the story workers cover them from the PRD. |
| 10 | Layout stays put when the screen changes state | ✅ | **Cases:**<br>- PR-D-12: opening or closing a group, and Expand all / Collapse all.<br>- PR-D-13: changing Group By.<br>- PR-D-14: a sort.<br>- PR-D-15: search and filter.<br>- PR-D-46: more Purchase Order Log events loading.<br>- PR-D-16: the pinned group row while scrolling.<br>**Design pictures:** the pictures of each state were compared first (boards 1.31–1.35, 1.1/1.12, the log boards) and nothing moves between them. |

## Lessons register L-01 … L-29

| Lesson | Applied here |
|---|---|
| L-01 design defects our cases missed | The visual inventory found the design's own defects: the New PO table scrolls sideways, the description is cut off, and the Qty box is wider than its cell. Each became a held case (72–74) with a question. |
| L-02 behaviour the design already shows | Every behaviour the boards show is either a PRD match (settled) or a register difference with a question. |
| L-03 screenshots lost in ticket footers | No ticket edits by W9. |
| L-04 letter-case of labels | Line 3 above. |
| L-05 obvious design cases missed | The 40 CASE-NEEDED keys cover every look point the text and visual inventories raised. |
| L-06 only part of a case edited | All 83 cases were rewritten in full on each regeneration (one script builds them). |
| L-07 secrets in design-tool files | W9 read no `/tmp` file and pasted no design-tool content. |
| L-08 bundled steps | `selfcheck_w9.py` rejects "and then" and ", then"; 0 problems. |
| L-09 long cases hiding failures | Each case checks one point. Splits follow Rule 136. |
| L-10 holds for things the tester can obtain | Holds are only "waiting on the PO". |
| L-11 unrelated preconditions | Each precondition is needed by a step. |
| L-12 "queued" claims | Nothing is claimed queued. |
| L-13 gates are not proof of runnability | A random sample and every "does not appear" result were read by hand. |
| L-14 setup a tester cannot do | Records are created through the app with PR-D-n names. Settings use "Make sure …". |
| L-15 "nothing happens" passing on no action | Absence results name what the tester sees instead (the pale button, the tooltip text). |
| L-16 vague look words | Banned-word check passes; looks are named (colour, position, text). |
| L-17 no "mark this test Blocked" line | Banned-word check passes. |
| L-18 quote drift | This suite has no quotes block (squad choice). |
| L-19 broken checking tools | `selfcheck_w9.py` was run after every change. |
| L-20 questions settled by a source we hold | Each question was checked against PRD v146 first. Items the PRD settles are register `settled` rows, not questions. |
| L-21 stress text and layout | Lines 9 and 10. |
| L-22 like-for-like comparisons | No production/staging comparison in W9's cases (W8 owns "What must not change"). |
| L-23 deleting the wrong question row | No sheet edits. Questions W9-Q1…Q26 are numbered on. |
| L-24 run entries removed by deletes | No TMS writes. |
| L-25 the five bug-leak checks | Design cases cover save-disabled states (26, 36, 54) and new statuses on each surface (47, 49, 57, 78). The other checks are the story workers'. |
| L-26 design vs PRD first | Every question compares design and PRD only; no app was opened. |
| L-27 records the app can no longer create | None needed for design cases. The Overdue pill (needs more than 10 days) is covered by the S1 worker. |
| L-28 state check | From the requirements only (squad choice). No step acts on a state the PRD forbids. |
| L-29 timing and silent failure | Failure-message looks are held on W9-Q1 (Try again, D-01.01–.12). Timing cases belong to the story workers. |

## What is still open

- **W9-Q1 … W9-Q26 are drafted but not sent.** Rule 130 needs them sent, so line 4 is not fully done until they are. The 22 held cases wait on them:

  | Held case | Question | Held case | Question |
  |---|---|---|---|
  | PR-D-60 | Q1 | PR-D-72 | Q14 |
  | PR-D-61 | Q2 | PR-D-73 | Q15 |
  | PR-D-62 | Q3 | PR-D-74 | Q16 |
  | PR-D-63 | Q4 | PR-D-75 | Q17 |
  | PR-D-64 | Q5 | PR-D-76 | Q18 |
  | PR-D-65 | Q7 | PR-D-77 | Q19 |
  | PR-D-66 | Q8 | PR-D-80 | Q22 |
  | PR-D-67 | Q9 | PR-D-81 | Q23 |
  | PR-D-68 | Q10 | PR-D-82 | Q24 |
  | PR-D-69 | Q11 | PR-D-83 | Q25 |
  | PR-D-70 | Q12 | | |
  | PR-D-71 | Q13 | | |

- Questions W9-Q6, Q20, Q21 and Q26 have no held case. They cover PRD-only texts or texts the tester never sees.
