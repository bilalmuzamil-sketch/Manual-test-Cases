# PO and Receiving — fixes for the 13 coverage gaps of the 21 Dec question filter (Rule 155), 22 Dec 2026

Feature squad: **PO and Receiving** ("Fast, Flexible Purchase Orders and Receiving", epic SV-13714). Audit: `COVERAGE-PROOF-2026-12-22.md` / `.json`
(84 items: 67 PROVEN, 17 GAP entries = 13 problems). **Drafts and local files only: nothing written to TMS, the claude.ai question page,
Jira, Slack or Confluence.** Every GAP entry in the proof JSON now carries a `fix_drafted` field.

Scripts (re-runnable record of exactly what changed): `tms-2026-12-22/coverage-gap-fixes/edit_gaps.py` (cases), `fix_readiness.py` (two
wording fixes for the Rule 141 gate), `edit_gap_files.py` (questions, quote, inventory, register); per-case log `GAP-FIX-LOG.json`.
Drafts are edited in the worker file holding each key and `drafts/merge_drafts.py` rebuilds `ALL-DRAFTS-2026-12-21.json` and
`authoring/proposals.json` (identical content; merge reports 0 problems).

Sources used for expected results: PRD v146 (`sources/CONFLUENCE-943128585-v146-read-2026-12-21.md`), review decisions
(`requirements/REVIEW-DECISIONS-digest.md`), the design of record (Main.dc.html sha256 ab58b953…, boards in `design-2026-12-21/`). The app
and the ShopView repository supplied labels only (Parts left navigation: "Supply Chain" › "Purchase Orders" / "Vendor Invoices",
`PartsLeftMenuNav.vue`). Reading: every PRD line quoted below and its whole requirement read in place; each design line named below read in
the master source with its template, to prove whether the text can show.

## Summary

| # | Problem (old question) | Fix | Keys | Needs |
|---|---|---|---|---|
| 1 | Q3 Search letter case | case rewritten | PR-S1-29 (C10006597) | TMS update |
| 2 | Q18 quote not verbatim | quote corrected | — | none |
| 3 | Q23 / D-29 empty and guard texts | 8 design cases + 1 held design case + 2 questions; 3 texts proved never shown | PR-D-88 … PR-D-96; questions 114, 115 | TMS create ×9; question page ×2 |
| 4 | Q36 alternate number "A…", never reused | case rewritten | PR-S3-46 (C10006818) | TMS update |
| 5 | Q38 "Destination Missing" | new case | PR-S3-53 | TMS create |
| 6 | Q59 Quick Receive History words | case rewritten (and made runnable) | PR-S6-75 (C10006991) | TMS update |
| 7 | Q93 which number the duplicate message names | new staging before/after case | PR-S14-48 | TMS create + staging "before" screenshots |
| 8 | Q103 second vendor on a job with several POs | new staging case | PR-S15-S18 | TMS create (set-up before deployment) |
| 9 | Q104 no Overdue flag on the PO list | case extended | PR-S1-34 (C10006602) | TMS update |
| 10 | Q106 vendor invoice crumb from global search | new case, held on kept Q73 | PR-S15-59 | TMS create (held) |
| 11 | Q122 bulk page short receipt | new case | PR-S5-64 | TMS create |
| 12 | Q139 no New pill on window titles | result added | PR-D-34 (C10007704) | TMS update |
| 13 | Q141 code texts no board shows | result added; the rest proved never shown | PR-S6-40 (C10006956) | TMS update |
| — | Rule 141 gate (found while checking) | both screenshots kept + side-by-side step | PR-S18-26 (C10007518) | TMS update |

Totals: **14 new cases** (1 held on kept question 73, 1 held on put-back question 114), **7 cases changed** (6 for the gaps + PR-S18-26),
**2 questions put back** (114, 115). Readiness check exit 0; timing check PASS (end of this file).

## Per problem

