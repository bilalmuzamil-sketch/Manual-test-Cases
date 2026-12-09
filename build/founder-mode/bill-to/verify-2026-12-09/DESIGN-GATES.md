# Bill To - design completeness gates, 9 Dec 2026 (worker C)

Full source verification ordered by the QA lead ("Full pass (Recommended)", 9 Dec 2026). Scope C: the 82 cases in "Design — how it
looks" (TMS folder 10000165) and the design gates of Rules 124, 126, 130 and 133 (skill 21) on the current design.
Read only, draft only: nothing was written to TMS, Jira, Slack, Google or any artifact; no git; nothing under /tmp was read.

**Sources (all current on 9 Dec):** PRD "Bill To" v27 (Confluence 1003585538, 8 Dec 2026 13:12Z) · Jira SV-12289, its 19 stories and 11
verification tasks (read 9 Dec; SV-13498 updated 9 Dec 08:43 -0500, Phase 0 timing only, no screen) · tech plan rev 4 (24/27 Nov, PRD v18) ·
design 1796737277-68ef (8 boards + canvas.json + 150 pictures in `design-current/project/`) · Chris Ward's sheet answers (2 Dec, 8 Dec) and
Slack answers (8 Dec) · design library "Shopview Design System" (copy of 6 Nov, read from `design-2026-11-09/files/project/ds/`).

## Result

| Gate | Result | Proof |
|---|---|---|
| 1. Every file of the package read | PASS | Table A: 8 boards, canvas.json, 150 pictures, library |
| 2. One-click sweep | NOT APPLICABLE - nothing to click | Table B |
| 3. Text inventory, zero unclassified | PASS: 424 texts, 0 unclassified | `DESIGN-TEXT-INVENTORY-2026-12-09.json/.md` |
| 4. Visual inventory, zero unclassified | PASS: 84 screen rows + 19 element rows + 17 library sentences, 0 unclassified | `DESIGN-VISUAL-INVENTORY-2026-12-09.md` |
| 5. Multi-step flows | PASS: 9 flows followed picture by picture; no flow or drag can be clicked | Table C |
| 6. PRD -> design, every difference closed | 2 OPEN (questions A and B, not yet sent); all others closed | Table D, `SPEC-TO-DESIGN-2026-12-09.json` |
| 7. §6d design-case checklist, every line ticked | 9 of 10 ticked; line 4 waits on sending questions A and B | Table E |
| 8. Lessons register rows applied | L-01 to L-23 applied | Table F |

Verdicts on the 82 cases: **74 CONFIRMED, 8 CHANGE, 0 RETIRE, 3 NEW** (`VERDICTS-C.json`, drafts in `DRAFTS-C.json`). Questions: 2
(`QUESTIONS-C.md`). The suite is **not complete under Rule 126.6** until questions A and B are sent (unsent count today: 2).

## A. Reading coverage (Rule 119)

