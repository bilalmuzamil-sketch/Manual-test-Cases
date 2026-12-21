# PO and Receiving — PRD review run log digest

Feature squad: **PO and Receiving** · Epic **SV-13714** · Built 21 Dec 2026.

## What was read

| Item | Value |
|---|---|
| File | `build/po-receiving/sources/CONFLUENCE-966590477-run-log-v3-read-2026-12-21.md` (Confluence page 966590477, version 3) |
| Size | 289,590 characters |
| Read | **100%**, in fifteen `read()[A:B]` slices of about 20,000 characters each, read in order with nothing skipped: 0–20,000 · 20,000–40,000 · 40,000–60,000 · 60,000–80,000 · 80,000–100,000 · 100,000–120,000 · 120,000–140,000 · 140,000–160,000 · 160,000–180,000 · 180,000–200,000 · 200,000–220,000 · 220,000–240,000 · 240,000–260,000 · 260,000–280,000 · 280,000–289,590 |

## What the run log is

- It is the PM's PRD review tool output ("pm-prd-review" 0.22.0) for this PRD.
- Last run: 2 Dec 2026, against **PRD Draft v0.23 (Confluence version 33)**. Runner: the owning PM (Ammar).
- It is one JSON record holding:
  - triage and verdict
  - the 38 review cards that fired
  - about 100 items (IT-1…IT-79, OQ-1…OQ-38), each with severity, status, answer and history
  - the list of stale knowledge-base facts touched
  - 31 recorded decisions (DR-1…DR-31) from the live reviews R1 (15 Oct), R2 (20 Oct) and R4 (19 Nov)
  - an audit trail of five runs, and a "decisions checked" list
- **It is a review of the PRD at v33, not a source of expected behaviour.** The PRD is now at **v146** (more than 110 versions later). Every finding below was checked against v146 before it was kept.

## Superseded — no longer matters for test cases at v146 (and why)

| Run-log item(s) | Topic | Why superseded |
|---|---|---|
| DR-3, IT-75, OQ-35, OQ-36 | Combined purchase order across work orders; "future work orders" | DR-3 itself is marked superseded by DR-18 (one PO per work order, 19 Nov). v146 Key Decision 1 is one PO per work order. |
| IT-77, IT-30, IT-33, IT-20, OQ-11, IT-39, IT-78 | Vendor Bills — Approve & Post permission, approval limits, correction approval and withdrawal, release-day Delete notice | The Approve & Post permission and its limits were removed from the PRD after v33. At v146, paid / closed-period corrections become a linked credit or additional invoice (S9-R18, S13-R16). Delete PO uses VOM › Delete (S16-R2). |
| IT-18, IT-26, IT-25, IT-32, IT-22 (parts), OQ-14 | Typed vendor total, mismatch holds, held-bill states, "Not a separate bill" | The typed vendor total and mismatch hold were retired. v146 Receive Parts calculates Total (S6-R19). Holds are the export holds in S13-R23 only. |
| IT-23, IT-27, OQ-22 | Billed Quantity vs Received Quantity | Billed Quantity was removed. v146 has one "Qty Received" (S13-R15) and handles billed-short via S6-R9. |
| IT-69, IT-7 | "Arrived, needs placing" step; invoice-to-come tab | Dropped in R4 (DR-24). Not in v146. |
| IT-62 | Cost review queue | Dropped in R4 (DR-25). |
| IT-79, OQ-16 (parts) | Repricing after an unpaid-bill cost edit | Decided D1 (2 Dec): a cost corrected after receipt keeps its selling price (S9-R24). |
| IT-8 | Shop-absorbs-freight control | Decided: no control. A shop lowers the customer amount, down to $0 (S11-R2). |
| DR-7, Inventory page receive / Add to PO items | Receiving from the Inventory page | At v146 the Inventory page stays as today except Quick Receive. |
| IT-47 … IT-60, OQ-1, OQ-29 … OQ-33 | Business case, goals, jobs, problem statement (Steps 1–2) | Wording items, resolved in R1 / R2. No testable behaviour. |
| IT-6, IT-13, IT-36, IT-37, IT-38, OQ-6, OQ-10, OQ-18, OQ-24, OQ-25 | Key-decision citations, change log, requirement length, PRD split, success measures, design approval | PRD-authoring items. No testable behaviour. |
| IT-21, OQ-17 | Freight and tax on one location's share of a shared bill | v146 keeps each location's share as its own vendor invoice (S13-R37). The shared-bill model is V2. The landed-freight question folds into the new-suite freight cases. |

## Still matters for test cases at v146