### 1. Old Q3 — Does Search match part of a word (and ignore letter case)?
- **Changed PR-S1-29 (C10006597)**, rewritten top to bottom: title "Search finds a part by part of its number, in any letter case"; a second
  work order "PR-S1-29 Other" (part PR-S1-29-BELT12) added so the search has a group to hide; steps 4–5 delete the text and type "hose7" in
  lower case; result 5 expects the PR-S1-29-HOSE77 group listed and "PR-S1-29 Other" hidden. Picture: main-tasks-auth-to-order-1440.png.
- Source: PRD v146 S1-R4 (Search matches part number …); design of record Main.dc.html 1787–1788
  `const qq = S.tkQ.trim().toLowerCase();` and the row text `.toLowerCase().indexOf(qq)` — the same source the filter used for the part-word answer.

### 2. Old Q18 — Assignee chip quote
- `QUESTION-FILTER-2026-12-21.json` old 18: quote replaced by the verbatim lines Main.dc.html 2884 (`asgChipText: … S.asgFilter.map((v) => (v === 'none' ? 'Unassigned' : v))[0] …`)
  and 2883 (`… cur.concat([o.value]) …`); `quote_corrected` field added. No case change (PR-S1-129 result 4 already right).

### 3. Old Q23 (merged W1-Q23 + W9-Q24, register row D-29) — empty and not-yet-possible texts
Each of the 12 texts was traced in the master to the condition that shows it:

| Text | Where it shows (design of record) | Outcome |
|---|---|---|
| "No work orders match." | Tasks Add Part, Destination search with no match (line 125) | **PR-D-88** |
| "No parts to order." | work order: Approve a line that has no parts, ordering on (line 2527) | **PR-D-89** |
| "No parts to receive." | same, Require Ordering Parts off | **PR-D-90** |
| "Nothing left to receive on the selected purchase orders." | bulk receive page with no lines left (line 405); reachable when a ticked PO is received meanwhile in a second tab | **PR-D-91** |
| "This invoice has no delivery items yet." | vendor invoice page, empty Delivery items (a carrier invoice) (line 2726) | **PR-D-92** |
| "No vendors match." | Record Carrier Invoice, Carrier search with no match (line 238) | **PR-D-93** |
| "No part found for [n]. No link is created by searching." | Look up a part at another location, unknown number (line 2356) | **PR-D-94** |
| "Added [part] to [WO], line [n]. It is in [tab]." | Tasks Add Part to a work order (board 1.10) | **PR-D-95** |
| "The parts below were not refreshed." | body of the "Parts could not be loaded." box (line 122) | **PR-D-96, held on question 114** (S1-R8 "identified as not refreshed") |
| "Tick Auth To Order parts." | Order tip on the Tasks bulk bar | **never shown**: the bar renders only with a tick (`hasSelection: pickedIds.length > 0`), the component's tip shows only on a disabled button, and on Auth To Order every ticked part is an Auth To Order part |
| "Tick the purchase orders to receive, then choose Receive." | `poMenuReceive` | **never shown**: no template element calls it (line 3106) |
| "No vendor invoices yet. Save a receipt to create one." | `billsHint` | **never shown**: computed, never rendered (line 3118) |

- **Question 115 put back**: the words for a Tasks tab that is empty without a search (S1-R12 "distinguish … a genuinely empty result");
  the design draws none. PR-S1-141 stays behaviour-only until answered (no case held). **Disagreement with the audit:** it said PR-S1-141 was
  "weakened"; the pre-filter result was a placeholder ("The empty message the PO gives shows"), and the design has no such words, so the
  right fix is the question, not a quoted text.
- Register D-29 closed (outcome, questions, held case, prd_case). Text inventory: 20 rows reclassified (`TEXT-INVENTORY-CLASSIFIED.json`
  `reclassified_2026_12_22`; table appended to `TEXT-INVENTORY-CLASSIFIED-SUMMARY.md`); unclassified still 0.

### 4. Old Q36 — alternate numbering, a reserved Draft that becomes a job's PO
- **Changed PR-S3-46 (C10006818)**, top to bottom: the look-only step 7 folded into step 6 (Rule 136); result 6 now expects a number starting
  with "A", then the location's number (for example A2-3001), not the Draft's number and not the work order's; steps 7–9 open a new Draft
  (breadcrumb, New PO, Save & Close) and the confirmation's PO number is not the Draft's written-down number. refs add S3-R12, S3-R5.