| File | Size | Lines | Read |
|---|---|---|---|
| verify-2026-12-09/WORKER-BRIEF.md (with the token charter) | 13,363 B | 158 | 100% |
| build/LESSONS-REGISTER.md | 20,081 B | 31 | 100% |
| rules/RULES-41-60.md: Rules 57, 58 | (185,091 B file) | 1295-1726 | 100% of the two rules (lines 1460-1727 at up to 400 characters a line; no line was longer) |
| rules/RULES-61-96.md: Rules 113, 114, 117 (head + 14th-17th amendments), 122, 124, 126, 129, 130, 133-138, 141, 143, 144 | (369,468 B file) | per rule | 100% of each named rule |
| skills/IDEAL-TEST-CASE-STANDARD.md | 17,885 B | 181 | 100% (lines cut at 600 characters; none longer) |
| skills/21-DESIGN-DRIVE-PROTOCOL.md | 11,896 B | 132 | 100% |
| bill-to/PROJECT-STATE.md | 12,996 B at start (13,952 B now) | 117 | 100% (the 9 Dec lines added during this pass also read) |
| bill-to/INTAKE-2026-11-09.md | 2,160 B | 17 | 100% |
| bill-to/po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md | 4,793 B | 30 | 100% |
| bill-to/slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md | 2,474 B | 24 | 100% |
| bill-to/DESIGN-DIVERGENCE-REGISTER.json | 27,276 B | 467 | 100% (every row printed by script) |
| bill-to/BILL-TO-SETUP-FILE.md | 328,634 B | 4,273 | lines 1-58 and the design section 3386-4273 (D-01..D-70) read; lines 59-3385 (behaviour recipes of the 9 Nov v0.5 library, not the design cases) scanned by heading only. **Gap: not read line by line; needs the QA lead's OK or a read by worker A/B.** |
| sources/CONFLUENCE-1003585538-v27-read-2026-12-08.md (PRD v27) | 67,267 B | 825 | 100% |
| sources/JIRA-SV-12289-tickets-2026-12-09.md | 63,957 B | 965 | 100%: lines 1-150 read; lines 151-965 read with every requirement line that is word-for-word PRD v27 (134 lines) proven equal by script, every other line (409) read |
| sources/TECH-PLAN-Bill-To-2026-12-09.md (rev 4) | 158,467 B | 1,163 | lines 1-942 read (section 1: 168 requirement lines proven word-for-word equal to PRD v27 by script, the other 89 read); lines 942-1163 (section 10 file-by-requirement table, section 11 ticket table) scanned by script for any look or wording statement (none beyond file names) |
| currency-2026-12-07/CURRENCY-CHECK-2026-12-07.md | 3,063 B | 29 | 100% |
| design-2026-11-09/DESIGN-VISUAL-INVENTORY.md, DESIGN-CASE-CHECKLIST-2026-11-09.md | 17,496 B / 5,145 B | 141 / 24 | 100% |
| slack-2026-12-08/DRAFTS.json (schema) | 22,440 B | - | schema and first draft read |
| verify-2026-12-09/tms-live-2026-12-09.json | 1,007,073 B | - | the 82 design cases read in full (2,033 lines of plain text); all 375 titles; 8 behaviour cases read in full (10000792, 10005473, 10005474, 10005478, 10005479, 10000764, 10000781, 10000782) |
| design-current/project/*.dc.html (8 boards) | 104,954 B | 1,202 | 100% (captions, labels, alt texts; script and tool) |
| design-current/project/canvas.json | 2,283 B | 131 | 100% |
| design-current/project/shots/ (150 pictures, 17 MB) | - | - | 150 of 150 viewed (see the visual inventory header for how) |
| design library ds/shopview (components.css, colors_and_type.css, tokens.css, tokens.json) | 267 KB | - | every always/never/must/should line (19) and the TOOLTIP section read; the rest was read on 9 Nov and is unchanged (same copy date) |

The current package copy has no viewer runtime (`support.js`) and no `ds/` folder; the boards reference both. Design file versions: 4 boards
and canvas.json are byte-identical to the 7 Dec copy; AssetTab, DefaultBillTo, DeletePayer and Main to the 1 Dec copy. Pictures: 26 equal
to the 1 Dec copy, 7 equal to the 7 Dec copy, **11 changed after 1 Dec** (7 orphan after-p4-* renders and 4 page 5 pictures:
after-p5-aj-invoices, -aj-rows-selected, -phone-aj-invoices, -valders-invoices-all) - the 7 Dec currency check compared board text only
and did not see the page 5 picture change (heading now "Service For").

## B. One-click sweep

Not run, because nothing in the package can be clicked: each board's only script is `class Component extends DCLogic { renderVals() {
return {}; } }`, and a search of all 8 boards for onclick, button, input, select, links and listeners finds only the two stylesheet links.
A headless Chrome render of two boards was tried and did not finish (the viewer runtime is not in the copy); it was stopped and its
profile deleted. Every on-screen state is a picture, so the screens were read from the 150 pictures instead (gate 4).

## C. Multi-step flows (picture sequences, followed in board order and compared with PRD v27 and the cases)

| Flow | Pictures in order | Matches PRD v27 | Cases |
|---|---|---|---|
| New Customer: field -> open -> search -> pick | p1 field-empty, -open, -search, -picked | S2-R1..R5 | 10005355-10005357 |
| Edit Customer: saved -> open -> search | p1 edit-customer-buda, -open, -search | S2-R1..R3, S3-R3 | 10005358, 10005359 |
| Customer card -> Change -> list open | p1 buda-page, -change-dialog, -change-dialog-open | S1-R1..R5 | 10005361, 10005363, 10005422, 10005427, 10005483 |
| Payer -> Pays for tooltip -> window | p1 aj-page, -pays-for-tooltip, -pays-for-dialog | S1-R7..R10 | 10005364-10005366 |
| Work order Bill To: rest -> open -> search -> no match -> picked; long name hover / phone tap | p2 wo-self-card ... wo-billto-picked; long-bill-to-* | S3-R1..R5, S3-R10 | 10005371-10005373, 10005426, 10005522, 10005523 |
| Locked: card -> hover -> click (invoiced, deposit, no AP/AR, phone) | p3 invoiced-*, deposits-*, mary-* | S5-R1..R6, S5-N1..N3, section 8 | 10005380-10005385, 10005421 |
| Credit Hold: banner -> Finance -> Change Bill To (desktop, phone) | p3 credit-hold-*, phone-credit-hold-* | S7-R6, S7-R7, S7-R11 | 10005386, 10005387, 10005428-10005430 |
| Delete payer: Edit Customer -> Confirmation -> Delete Customer -> Remove confirm -> back on Confirmation -> reloaded | p6 edit-bottom ... del-after-remove | S12-R1..R6, D8 | 10005409-10005411, 10005423 |
| Asset tab: default -> chip open -> one picked -> applied; 1600 search; Bill To column top / scrolled | p7 all | S14-R1..R6 | 10005412-10005418, 10005425, 10005432, 10005482 |
| Reverse: paid by other -> Open Payments landing; self; phone; deposit only | p5 reverse-* | S11-R5, S11-R5a, S11-R6 | 10005405-10005408 (CHANGE: letter-case note), 10000792 |

No drag and no menu inside a view is defined. Not drawn (design-silent, cover "What is not shown"): portal, QuickBooks, AccountingHub,
IBS export, CSV, Public API, Change Customer refusals, Internal / No Charge, Create Invoice M2 tooltip and toast, D8 with more than one
dependent, I1, N1, N2.

## D. PRD -> design (Rule 130, skill 21 §6c)

`spec_to_design_check.py --prd PRD v27 --design design-current/project/*.dc.html --register ../DESIGN-DIVERGENCE-REGISTER.json` -> 22 PRD
words not in the files, 14 reported open (exit 1). The tool reads the PRD's escaped brackets (`\[customer\]`) as different keys from the
register's, which explains 6 of them. Closure of all 22:

| PRD | Words | Closed by |
|---|---|---|
| S1-R5, S3-R3, S2-R4 | "[customer] (this customer)", "[name typed so far] (this customer)" | SHOWN in pictures (register: SHOWN-WHEN-DRIVEN; escaped-key mismatch only) |
| S1-R9, S1-R10 | "[customer] pays for", "These customers bill ..." | SHOWN in after-p1-aj-pays-for-dialog (register) |
| S2-R4 | "New customer (this customer)" | DESIGN-SILENT (register BT-N03) |
| S2-R6, S2-R7 | "Add Address 2", "Remove Address 2" | DESIGN-SILENT (BT-N04) |
| S5-R7 | "[N] customers" | DESIGN-SILENT (BT-N08) |
| S7-R4 | "PO is required" | SHOWN in pictures (Edit Customer checkbox, after-p1-edit-customer-buda) |
| S7-R4 | "Customer PO is required." | DESIGN-SILENT (toast not drawn); behaviour 10000733 |
| S7-R5 | "Over limit" (CASE-DIFFERS) | the pill is production's existing "Over Limit"; PRD's own S7-R11 writes "Over Limit" - no new label |
| S7-N2 | self-paying Credit Hold texts | DESIGN-SILENT (BT-N10) |
| S11-R5 | "Warning" (CASE-DIFFERS) | SHOWN as the window title in after-p5-reverse-* |
| S12-R7 | "Company with a work order cannot be deleted." | DESIGN-SILENT (BT-N15) |
| S14-R5 | "Search customers" | DESIGN-SILENT (BT-N17); behaviour 10000819 |
| S16-R2 | "Billed to [Bill To]" | DESIGN-SILENT (portal, BT-N19) |
| S19-R3 | "(IBS#: [number])" | SHOWN in production renders (before-p4-*-pays-for-itself); 10005400 |
| S19-R6, S19-N1, S19-R7 | "Service Customer", "bill_to" | DESIGN-SILENT (no screen, BT-N20) |

By hand, every dialog, menu, tooltip, toast and message (visual inventory, section B). Differences found in this pass and how each is closed:

| # | Difference | Closed by |
|---|---|---|
| N1 | Payer's Invoices tab pictures (changed after 1 Dec) read "Service For"; PRD v27 S10-R6 and the board caption say "Customer" | RULING: PRD v27 + the caption ("Renamed from "Service For" in Fabian's review"). Cases keep "Customer" with a picture note (10005401, 10005431). FYI to Chris: pictures need retaking |
| N2 | Tooltips start at the window's left edge with no arrow (newest picture 2 Dec) vs the design library and 10005419 | OPEN: QUESTIONS-C question A (not sent) |
| N3 | Design note says the postal rule covers "the shop address"; every modern picture prints the shop address over two lines; PRD S8-R1 lists the row blocks only | OPEN: QUESTIONS-C question B (not sent). Design draws no version with the shop address joined, so no held design-version case (Rule 130.5, design-silent) |
| N4 | M7 window picture: old words and "Open Deposits" | PO-RULED: PRD v26/v27 M7 (Chris Ward, 7-8 Dec); 10000792 and 10005480 name the picture as out of date |
| N5 | Page 3 Finance picture shows the replaced "SERVICE FOR" strip | RULING: design page 4 ("The layout replaces the earlier full-width Customer band") and PRD v27 S8; note added to 10005429 |
| N6 | Pre-2 Dec page 4 pictures split province / postal code | RULING: PRD v22+ S8-R3a and the design's own 2 Dec row; note and picture added to 10005389 |
| N7 | Reverse window buttons in title case | RULING: PRD v27 S11-R6; question 18 withdrawn 1 Dec; notes added to 10005405, 10005406, 10005408 |

**Register (`bill-to/DESIGN-DIVERGENCE-REGISTER.json`) is out of date** (made 9 Nov on PRD v0.5: "unsent_questions 13", 13 differences
marked QUESTION). Proposed update for the coordinator (not written by this worker): BT-D01 answer 4 / PRD v22 S3-R3; BT-D02 answer 5 / PRD
v23 section 8; BT-D03 answer 6 / PRD v22 S1-R4; BT-D04 answer 7 / PRD v22 S12-R4; BT-D05 PRD v21 S7-R1 (q8 withdrawn); BT-D06 answer 9 /
PRD v22 S3-R10; BT-D07 answer 10; BT-D08 closed 12 Nov by the library rule, reopened as N2; BT-D09 answer 12; BT-D10 answer 13 / PRD v22
S7-R6; BT-D11 PRD v21 S14-R6 (q14 withdrawn); BT-D12 PRD v21 S18-R2 (q15 withdrawn); BT-D13 picture accuracy (not asked); add N1-N7;
"unsent_questions": 2 (A, B); design version 1796737277-68ef; PRD v27.

## E. Design-case checklist, skill 21 §6d (Rule 133)

| # | Line | Status | Evidence |
|---|---|---|---|
| 1 | Every screen and state drawn has a design case with its picture | ✅ | Visual inventory A: 77 screen rows covered (all but V22, V55 and V68 by a design case; those three by behaviour cases that attach the picture - 10005474, 10000792 - and, for V55, the new drafts NEW-D-88..90), 6 out of scope with the written reason. Only the light theme and widths 1440/1600/390 are drawn |
| 2 | Every menu, dialog, tooltip, toast, prompt, empty state listed row by row against the PRD | ✅ | Visual inventory B (19 elements) |
| 3 | Every label letter for letter | ✅ | Visual inventory C; 2 tool CASE-DIFFERS closed |
| 4 | Every design behaviour that differs from the PRD has a held design-version case and a SENT question | ⚠️ | N1, N4-N7 closed by rulings (nothing to hold). N2 and N3: questions drafted, **not sent**; N3 is design-silent (no held case possible); N2 differs from the design library, not the PRD (PRD silent on place), so Rule 130.5 does not require a held case - if the QA lead wants one anyway, it is "Design: Bill To tooltip opens under the card from the window's left edge", HOLD on question A |
| 5 | Both directions | ✅ | Text inventory (design -> cases) and table D (PRD -> design) |
| 6 | Sizes, spacing, colours, icons, columns, 1440/1536, overlap, truncation; library sentences | ✅ | Visual inventory D and E |
| 7 | Every PRD look sentence has a design case | ✅ | S1-R1/R7/R8, S2-R2/R3/N1, S3-R1/R10, S4-R2, S5-R1/R4, S7-R6, S8-R1..R7 and **S8-R3a on every document** (new drafts NEW-D-88..90 close the estimate, part sale invoice and batch), S10-R6, S11-R6, S14-R2/R6 |
| 8 | Written down | ✅ | This file, both inventories, VERDICTS-C.json, DRAFTS-C.json; register update proposed above |
| 9 | Stress data wherever typed text shows | ✅ | 10005400 and the "Long and unusual names" cases listed in visual inventory D |
| 10 | Layout stays put when the screen changes state | ✅ | 10005418, 10005431, 10005432, 10001729; the design's own pictures of the same screen in two states compared (asset tab with/without column, Invoices tab with/without column): columns move by design, accepted by the PRD rules for when the column shows |

## F. Lessons register applied

L-01 look per screen, visual inventory, library sentences (V-rows, section E) · L-02 both directions, closures (table D) · L-03 no Jira write
· L-04 letter case (section C) · L-05 checklist (table E) · L-06 every changed case rewritten whole with a per-part record (DRAFTS-C per_part)
· L-07 no secrets written; no commit · L-08 one action per step (drafts checked by script) · L-09 no bundled checks added; new postal cases
split per document · L-10 preconditions say what is needed, no who-to-ask · L-11 every new precondition is used by a step or result ·
L-12 no background job reported as running (the one Chrome render was stopped and is reported) · L-13 drafts read in full, not only gates
(UPD-10005389, UPD-10005372, NEW-D-90 printed and read) · L-14 nothing a tester cannot set up · L-15 the Counter Sale step gets a control
(10005372) · L-16 results say what is seen · L-17 format = the suite's current case shape, no Blocked line · L-18/L-19 no tool writes a
record as a side effect (the inventory tool writes only its own output files in this folder) · L-20 each question checked against every
source first; 5 candidate differences closed without a question · L-21 stress and before/after (lines 9, 10) · L-22 no comparison case
written · L-23 no sheet edit.

## G. For the coordinator and workers A / B (facts only)

- Behaviour cases outside scope C attach the same out-of-date pictures; each needs the same one-line picture note only if its results lean
  on the picture's detail: "Service For" heading - 10000779, 10000781, 10001737, 10000873, 10000875, 10005184, 10000774, 10000845,
  10000874; old SERVICE FOR strip on the Finance estimate - 10000733, 10000734, 10000737, 10000738, 10000742, 10005326, 10005328, 10005913,
  10005914; title-case reverse buttons - 10000789, 10000790, 10005181, 10005182, 10005481, 10005909.
- NEW-D-88/89/90 (province and postal code on the estimate, part sale invoice and batch) sit next to worker B's folder "Customer, Bill To
  and Remit Payment To on invoices and estimates" (10005478/10005479 cover invoices); de-duplicate if B drafts the same.
- `BILL-TO-SETUP-FILE.md` is the 9 Nov v0.5 library and still names the retired "Service For" band cases (D-36..D-48); it is not used by
  testers but is out of date.

## OUTSTANDING - what is needed

- QA lead: send questions A and B (QUESTIONS-C.md) on the Bill To sheet (Rule 131: same sheet, bottom rows, a new colour), or say they
  should not go. Until then Rule 126.6 counts 2 unsent.
- QA lead: OK the reading gap in `BILL-TO-SETUP-FILE.md` lines 59-3385 (behaviour recipes, outside scope C), or have it read.
- Waiting on the PO (Rule 132): nothing open on the Bill To sheet today (questions 1-30 answered or withdrawn by 8 Dec); A and B are new.