| Run-log item | Finding | How it is used |
|---|---|---|
| IT-63 / DR-27 | The design authority called today's vendor-ignored duplicate check "a data-modelling fault", "to be confirmed with a quick test". | Confirmed from code (develop ignores the vendor; stock is checked organisation-wide, job receipts at the location). S13-R4 changes it. New-suite cases, plus RETIRE C29362. |
| OQ-37 | The PM's source check: QuickBooks gets the vendor invoice number as the bill number, the PO number only in a note. The duplicate pre-check ignores the vendor. Accounting Hub builds the bill from the delivery id and invoice number. A 23 Nov QuickBooks sandbox test reproduced today's failure (one invoice across two POs: only the first bill reaches QuickBooks). | Matches develop (`VendorBillCreateSyncService.php`). Supports INV-79 / INV-82. The multi-PO export cases are new (Story 17). |
| OQ-9 | "On the build, does one vendor invoice across two POs export as one QuickBooks bill with the original number, the full total and both PO numbers?" plus two invoices on one PO, and the same number from two vendors. Open, "waits for the build". | Three named end-to-end cases for the new suite (Story 17). Build Verification runs them. |
| DR-17 | Workaround: shops add -1 / -2 / -3 to invoice numbers (about 1,070 times at 218 of 563 locations). | Pre-release invoices with suffixed numbers must export and stay as they are (INV-49, S9-R25). Add a suffixed-number example to that case. |
| IT-58 | Known defect today: only the first bill reaches QuickBooks for one invoice across several work-order POs. KB fact f-vendorless-po-qb-blocked: POs with no vendor are held back from QuickBooks. | Defect: the baseline notes it; a must-not-change case must not assert it. Vendorless hold-back → INV-83. |
| What's New v0.68 (in IT-56 context) | Waiting On Parts is an optional column on the Work Orders list and Board, not a status. | Agrees with develop (hidden by default). INV-54. |
| Receive later (IT-69 detail, DR-24) | Shipped in v26.39.0. The packing-slip case uses the existing permissioned Receive later. | INV-40. |
| IT-31 | "What do corrections and landed freight do to average cost for units already used?" Open at v33. | Still silent at v146 for inventory Average Cost after edits. **PO-QUESTION INV-48.** |
| IT-11 | "Do the Receive paths keep Core OK and NOT OK?" | Answered at v146 by S6-R32 ("keep today's behaviour"). INV-28. |
| OQ-21 | S6-R5 says part search ignores asterisks and spaces "as today", but KB fact f-search-special-char-failures records failures on both. Open. | Still in v146. **PO-QUESTION INV-32.** |
| IT-14 / OQ-27 | Permission names in the PRD differ from the labels in code; awaiting a production capture of the role editor. | Develop labels: "Part Library and Inventory", "Vendor and order management", "Order parts", "Receive later". Cases use the build's labels. INV-77 asks the delete-right question. |
| IT-12 | "Part Library" vs "Catalog": the PM confirmed a later rename. | Develop shows "Part Library". INV-01. |
| OQ-20 | Accounting Hub grants "Owner and Admin", but ShopView has no Owner role (KB fact). | No longer applies to v146 permissions (Approve & Post removed). Keep in mind for any role named in a precondition: use real role names only. |
| IT-24 / OQ-34 (release day) | Do new rules apply to bills saved before release but not yet exported? Open POs at release keep their numbers. | v146 Story 15 (S15-R4, R15, R16, R31) and S9-R25 answer most of it. Release-day cases: INV-08, INV-49. |
| IT-28 | Invoice numbers up to 100 characters reach integrators. Today's limit is 21. | Matches develop (21). Open API cases must check that a long number does not break the existing fields (INV-84). |
| OQ-15 / IT-16 | Duplicate-check edge cases, and the shortened QuickBooks reference (last 21 characters) following a different duplicate rule. | v146 S17-R1 / S17-R3 define it. New-suite cases include a 22+ character number and two vendors sharing one number. |
| OQ-38 | A later receipt of billed backorders on a posted bill uses the **receipt date** for the closed-period check (S13-R38). | New-suite case (Story 13). The baseline guard is INV-39. |
| IT-17 | Two price notices for one repricing (S9-R16 and Tiered Pricing S11-R15). | Linked to the Tiered Pricing conflict: **PO-QUESTION INV-43**. |
| IT-9, IT-19 | S9-R1 depends on Tiered Pricing, with no slip plan recorded. | Develop already runs Tiered Pricing. **PO-QUESTION INV-43**. |

## Net effect on the baseline

- **Confirmed by code:** OQ-37 (QuickBooks bill number and note), IT-63 (vendor ignored on duplicates), IT-58 (the first-bill-only defect mechanism), Waiting On Parts is a column.
- **Raised as PO questions:** IT-31 → INV-48 · OQ-21 → INV-32 · IT-9 / IT-17 / IT-19 → INV-43.
- **Everything else** in the run log is superseded by v146 or is PRD-authoring housekeeping.