- Source: S3-R12 "A generated alternate number uses the letter A, the location's number as today's PO numbers show it, and its own counter per
  location, for example A2-3001"; S3-R17 "Either way the reserved number is released and never reused (S3-R5)".

### 5. Old Q38 — "Destination Missing" in the Drafts window
- **New PR-S3-53** (Obtain and share the PO reference): a Draft saved with a vendor and one line whose Destination was cleared → Tasks →
  Drafts → the row shows "Destination Missing" and neither "Vendor Missing" nor "Parts Missing" (the design shows Destination Missing only
  when parts are not missing, Main.dc.html 1407). Source: S3-R15 "Each row shows … what is missing (Vendor Missing, Parts Missing,
  Destination Missing, Freight Hold, or more than one)"; S3-R23. The "more than one" point stays covered by PR-S3-33.

### 6. Old Q59 — wording of the Quick Receive History entry
- **Changed PR-S6-75 (C10006991)**, top to bottom. The design's words now checked for all three POs: "Created inventory PO by Quick Receive
  ([your name])", "Added to PO by Quick Receive: [first work order's number] ([your name])", "Created PO by Quick Receive ([your name])",
  each with "Ordered with PR-S6-75 Napa ([your name])" (boards 20.7, 20.8; Main.dc.html 1925).
- **Also fixed (Rule 134):** steps 14–15 opened the Purchase Orders list, but every PO this receipt touches is fully received and leaves the
  list (S15-R28; board 20.7 says so). The POs are now opened from global search by part number (S15-R1). "Alternate purchase order
  numbering is off" added (result 19 expects the work order's number). Both work orders' numbers are noted.
- Inventory rows 1788 and 1792 (DATA) and 2404 (code fragment) → COVERED by PR-S6-75.
- **Flagged, not changed:** the four "Fill in the new line: …" steps each fill five or six fields (Rule 135). Splitting them makes ~20 more
  steps; left for the QA lead's decision.

### 7. Old Q93 — which number the duplicate message names
- **New staging case PR-S14-48** (To be Run On Staging; Rule 149 wording copied from the PR-INV staging pattern): type "pr-s14-48 ab*12"
  against PR-S14-48-AB12 → the message names the same number, letter for letter and in the same case, as the "before" screenshot.
- Why this and not a question: S14-N3 says the block stays "with today's message", so today's screen (taken on staging before deployment) is
  the recorded source of the words. **Needs staging "before" screenshots before the feature reaches staging.**

### 8. Old Q103 — a new vendor on a work order that already has several POs
- **New staging case PR-S15-S18** (To be Run On Staging): two pre-release POs for Napa; after deployment a Valley part ordered on the work
  order → it is on the newer PO beside the Napa part, the PO's vendor line names both, only the two POs are listed, the older PO unchanged.
- Source: S15-R22 "Purchases recorded after release go on the work order's most recently created PO"; S3-R11 "records the new vendor order
  separately under that same PO … including purchases from another vendor"; S15-R15; design board 20.7 (vendor line).

### 9. Old Q104 — no Overdue flag on the Purchase Orders list
- **Changed PR-S1-34 (C10006602)**: title "Overdue 10 days shows on Tasks and PO detail, not on the PO list"; steps 6–7 open the list and
  search the PO number; the row has no Overdue pill or flag while Tasks and PO detail show "Overdue 10 days" (the control). refs add S15-E2.
- Source: S1-R7 "flagged with an Overdue pill on its Tasks row and PO detail line"; S15-E2.

### 10. Old Q106 — vendor invoice breadcrumbs from other entry points
- **New PR-S15-59**, held on kept question 73 (only for which number fills "[number]"): global search → vendor invoice → "Vendor Invoices ›
  Delivery: [number]", not "Receive Parts › …". Source: S15-R27; S13-R15 (global search finds each vendor invoice).
- **Disagreement (part):** the audit also asked for a case from a PO's History. In the design of record the PO History entries are plain text
  with no link (Main.dc.html PO History panel), so PO History is not an entry point; no case.

### 11. Old Q122 — a work-order PO received short on the bulk receive page
- **New PR-S5-64** (Correct preparation and resolve actual commitments): tick the work order's PO → Receive Selected → 1 of 3 → "Receive This
  PO (1)" → saved with no delivery-status question → the PO is still listed. Source: S5-R5 "Neither Receive Parts nor the bulk receive page
  asks for today's Delivery status after a short receipt; the rest stays on the PO"; S15-R28.

### 12. Old Q139 — blue "New" pill beside new window titles
- **Changed PR-D-34 (C10007704)** result 4: no blue "New" pill beside the "Receive Parts" title (the title is the control). Source: review
  decision OQ-34 (the New pill "only affects design files, not the product"); IT-125 (the one product New pill is the Tasks left-navigation item).

### 13. Old Q141 — texts in the design's code that no board shows
- **Changed PR-S6-40 (C10006956)**: result 3 names the second row "Receive into bin" and step 4 chooses the bin in it (Main.dc.html 197; S6-R4).
- **"Tick parts first."** — **disagreement with the audit** ("a live Order tooltip"): it is never shown. The Inventory bulk bar renders only
  while a part is ticked (`hasSelection: itIds.length > 0`, line 1934), and BulkActionsBar shows a tip only on a disabled button
  (`ds/shopview/components/index.d.ts`: "tip says why a disabled one can't run"); with ticks the button is either enabled or disabled with a
  different tip. No case.
- **"Vendor collected", "Vendor has not yet confirmed.", "No active follow-ups."** — computed but never rendered (no template element uses
  `uoActive`, `authLabel` or `uoEmptyLabel`), and the follow-up page (Unowned Vendor Follow-up, S7-R15) is not in PRD v146. No question needed.

### Extra — PR-S18-26 (C10007518)
Failed the Rule 141 gate before this pass (no "both screenshots kept", no side-by-side step); fixed so the readiness check exits 0.

## Setup file
`SETUP-FILE-PO-AND-RECEIVING.md` §22 lists the records the new cases need (Draft with a cleared destination, lines awaiting approval with no
parts, two-tab bulk receive, carrier invoice, staging records made before deployment).

## Checks (22 Dec 2026)
- `python3 build/testing-tools/tester_readiness_check.py build/po-receiving --sample 0` → exit 0 (1203 cases, hard problems 0).
- `python3 build/testing-tools/timing_coverage_check.py build/po-receiving --prd …v146… --proposals` → PASS.
- Rule 147 for the new cases: PR-D-91 is a timing case (a PO received in a second tab before Receive Selected); failure-message case for the
  Tasks refresh is PR-D-96 / PR-S1-32; no new one-way change, status or save-with-nothing-changed point arises from these fixes.

## Same commit series, 22 Dec 2026: approved decisions (part B) and PRD Validation answers (part A, Rule 156)

- **Part B** (`tms-2026-12-22/decisions-b/edit_b.py`, log `B-FIX-LOG.json`): question 116 (no See Financial Data with Order parts or invoicing
  rights; holds PR-INV-051, PR-INV-051-2, PR-S6-53, PR-S6-78, PR-S16-17, PR-S16-18, PR-S16-34, PR-S9-58), PR-S3-15 role without Order parts,
  View History Logs preconditions on PR-S15-26 and PR-INV-003, question 117 (which-line window on "Add" or "Save & Close"; holds PR-S3-07,
  PR-S3-08), and the FIX-LOG-145 faults outside the first set (Work orders → View with Order parts, See Financial Data with Part sales /
  Invoicing, the 'Invoicing & payments' label, the "Supply Chain" path) in 126 cases; PR-INV-093 rewritten and PR-INV-041-3 amended from the
  staging pictures of 22 Dec 2026.
- **Part A** (`tms-2026-12-22/prd-validation-a/`): ledger `PRD-VALIDATION-ANSWER-LEDGER.json` / `.md`; 18 new cases and 8 rewritten for
  Ammar's 12 answers.
- Everything to write to TMS: `tms-2026-12-22/NEXT-WRITE-LIST.json` (32 create, 137 update, 22 held).
