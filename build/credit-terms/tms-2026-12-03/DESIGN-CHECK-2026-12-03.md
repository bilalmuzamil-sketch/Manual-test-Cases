# Credit Terms — design check against PRD v10 and the live TMS cases (Task 4), 3 Dec 2026

Design canvas "Default Credit Terms" (https://claude.ai/artifact/2erYxWz2ffDNcoXzEfu6wf) is byte-identical to the 23 Oct 2026 drive
(`../design-2026-12-03/DESIGN-CURRENCY-2026-12-03.md`: all 9 boards, canvas.json, design-system copy and 25 shots unchanged), so the 23 Oct
inventories stay valid. Inputs: `../design-2026-10-23/DESIGN-TEXT-INVENTORY.json` (962 texts), `SPEC-TO-DESIGN-2026-10-23.json` (`by_hand`
rows), `DESIGN-FIGURES-2026-10-23.json`, `DESIGN-CASE-PLAN.md`, `DESIGN-CASE-CHECKLIST-2026-10-23.md`, `../DESIGN-DIVERGENCE-REGISTER.json`.

## (a) PRD v10 → design: the six v10 changes

| v10 change | What the design shows | Outcome |
|---|---|---|
| "In use": a reversed invoice does not count | No board draws a reversed invoice; page 1 figure 7 shows "Used by 1 customer and 2 vendors" (no invoices) | DESIGN-SILENT — nothing differs |
| S4-R11: note names the old term plainly, in the shop's spelling ("from Net 30" for "NET 30") | Page 2 figure 5 caption quotes the note pattern only: "Credit term changed from {old term} to {new term} by {user name} (Move Customers)." No note is drawn (`by_hand` S4-R11: NOT SHOWN) | DESIGN-SILENT — nothing differs |
| S5-R8: every other screen (A/R Aging Collection, the work order) shows the plain name | No A/R Aging Collection board and no work-order screen with the customer's term; "(Inactive)" appears only on the customer card, Edit Customer, the vendor card and Edit Vendor (pages 6 and 7); page 9 invoices show the plain name | DESIGN-SILENT for the new screens — nothing differs |
| S7-R8: a re-dated invoice uses the invoice's own term | Page 9 shows invoice dates and due dates only; no re-dated invoice (`by_hand` S7-R8: NO SCREEN) | DESIGN-SILENT — nothing differs |
| S8-R6: Edit Customer and the Public API update the QuickBooks customer at once; Move Customers and imports at the next invoice sync | **Page 2 figure 5 ("Moved", picture `ct-p2-05-moved.png`) caption: "Invoices already created keep their term and due date. ShopView only: QuickBooks customer records are not changed, as after any customer edit today."** | **DIFFERS** (behaviour, and it also says Edit Customer does not update QuickBooks). New register row proposed **CT-D11**; PO question 19 (draft, merged with the PRD's own contradiction and the plan's); held design-version case **V10-N06** (Rule 130 item 5, `AUTOMATION: HOLD - waiting on the PO (question 19)`); the PRD-following cases are 724051 (V10-U06), 724052 (V10-U07), V10-N04, V10-N05 |
| S10-R7: vendor API spelling, blank term → COD | No board (Story 10 has no canvas page; `by_hand` S10-R7: NO SCREEN) | DESIGN-SILENT |

Differences found: **1** (CT-D11). Proposed register row (for the coordinator to add to `DESIGN-DIVERGENCE-REGISTER.json`):
`{"id": "CT-D11", "kind": "behaviour", "board": "Default.dc.html (page 2), figure 5 \"Moved\" (caption)", "picture": "images/ct-p2-05-moved.png",
"design_words": "ShopView only: QuickBooks customer records are not changed, as after any customer edit today.", "prd_words": "Changing a
customer's term in Edit Customer or through the Public API updates the QuickBooks customer's term at once, as today. Move Customers … and imports
send nothing to QuickBooks by themselves; the next invoice sync for that customer updates the QuickBooks customer's term." (S8-R6, v10),
"outcome": "question 19 (draft 3 Dec 2026); held case V10-N06"}`.

## (b) Design inventory → live TMS cases

Every inventory text that needs coverage (PRD-MATCH 218, LOOK-ONLY 61, SPEC-CONFLICT 7 = 286; DATA 335 and OUT-OF-SCOPE 341 need none) was
matched against the 342 live cases (`design_inventory_map.json`, one row per text with the case ids):

| Result | Count |
|---|---|
| Text found word for word in a live case | 162 |
| Covered by meaning (demo names and counts such as "Move 214 Customers", "Net 10 (Inactive)", "Audit Demo"; captions; icon glyphs; screen-reader labels "Actions for …"; provenance notes "Source: …") — each mapped to the live cases that check it | 122 |
| **Not covered by the live text** | **2** |

The two:
1. "Credit Hold keeps its own, separate warning ("This customer is on credit hold and the work order will not be able to be invoiced."),
   unchanged." (page 8 figure 2 caption) — the live case 724066 (S9-07) expected "The New Work Order goes straight on as for any customer".
   Handled by **UPDATE V10-U08** (behaviour case, its live folder S9); no new design-look case is needed (the design draws no picture of that
   message).
2. "Invoices already created keep their term and due date. ShopView only: QuickBooks customer records are not changed …" — the CT-D11 difference
   above; handled by held **NEW V10-N06** ("Miscellaneous", behavioural).

Design-case plan → live cases: the plan's 53 cases (DL-01 … DL-49 = D-01 … D-49, DV-01 … DV-04 = D-50 … D-53) are all live in folder 91468
except **D-38** ("Credit Terms Log load error looks as designed"), which the QA lead had deleted on 26 Oct 2026 (L-14: a manual tester cannot make
the log fail). It stays in `no_manual_case`; no new design case is drafted. The checklist's eight lines still hold for the unchanged design; line 4
now also needs question 19 sent.

New design-look cases ("Miscellaneous/Design — how it looks"): **0**. New behaviour cases from the design check ("Miscellaneous"): **1** (V10-N06,
held). Updated from the design check: **1** (724066).

## (c) Design questions 8–12

See `QUESTION-RECHECK-2026-12-03.md`: all five still open; v10 and the plan change nothing about them.

## Reading coverage

| File | Size | Read |
|---|---|---|
| `design-2026-12-03/DESIGN-CURRENCY-2026-12-03.md` | 1,642 B | 100% |
| `design-2026-10-23/DESIGN-CASE-CHECKLIST-2026-10-23.md` | 6,644 B | 100% |
| `design-2026-10-23/DESIGN-TEXT-INVENTORY.json` | 410,399 B, 962 rows | every row processed by script; the 286 rows needing coverage matched and the 124 without a word-for-word match read and classified one by one; every row touching the six v10 topics printed and read |
| `design-2026-10-23/SPEC-TO-DESIGN-2026-10-23.json` | 78,125 B | searched by script for the six v10 codes; the 8 matching `by_hand` rows read |
| `design-2026-10-23/DESIGN-FIGURES-2026-10-23.json` | 67,507 B | searched by script; the two figures used (page 2 fig 5, page 8 fig 2) read |
| `design-2026-10-23/DESIGN-CASE-PLAN.md` | 19,203 B | its 53 case ids extracted and compared with the live keys; the DL-38 row read |
| `DESIGN-DIVERGENCE-REGISTER.json` | 20,182 B | the ten `differences` rows read (first 420 characters each) and its keys listed |
