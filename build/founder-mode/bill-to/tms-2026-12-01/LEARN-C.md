# Bill To, batch C (design): what to learn from Vladimir's TMS cases, and a page-to-requirement guide for pictures

Read-only review, 1 Dec 2026. Counts come from a script over all 231 live cases (`live-cases-2026-12-01.json`); examples were read in full.
Nothing here is applied to a case until the QA lead says yes (Rule 72); the batch C drafts follow our current rules.

## 1. Practices to adopt (proposals for the QA lead's permission)

| # | Practice | Example | Why it helps a manual tester | Rule it would touch |
|---|---|---|---|---|
| A1 | **A unique, fixed name for every record, made for this case only**: "BT-S1-1 Payer", "BT-S1-1 Branch", "BT-S8-1 Customer" (prefix = story and case number). | 10000626, 10000753 | The tester types exactly that name, searches for it, and the result can quote the real words ("Bill Invoices To" with "BT-S1-1 Payer") with no "[customer A's name]" brackets. Records never collide with another case's. | Rule 117 fourteenth amendment says to name records plainly ("customer A", "customer B"). Proposal: allow, and prefer, a fixed per-case name of the form "BT-<story>-<n> <role>". If approved, the 80 batch C drafts change mechanically (customer A → "BT-DC-nn Payer", and the "(the part in square brackets is …)" notes go away). |
| A2 | **Test data chosen so a result proves itself**: the customer's phone 555-0181 and the payer's 555-0182, so "the Customer block prints no phone" is checked by looking for one number. | 10000753 | A "not printed" result gets a control the tester can see (L-15). | Fits Rules 117 (examples) and 137; proposal: write it into skill 01 as a habit for every "does not show" result. |
| A3 | **The design's own example data** (Buda's address "8237 Brittney Divide", "Apt. 891"; a payer that has its own default for the one-hop rule). | 10000753, 10000641 | The tester's screen then looks like the attached picture, so a side-by-side check is easy. | None (it is an example value). Proposal: prefer the design's data in precondition examples. |
| A4 | **A visible reason inside a result**: "a 'Credit Hold' badge, although BT-S7-12 Branch is on COD"; arithmetic shown ("$10.00 + $30.00 = $40.00"). | 10000737, 10000703 | The tester sees why the result is right, so a wrong pass is less likely. | Already Rule 117 requirement 4 for arithmetic; proposal: extend "say why" to role-split results (customer vs Bill To). |
| A5 | **Timing turned into a hand step**: "Wait 10 seconds without clicking anything" before checking that the button toast has gone; "fades after about 3 seconds". | 10000695, 10000802 | Makes the PRD §8 fade times testable by hand with a clock. | None; proposal: use for every §8 timing sentence. |
| A6 | **One stress case per screen group** (a long name with spaces, a long name with none, and a name with & " ' < >), with a screenshot taken first and "every heading in the same place" results. | 10001726, 10001729, 10001742 | Covers checklist lines 9 and 10 (L-21) in few cases. | Rule 126 wants these in the "Design — how it looks" folder and Rule 136 wants independent parts split; proposal: keep his grouping (one stress case per screen), move them to the design folder. |
| A7 | **"Write it in the result comment"** for a text no source gives (today's prompt or refusal text), instead of inventing it. | 10000750, 10005185 | The case runs without an invented expectation (Rule 58). | Rule 141: comparing with "today" needs both sides seen under the same conditions. Proposal: allowed only where no source quotes the text, and only with a Rule 141 comparison step. |

## 2. Practices that hurt (with examples)

| # | Practice | Count / examples | Why it hurts | Rule |
|---|---|---|---|---|
| H1 | **"mark the test Blocked" lines** ("If the field cannot be saved, mark the test Blocked", "If no location has a Remit To, mark the test Blocked", "mark only this check Blocked"). | 83 cases, e.g. 10000626, 10000753, 10000816, 10001737 | The QA lead banned every variant on 26 Oct 2026. | Rule 117 fifteenth amendment |
| H2 | **No "Design — how it looks" folder and no pictures** attached to any case. | all 231 | Nothing compares a screen with the design's picture (L-01); the QA lead tests this feature himself and wants the pictures in every case. | Rules 126, 117 sixteenth amendment |
| H3 | **The design's version asserted while its PO question is open**: Cancel + Save (q6), current Bill To second (q4), name cut at the card edge (q9), sideways scroll at 1440 (q10). | 10000626, 10000659, 10000686, 10001742 | If Chris rules for the PRD, these cases pass a wrong build; the PRD-following case and a held design-version case should exist side by side. | Rules 58, 130 item 5 |
| H4 | **Expectations with no current source**: "the postal code is not split" (from the removed band rule), "never print the band" (band removed). | 10001762, 10000767 | A case can fail a correct build. | Rules 57, 64; new PO question 20 (PO-C.md) |
| H5 | **Organization-wide settings switched inside the steps** (the document design setting to legacy and back). | 7 cases: 10000753, 10000755, 10000762, 10000763, 10000766, 10000926, 10001762 | A case running at the same time on the same organization sees the wrong layout; one case checks two independent layouts. | Rule 137 ("Make sure …" precondition), Rule 136 (split) |
| H6 | **Two actions in one step** ("Open work order 1 and expand its Customer card", "Click New Part Sale and pick …", "Hover over the Bill To field, then click it"). | 117 cases have at least one such step | A failure cannot be pinned to one action. | Rule 135 |
| H7 | **Browser developer tools in a manual case** (Network throttling to see a loading state). | 10005179 | A manual tester is not allowed devtools. | Rule 114 |
| H8 | **Cases that name other tests** ("Other tests rely on it, so this test sets it back"); "that no other test uses" is fine as a data rule, but the first form ties cases together. | the "other tests rely on it" form in 9 cases (10000753, 10000755, 10000762, 10000763, 10000764, 10000766, 10000926, 10000935, 10001762); "that no other test uses" appears in most cases and is fine | A failed case leaves the shared setting changed for the next one. | Rule 137 |
| H9 | **Very long combined cases** (the card, the Change window, its list and the Pays for window in one case). | 10001726, 10001742 | One failure hides the rest. | Rule 136 |
| H10 | **No AUTOMATION line** in the Expected field. | all 231 | The suite's ready/held arithmetic cannot be read from the cases. | §5 conventions (AUTOMATION marker), brief format |

Counts: 7 practices to adopt (A1-A7), 10 that hurt (H1-H10).

## 3. Page-to-requirement guide for pictures (for A's and B's new cases)

Pick pictures by the requirement a case checks. Paths: `design-2026-12-01/files/project/shots/` for v5-*, v6-*, after-p5-* reverse and the
four reshot page 5 pictures (after-p5-aj-invoices, after-p5-aj-rows-selected, after-p5-phone-aj-invoices, after-p5-valders-invoices-all) and
before-p5-reverse-paid-bill-to; `design-2026-11-09/files/project/shots/` for everything else. **Never** attach an `after-p4-*` picture (old band).

| Requirement codes | Page | Pictures |
|---|---|---|
| S1-R1, R2, N1 (card line, Change) | 1 | after-p1-buda-page, before-p1-buda-page; phone after-p1-phone-buda-page |
| S1-R3, R4, R5 (Bill Invoices To window and list) | 1 | after-p1-buda-change-dialog, after-p1-buda-change-dialog-open |
| S1-R7..R10, S1-E1 (Pays for) | 1 | after-p1-aj-page, after-p1-aj-pays-for-tooltip, after-p1-aj-pays-for-dialog |
| S1-N2, S2-N1 (no AP/AR) | 1 | after-p1-mary-buda-page, after-p1-mary-new-customer, after-p1-mary-edit-customer-buda |
| S1-N3, S2-N3 (Counter Sale) | 1, 3 | after-p1-edit-customer-counter-sale, after-p3-counter-sale-not-offered |
| S2-R1..R5 (New Customer field) | 1 | after-p1-new-customer-field-empty, -open, -search, -picked, before-p1-new-customer |
| S2-R3, R6..R8 (Edit Customer, Address 2) | 1 | after-p1-edit-customer-buda, after-p1-edit-customer-buda-open, -search |
| S3-R1, R2, R5 (card field) | 2 | after-p2-wo-self-card, after-p2-wo79-card, after-p2-wo-billto-picked; part sale after-p2-part-sale-card; phone after-p2-phone-wo79-card |
| S3-R3, R4 (list, search, no match) | 2, 3 | after-p2-wo-billto-open, -search, -no-match, after-p3-counter-sale-not-offered |
| S3-R6, R8 (New Work Order) | 2 | after-p2-new-work-order, before-p2-new-work-order |
| S4-* (Authorizer) | 2 | after-p2-authorizer-open, after-p2-authorizer-open-scrolled, before-p2-authorizer-open |
| S5-R1..R3, R1a, E1, E3 (invoiced lock) | 3 | after-p3-invoiced-card, after-p3-invoiced-tooltip, after-p3-invoiced-toast |
| S5-R4..R8, E2, N2, N3 (deposit lock) | 3 | after-p3-deposits-card, -tooltip, -toast; no-button after-p3-mary-deposits-card, -toast; phone after-p3-mary-phone-deposits-toast |
| S6-* (Change Customer; no screen change) | 2 | after-p2-wo77-change-customer (the button), plus the Bill To field pictures |
| S7-R6..R9, R11 (Credit Hold) | 3 | after-p3-credit-hold-banner, -finance, -change-bill-to; phone after-p3-phone-credit-hold, -change-bill-to |
| S7-R5, R11 (Over Limit badge) | 2, 3 | before-p2-authorizer-open, before-p3-deposits-card (the pill's look) |
| S7-R5a, N1, N2 (New Work Order prompts) | 2 | after-p2-new-work-order (the window; prompts not shot) |
| S7-R1, R1a (Bill To block, phone) | 4 | v5-modern-invoice-4 (billed to other), v5-modern-invoice-1/-2 (self-billed, phone shown); legacy v6-legacy-invoice-4 (no phone) |
| S8-R1..R6, R8, R10, S8-N2 (billed to someone else) | 4 | modern v5-modern-invoice-4 (Remit), -3 (no Remit), v5-modern-estimate-4, v5-modern-partsale-4; legacy v6-legacy-invoice-4, -3; production before-p4-modern-invoice-billed-to-other, before-p4-legacy-invoice-billed-to-other, before-p4-modern-estimate-billed-to-other, before-p4-modern-part-sale-no-vehicle |
| S8-R7, S8-N1, N3 (self-billed, heading "Remit Payment To") | 4 | v5-modern-invoice-2, v5-modern-invoice-1, v5-legacy-invoice-2, v5-legacy-invoice-1 |
| S8-R9 (Ship To) | 4 | none: the v5/v6 "-5", "-6" Ship To renders are future, not this release |
| S9-* (invoice email) | 5 | after-p5-invoice-email, before-p5-invoice-email |
| S10-R1, R4, R6, R7, N1, N2 (payer's Invoices tab, payment) | 5 | after-p5-aj-invoices, after-p5-valders-invoices-all, after-p5-aj-rows-selected, after-p5-aj-new-payment, after-p5-orchard-invoices |
| S11-R5..R7 (Reverse a paid invoice, Open Payments) | 5 | after-p5-reverse-paid-bill-to, after-p5-reverse-paid-self, after-p5-reverse-open-payments-landing, before-p5-reverse-paid-bill-to; phone after-p5-phone-reverse-paid-bill-to |
| S12-* (delete a payer) | 6 | after-p6-edit-bottom, after-p6-delete-first, after-p6-blocked, after-p6-remove-confirm, after-p6-remove-result, after-p6-del-after-remove |
| S13-* (Work Order Log) | 2 | after-p2-wo-log, before-p2-wo-log |
| S14-* (asset Work Orders tab) | 7 | after-p7-asset-work-orders, after-p7-asset-customer-open, -picked-open, -applied, after-p7-asset854-work-orders, -bottom, after-p7-asset-work-orders-1600-search |
| Release day (asset tab, Address 2, heading, Open Payments, phone) | 1, 4, 5, 7 | as the matching story rows above |
| S15 (Internal/No Charge), S16 (portal), S17 (QuickBooks), S18 (AccountingHub), S19 export/API | — | none fits: no screen in the design (portal not shot; integrations have no screen). Where the case changes a Bill To on the card first, attach after-p2-wo-billto-picked; for IBS on the document attach v5-modern-invoice-4 / v5-modern-estimate-4 |
