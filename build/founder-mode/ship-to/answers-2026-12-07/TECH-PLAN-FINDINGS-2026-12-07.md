# Ship To: tech plan findings (7 Dec 2026)

Worker C draft. Read-only pass; nothing written to TMS, Jira, Google or any artifact.

**Sources compared**
- Tech plan: `sources/TECH-PLAN-Ship-To-2026-12-07.md` ("Ship To — Technical Implementation Plan", dated 4 Dec 2026, revision 3 of 7 Dec 2026, built on PRD page version 21).
- PRD now: Confluence 1044676610 **version 22**, last modified 2026-12-07T14:25:14Z by Chris Ward, version message "Bilal QA answers 2026-12-07"
  (`sources/CONFLUENCE-1044676610-v22-read-2026-12-07.md`; diff against v21 in `sources/PRD-DIFF-v21-to-v22-2026-12-07.txt`, 12 requirement lines changed, 2 added, 1 change-log row).
- Chris Ward's 15 answers (`po-answers-CHRIS-2026-12-07.md`). Bill To PRD v24 where the plan depends on it.

A PRD and a tech plan are written at different times and for different readers, so differences are expected. The plan was written on PRD v21
on 4 Dec; v22 was published on 7 Dec after Chris answered our questions. Wording below is neutral (Skill 23).

## Which of Chris's "will be reworded / will say so" promises PRD v22 already carries

| Answer | Promise | In v22? |
|---|---|---|
| 1 | "The epic's line will be updated." | Not a PRD change; the epic SV-13430 was not re-read in this pass (a Jira read for the coordinator's ticket sweep). |
| 2 | "S9-N3 will be reworded." | Yes: S9-N3 now falls back as in S9-R6. The toast he named ("Tax changed back to your usual tax.") is referenced as "(toasts S9-R4, S9-R5)", see question 17. |
| 3 | $0 invoice prints like any invoice | Yes: S11-R7 "A $0 invoice prints it like any invoice." |
| 4 | "S12-R4 will say so." | Yes: S12-R4 "The list has invoice rows only; credits lower the totals and show no Ship To." |
| 5 | Search finds the entry | Yes: S12-R1 "The log's search finds the entry by "Ship To" or a word of either address." |
| 6 | VIN change keeps; three merge paths | Yes: S7-R10 names all three merges. |
| 7 | No tax pre-selected or saved, no hint | Yes: S4-N1. |
| 9 | Same organization only | Yes: new S6-N5. |
| 10 | "S6-N1 will say so." | Yes, reworded S6-N1 (own addresses, Counter Sale, no street); missing ZIP/region stays in S6-N2; "at most 5" stays in S6-R7. The same-location match was dropped from the wording, see question 16. |
| 11 | Deleted customer's addresses | Yes: new S10-N4. |
| 13 | No-tax line | Yes: S6-R2 "Kelowna, BC" alone. |
| 14 | Bill To too, every document | Yes: S11-R2 "The Bill To block follows the same rule." |
| 15 | "S2-R1 will be reworded" | Yes: S2-R1 "one joined line ... wraps inside the card; it is never cut off." |

Timing note (fact only): the answers file records the answers as saved 2026-12-07T18:00Z and the PRD page as modified 14:25Z the same day;
the PRD's own version message and change-log row cite the answers, so v22 was written from them.

## Findings

Verdicts: **CONFIRM** (same meaning, nothing to add) · **ADD** (the plan gives a tester-visible detail the PRD does not state; a case cites the plan) ·
**DIVERGE** (the plan says something different from the PRD; a PO question per Rule 144; cases follow a clear PRD and are not held).
TMS ids are the live Ship To cases; "new" keys are drafts in `DRAFTS-2026-12-07.json`.

| # | Plan section / decision | Plan sentence (verbatim) | PRD v22 sentence (verbatim) or "silent" | Verdict | Cases affected | Question |
|---|---|---|---|---|---|---|
| TP-01 | §1 Requirements (lines 74-575) | "The text below is the PRD's, verbatim, without the Design lines" | Lines 76-575 checked by script against PRD v21: every requirement line identical (whitespace/escapes normalised); v22 changes are rows below | CONFIRM | all | - |
| TP-02 | §1 Additions | "`StateSelect` doesn't refresh its region list on a country change in the six existing address forms" | silent (existing windows, out of scope) | CONFIRM (used as a setup route) | 10005656 made runnable | - |
| TP-03 | §1 Additions | "the Customer and Vendor windows apply the Canadian phone mask to countries other than CA/US/NZ/AU" | silent (existing windows) | CONFIRM | none | - |
| TP-04 | §1 Clarifications, Q1; D10 | "A work order created through the Public API starts on the same Ship To and tax as New Work Order." | S8-R9: "A work order created through the Public API takes the same default as New Work Order (S8-R1 to S8-R3)" | CONFIRM | 10005783, 10005784 | - |
| TP-05 | D4 | "invoice frozen tax → `tax_id` (manual) → customer tax if `Exempt` → `ship_to_tax_id` → customer tax → location tax → organization default" | S9-R3: "The document's tax is, in order: a manual tax change on the document, the customer's Exempt tax, the Ship To's tax, the customer's tax, the location's tax." | DIVERGE | 10005708 (precondition added: no organization default tax) | 19 |
| TP-06 | D4 | "A pick or default writes `ship_to_tax_id`, never `tax_id`." | S9-N1: "A document whose tax was changed by hand keeps that tax whatever the Ship To." | CONFIRM | 10005703 | - |
| TP-07 | D19 | "Reversing the invoice returns the document to Open, so the lock lifts on its own ... re-invoicing ... writes a fresh frozen copy" | State by action: "The work order is Open again; the Ship To is changeable again"; S11-R10 | CONFIRM | 10005630, 10005741 | - |
| TP-08 | D19 | "Tax on an invoiced *service* work order stays editable as today." | silent (not Ship To) | CONFIRM | none | - |
| TP-09 | D20 | "`TaxService::isDeletable()` also blocks on `work_order.ship_to_tax_id` of Open documents; a tax held only by a saved address never blocks and resolves as "no tax"." | S9-E1; S4-N2: "A tax deleted in Settings is never listed; an address that held it shows "Default Tax Settings"." | CONFIRM | 10005710, 10005603 | - |
| TP-10 | D21 | "A new document's starting Ship To and a split or reopen copy write no entry, since the document had no earlier Ship To to change from." | S12-R1: "Every Ship To change writes one Work Order Log entry..." (silent on a starting Ship To) | ADD | new ST-S12-12 | - |
| TP-11 | D22 | "the Ship To window applies `phoneNumberFormatByCode()`'s mask only for the countries that helper knows (CA, US, NZ, AU); any other country gets a plain, unmasked phone field" | S3-R11: "Contact Phone is optional and uses the app's phone format for the country." Answer 8 (a): "Canada and the United States use the app's phone format; other countries keep the digits as typed." | DIVERGE (New Zealand, Australia) | 10005580 unaffected; new ST-S3-35 uses Germany | 21 |
| TP-12 | D23 | "Every country in `countryRegion.ts` has a region list (S3-R8) ... No QA scenario for S3-R8 or S3-E1." | S3-R8: "For a country without a list, State/Province is free text and optional." | DIVERGE | 10005574 moved to "Not runnable", held | 22 |
| TP-13 | D23 | "S3-E2 can still meet a customer's main address with no country, copied in through Story 6." | S3-E2 | CONFIRM | 10005595 (stays not runnable) | - |
| TP-14 | D27 | "On develop, New Customer also opens from New Work Order and New Part Sale for Work-orders editors ... so S1-N1's "the window does not open" doesn't hold there; hiding the field gives the outcome the PRD describes." | S1-N1: "Without 'Customers → Create & Edit', the window does not open, as today." Answer 12 (a) | DIVERGE | 10005548 follows the PRD | 20 |
| TP-15 | D29 | "`invoices/legacy/no-charge-work-order.html.twig` gets the same add-only Ship To block as `legacy/invoice.html.twig`." | S11-R7: "...A $0 invoice prints it like any invoice." (silent on the legacy no-charge layout) | ADD | new ST-S11-24; 10005749 released | - |
| TP-16 | D30 | "A Ship To tax ... needs `is_granted(EDIT_WORK_ORDER)` ... grants exactly 'Work orders → Create & Edit'" | Key Decisions, Permissions: "Setting or changing a tax on any Ship To needs 'Work orders → Create & Edit'" | CONFIRM | 10005602, 10005605 | - |
| TP-17 | D17 | "A credit with no origin invoice has no Ship To; prints and syncs as today." | S11-R8: "A credit prints its original invoice's Ship To." (silent on a credit with no invoice) | ADD | new ST-S11-25 | - |
| TP-18 | D6, Phase 3 | "The Public API asset update builds the same command and never sends it (S15-R3)" | S15-R3 | CONFIRM | 10005782 | - |
| TP-19 | D6, Phase 3 | "Both merge paths implement S7-R10." (`MergeCommandHandler`, `VehicleManager::mergeVehicles()` VIN-collision path) | S7-R10: "This holds on all three merges: Merge on the asset page, editing an asset's VIN to one another asset has, and changing the VIN on a work order." | DIVERGE (settled by answer 6 / v22) | 10005674, 10005675 changed; new ST-S7-20, ST-S7-21, ST-S7-22 | 24 (plan update), 25 |
| TP-20 | Phase 3 | "`ChangeCommandHandler::createNewVehicle()` (a VIN change on an asset shared by several customers re-creates the link) carries the pointer onto the new link" | S7-R10: "A VIN change keeps the asset's Ship To." | CONFIRM | 10005679 released | - |
| TP-21 | Phase 1 | "PHP then drops S6-N1 (same location as this customer's own address or book, `AddressMatchKey`)" | S6-N1: "No address of this customer (its main address or any of its saved addresses) and no address of the walk-in Counter Sale customer is ever suggested, nor a main address with no street." | DIVERGE | 10005654 held | 16 |
| TP-22 | Phase 1 | "PHP then drops S6-N1 ... and S6-N2 (no ZIP/Postal, or a State/Province outside its country's list ...)" (no Counter Sale or no-street filter) | S6-N1 (as above) | DIVERGE (settled by answer 10 / v22) | new ST-S6-27, ST-S6-28 | 24 |
| TP-23 | Phase 1 | "drops S6-N1 ... and S6-N2 ... **before** counting to 5 (Product's review note)" | S6-R7: "At most 5 suggestions show..." Answer 10: "At most 5 show." | ADD | new ST-S6-29 | - |
| TP-24 | Phase 1 | "word-start on each of the seven delimiters and not mid-word ("son" doesn't find "Johnson")" | S6-R6 | CONFIRM | 10005640 | - |
| TP-25 | Phase 2 | "`originalShipTo` / `newShipTo` join `WorkOrderHistorySearch::SEARCHED`, because the log's search box covers every value the dialog shows" | S12-R1: "The log's search finds the entry by "Ship To" or a word of either address." | CONFIRM | 10005759 released | - |
| TP-26 | §5 New endpoints | "`tax_change` is ... `"usual"` when it moved and the document no longer has a Ship To tax (S9-R5)" | S9-R4: "When a Ship To change moves the document's tax, a success toast reads "Tax changed to [tax name] ([rate]%)."" S9-R5: "If the change leaves the document with no tax, the toast reads "Tax changed back to your usual tax."" | DIVERGE | 10005713 released and new ST-S9-14 follow answer 2; 10005707, 10005846 follow S9-R4 | 17 |
| TP-27 | Phase 2 | "deposits (payments held on the document) are never read or written, so a tax move changes the total and the balance only (S9-R7)" | S9-R7 | CONFIRM | 10005709 | - |
| TP-28 | Phase 2 | "the handler leaves by one of three paths (a part sale moved to Counter Sale, a document with no asset, a document with an asset); the reset runs once" | S8-R4 | CONFIRM | 10005692-10005695 | - |
| TP-29 | Phase 4 | "`rowColumns()` gains `ship_to` ... (credit rows: origin invoice's)"; tests: "column on invoice and credit rows" | S12-R4: "...The list has invoice rows only; credits lower the totals and show no Ship To." | DIVERGE (settled by answer 4 / v22) | 10005760 released | 24 |
| TP-30 | D15, §5 | "the export keeps today's order" | silent | CONFIRM (no case: nothing new for a tester) | none | - |
| TP-31 | §0 PRD baseline | "PRD version this plan is built on ... Confluence page version **21**" | PRD now v22 (S2-R1, S4-N1, S6-R2, S6-N1, S6-N5, S7-R10, S9-N3, S10-N4, S11-R2, S11-R7, S12-R1, S12-R4) | DIVERGE (documents written at different times) | as per rows | 24 |
| TP-32 | Phase 4 | "a package of invoices (`InvoicesPdfQueryHandler`) takes the `style` block from its first document only" | S11-R3; S11-R7 (silent on printing several invoices together). Answer 3: "The "package of several invoices" is the batch invoice (S11-R6)" | ADD | new ST-S11-26 | - |
| TP-33 | Phase 4 | "The snapshot blob gains the Ship To ... a document rendered from its snapshot prints the same Ship To as the live one" | S11-R10 | CONFIRM (no manual case: a tester cannot tell a snapshot render from a live one) | none | - |
| TP-34 | Phase 4 | "Build `shipAddress` from the invoice's frozen copy ... null for "This customer" (S13-N1)"; "refund-receipt builders unchanged" | S13-R1, S13-R2, S13-N1 | CONFIRM | 10005761-10005770 | - |
| TP-35 | Phase 4 | "`InvoiceCreatedPayloadBuilder.php` No change" | S14-R1 | CONFIRM | 10005773-10005776 | - |
| TP-36 | Phase 4 | "Additive read-only `shipTo` (S15-R1)" | S15-R1 | CONFIRM | 10005779 (not runnable) | - |
| TP-37 | Phase 5, D26 | "S3-R12 for all six consumers ... S3-R5's CA/US pinning is an opt-in prop" | S3-R5, S3-R12 | CONFIRM | 10005568, 10005791-10005796 | - |
| TP-38 | Phase 5 | "Watch the masked phone, `formatHTML()` notes and `CurrencyInput` reformatting — they must not make a fresh window dirty." | S1-R11: "...closes ... at once when nothing changed" | ADD | 10005542, 10005546 changed | - |
| TP-39 | D11 | "`VehicleDialog` unchanged." | Out of scope: "Every other window keeps today's behavior" | CONFIRM | 10005797 | - |
| TP-40 | Phase 6 | "In held mode the window checks S3-N3 itself against the customer's saved and held addresses" | S3-N3: "...match another saved address of this customer..." | ADD | new ST-S3-33 | - |
| TP-41 | Phase 6 | "The own-address check (S3-R17) compares with the customer's saved address, or in New Customer with the address typed in that window so far." | S3-R17 | ADD | new ST-S3-34 | - |
| TP-42 | Phase 6 | "Country default (S3-R19): the customer's `country_code` ... else the current location's `country_code`" | S3-R19 | CONFIRM | 10005569-10005571, 10005878 | - |
| TP-43 | Phase 6 | "On open, a State/Province outside the country's list is cleared and required again (S3-E1)" | S3-E1, S3-E2 | CONFIRM | 10005594, 10005595 (not runnable) | - |
| TP-44 | Phase 6 | "The suggestion is requested only when the user can edit taxes ... so a disabled field is never pre-filled" | S4-N1 | CONFIRM | 10005606 released; new ST-S4-11 | - |
| TP-45 | Phase 6 | "the "This customer" row and "Add Address" stay" | S5-R11: "...typing narrows the saved addresses by name, street or city." | ADD | 10005619 changed | - |
| TP-46 | Phase 6 | "Google suggestions (S3-R13): ... on Address 1, plus Name in Edit Address only" | S3-R13 | CONFIRM | 10005589-10005591 | - |
| TP-47 | Phase 7 | ""Ship To" field after "Bill Invoices To", before `CustomerSalesRepFields` — or directly before the sales-rep fields when Bill To's field is hidden (no AP/AR permission, New Customer)" | S1-R1; Bill To PRD v24 S2-N1: "Without 'View and Manage AP/AR Data', the field is hidden" | ADD (and our own cases corrected) | new ST-S1-27; 10005526, 10005527, 10005806, 10005807, 10005869 changed | - |
| TP-48 | Phase 7 | ""Add Address" opens the window in card mode with "Save to this customer's Ship To addresses" only for users with 'Customers → Create & Edit' on a customer that isn't Counter Sale" | S5-N4, S5-N5 | CONFIRM | 10005627, 10005628 | - |
| TP-49 | Phase 7 | "The M2 sentence is a computed in the dialog following PRD §8" | M2 | CONFIRM | 10005714-10005716 | - |
| TP-50 | Phase 7 | "Phone-width browser-walk ... 390×844" | Form factor lines | CONFIRM | 10005593, 10005634, 10005829 | - |
| TP-51 | Phase 8 | "`presentFields()` drops it when empty" | S11-R9 | CONFIRM | 10005742, 10005743 | - |
| TP-52 | Phase 3 | "skips any the user can't edit ... plus location access (S10-N1)" | S10-N1, S10-N2 | CONFIRM | 10005723, 10005724 | - |
| TP-53 | §8 Rollback | "Behavior during a rollback window ... acceptable for a short window" | silent | CONFIRM (no manual case: release operations) | none | - |
| TP-54 | §9 Security | "every new read and write is organization-scoped" | S6-N5 | CONFIRM | 10005659 released | - |
| TP-55 | §9 Performance | "a Ship To change counts as an update" (for "most recently updated") | S4-R2 | CONFIRM | 10005598 | - |
| TP-56 | D7 | "The stored State/Province is the full name ... QuickBooks `ShipAddr` sends the stored value" | S13-R1 "State/Province by full name"; S12-R4 | CONFIRM | 10005761, 10005756 | - |
| TP-57 | D14, Phase 4 | "Ship To renders the four-block banner"; "Bill To left the two credit templates ... unchanged, so on those the Ship To block is added to today's address row" | S11-R5, S11-R8 | CONFIRM | 10005729, 10005732, 10005738-10005740 | - |
| TP-58 | D28 | "every reader treats a pointer that matches no saved address as a one-off (S5-E1)" | S5-E1, S10-R7 | CONFIRM | 10005721 | - |
| TP-59 | §10 Traceability | "Every one of the 179 PRD requirement IDs appears below" | v22 has 181 (S6-N5, S10-N4 added) | DIVERGE (part of TP-31) | - | 24 |
| TP-60 | §7 Manual testing checklist | "A shop that never sets a Ship To: ... match develop" | Goals; S11-N1 | CONFIRM | 10005785, 10005786 | - |
| TP-61 | §5 change endpoint | "the tax permission applies only when `tax_id` changes, so a Customers-only user can still edit an address that carries a tax" | S4-N1: "...Taxes is disabled: no tax is pre-selected (S4-R2), the S4-R3 hint does not show, and no tax is saved." (silent on an address that already has a tax) | DIVERGE (unclear) | new ST-S4-12 held | 23 |
| TP-62 | Phase 1 | "out-of-list State/Province refused (S3-E1), ... a State/Province sent as a short code is stored as the full name" | Story 3 Error Handling | CONFIRM (server only) | 10005596 (not runnable) | - |

**Counts:** 62 rows. CONFIRM 40 · ADD 10 (TP-10, 15, 17, 23, 32, 38, 40, 41, 45, 47) · DIVERGE 12 (TP-05, 11, 12, 14, 19, 21, 22, 26, 29, 31, 59, 61).
TP-59 is folded into TP-31 on the sheet, so the sheet has 21 rows (10 ADD + 11 DIVERGE).

**Rule 144 list (every plan-vs-PRD difference and the question it became):** TP-05 → 19 · TP-11 → 21 · TP-12 → 22 · TP-14 → 20 · TP-19 → 24 (substance answered in answer 6) and 25 ·
TP-21 → 16 · TP-22 → 24 (substance answered in answer 10) · TP-26 → 17 · TP-29 → 24 (substance answered in answer 4) · TP-31/TP-59 → 24 · TP-61 → 23.

## Reading coverage (Rule 119)
- Tech plan, 1,417 lines / 166,000 bytes: lines 1-75 and 576-1417 read in full in chunks; lines 76-575 (§1, the PRD's text "verbatim") compared line by line
  by script against PRD v21 (every non-heading line identical after whitespace/escape normalisation; the 18 heading/table lines that differ were read) — 100%.
- PRD v22: all 701 lines of the saved copy read in full; the v21→v22 diff (39 lines) read in full.
- Chris's answers file (all 29 lines) and the 15 questions as sent (all 15 records) read in full.
- Bill To PRD v24: Story 2 and Story 3 requirement lines read (for TP-47 only).
