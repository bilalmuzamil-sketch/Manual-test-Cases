# PO and Receiving — "must not change" set (Rule 96)

Feature squad: **PO and Receiving** · Feature: **Fast, Flexible Purchase Orders and Receiving** · Epic **SV-13714** · PRD Confluence 943128585 **v146**
Baseline: `V1-BASELINE.md` (develop @ `9bacf397`, production parity not verified). Built 21 Dec 2026.

**How to read this table**
- **Why** is either a PRD "as today" sentence (with its requirement id), or **SILENCE**: the PRD does not mention the behaviour, so by Rule 96 it must not change.
- **Verdicts**:
  - **CASE** means a dedicated "must not change" case goes in the suite's regression section.
  - **COVERED-BY-NEW** means the PRD restates the behaviour inside a story whose new cases will exercise it. No separate regression case; the story is named.
  - **PO-QUESTION** means a risky silence or a code-vs-PRD conflict. The case is **held** until Ammar Mughamis answers. The question is written in plain words, for the claude.ai question page.
- Code is evidence of what develop does, **never** the expected result (Rules 57 / 96).

Method: INVARIANTS = today's behaviour (`V1-BASELINE.md`) − everything the PRD's "Changes from today" section and stories change, remove or replace. 333 "as today" sentences in the PRD were extracted and each was traced to a row below or to a COVERED-BY-NEW story.

| ID | Behaviour in plain words | Why it must not change | Evidence (code / existing case) | Risk | Verdict |
|---|---|---|---|---|---|
| INV-01 | The Parts menu still calls the catalog "Part Library". | S1-R1: "The Parts navigation keeps the parts catalog label 'Part Library', as today." | `PartsLeftMenuNav.vue:70-84` | Low | CASE |
| INV-02 | Inventory's Under-supplied filter works exactly as before. | S1-R1: "Inventory's Under-supplied filter is unchanged." | Code not opened (see V1-BASELINE "Not found" 1) | Medium | CASE |
| INV-03 | Part History is unchanged, and a receipt still records "Received" there. | S1-R1 / S15-R11: "Part History stays as today."; S6-R15: "Part History records Received, as today." | `routes.ts:851-858` | Medium | CASE |
| INV-04 | After ordering, the work-order part shows Awaiting. The PO shows Ordered, then Partial Delivery, then Fulfilled once every line is received. | S1-R1: "…keeps that label on the work order, and its PO shows Ordered or Partial Delivery, as today."; S5-R12 "…the PO then shows Fulfilled, as today's PO status does once every line is received." | `Order.php:906-927`; `OrderStatus.php:11-13`; C1330, C2180 | High | CASE |
| INV-05 | The Require Picking Inventory Parts setting still decides whether inventory parts need a Pick step. | S1-R50: "Follow the client's existing Require Picking Inventory Parts setting, as today." | `WorkOrderSettings.vue:146-205` | Medium | CASE |
| INV-06 | A work order's PO number is the work-order number: type letter, shop number, dash, sequence. | S3-R2: "By default its PO number is the work-order number, in today's format…" | `RequestPartFromVendorSubscriber.php:165-206`; `OrderNumber.php` | High | CASE |
| INV-07 | If a job's PO is deleted and the job orders again, the new PO gets the same number. | S3-R5: "…the new PO takes the same number, as today." | `RequestPartFromVendorSubscriber.php:165-206` (looks up by work-order number) | Medium | CASE |
| INV-08 | Existing PO numbers never change: not at release, not when the numbering setting changes. | S3-R12: "Changing the setting never renumbers an existing assigned PO."; S3-R2 "Keep existing assigned references intact." | `OrderNumber.php` (stored value) | High | CASE |
| INV-09 | Inventory POs keep their per-location number series. | SILENCE (S3-R12 only says "the location's number as today's PO numbers show it") | `RedisPurchaseOrderNumberGenerator.php` | Medium | CASE |
| INV-10 | Download and Print of the vendor copy need Part Library and Inventory › View. Email needs › Create & Edit. The copy shows costs and total. | S3-R7: "Download, Send Email and Print keep today's permissions…"; "The copy shows each line's cost and the order total, as today"; S16-R5 | PDF / send-email endpoint rights; `OrderItems.vue:562`; C43595, C43596 | High | CASE |
| INV-11 | New PO opens the New Purchase Order window. Save & Close with a vendor and a part saves a placed PO. | S3-R13: "New PO opens today's New Purchase Order modal."; S3-R14 | `AddOrderDialog.vue:11, 291-342`; C121–C124 | Medium | COVERED-BY-NEW (Story 3) |
| INV-12 | Emailing, printing, downloading or opening a PO does not change whether it is placed. | S4-N1 | `OrderItems.vue` (print/email do not change status) | Low | COVERED-BY-NEW (Story 4) |
| INV-13 | On the work order, each Auth To Order part still has a blue Order button. A part with no vendor can still be ordered. | S4-R15: "…has a blue Order button in its row, as today. A part with no vendor can be ordered, as today…"; v0.82 scope review: "Screens outside the feature stay as today" | `PartRequestActionButton.vue:61-67`; C2180, C29338, C29439 | High | CASE |
| INV-14 | Order and Receive on the work order still need Work orders › Order parts (Part sales › Create & Edit on a part sale). | S16-R1: "Receiving a work-order or part-sale line also works with Work orders › Order parts … as today"; SILENCE on Order itself | `PartRequestActionButton.vue:61-87` | High | CASE |
| INV-15 | Order works only on authorised lines. Otherwise: "This action can only be performed on the authorized lines." | SILENCE | `PartRequestStatusActionValidator.php:95-111` | Medium | CASE |
| INV-16 | Turning on Order Parts in a role also turns on See Financial Data. | SILENCE | `PermissionEditor.vue:136` (SV-8176) | Low | CASE |
| INV-17 | Deleting a work order with nothing received deletes it and its PO. A work order with received, unreturned parts can't be deleted, with today's message. | S5-R7: "Deleting a work order works as today: the work order and its PO are deleted, whether or not its parts are on order." | `WorkOrderDeletionService.php:103-115`; `WorkOrderDeletionValidator.php:122-126`; C2184 | High | CASE |
| INV-18 | Deleting a work order whose received parts were all returned leaves its PO behind with no work order (today the PO is "visible but cannot be accessed"). | S5-R7 says the PO is deleted; develop deletes only Ordered POs → **code vs PRD** | `WorkOrderDeletionService.php:108`; C2183 | High | PO-QUESTION — "Today, if a work order's received parts are all returned and then the work order is deleted, its purchase order stays on the list but can't be opened. The PRD says deleting a work order deletes its PO 'whether or not its parts are on order'. After release, should that purchase order (with its returned lines and vendor invoices) be deleted, stay listed and openable, or stay as it is today?" |
| INV-19 | Deleting a work-order line with ordered parts removes its PO line, and the PO too if nothing is left. It needs only the right to edit the work order. A confirmation shows first. | S5-R20: "Its PO line is removed, and the PO too if nothing else is left on it, as today."; S5-R21; S5-R1 | `Order.php:289-299` | High | CASE |
| INV-20 | A PO line with anything received still can't be removed (Remove is not offered on it). | SILENCE on removal (S5-R23 adds Cancel for the unreceived rest) | `Order.php:289-299`; `OrderItems.vue:420-424`; C715530 | Medium | CASE |
| INV-21 | On an invoiced, paid or closed job, part quantities can't be changed, with today's message. | S5-R6 | `PartRequestStatusActionValidator.php:72-73` | High | CASE |
| INV-22 | Returns are unchanged: the Returns tab, Create Return and Create Credit pages and their fields. | S5-R11: "use the existing Returns flow"; S7-R8: "Create Return … opens today's Create Return page, with the same layout and fields"; "Starting from Returns works as today." | C2183, C2554–C2556 | High | CASE |
| INV-23 | The receive page keeps its title "Purchase Order [number]", the Purchase Order Details card and Change Vendor. | S6-R25; S6-R37: "Staff can change Vendor, as on today's PO receive page." | `PurchaseOrderReceiveBlock.vue` | Medium | COVERED-BY-NEW (Story 6) |
| INV-24 | Receiving against a PO starts from the PO's cost. | S6-R50: "Receiving against a PO keeps the PO's cost, as today" | `useReceiveView.ts`; C44584 | Medium | COVERED-BY-NEW (Story 6 / 9) |
| INV-25 | Quick Receive needs vendor, invoice number, MM/DD/YYYY date, a line with part number, description, quantity above 0 and destination. Job lines need a Sell Price. | S6-R46 "…as today." | C44584 (today's receive rules) | Medium | COVERED-BY-NEW (Story 6) |
| INV-26 | Vendor tax fills from the vendor's tax rate and can still be edited. | S6-R28 | C44584 | Medium | COVERED-BY-NEW (Story 6) |
| INV-27 | Inventory lines show no Sell price on Receive. | S6-R29: "Inventory lines show no Sell, as today." | `PurchaseOrderReceiveBlock.vue` | Low | COVERED-BY-NEW (Story 6) |
| INV-28 | Core and environmental-fee rows follow their part. Status shows read-only as "OK · returned" or "Not OK · charged". OK / Not OK is chosen on the work order. | S6-R32 | C29313, C29359, C53493 | High | CASE |
| INV-29 | Each vendor invoice has one Due date, from invoice date plus vendor terms. Read-only on the vendor invoice page, recalculated when date or vendor changes. | S6-R33 (three "as today" sentences) | `AcceptDeliveryCommandHandler.php:186, 326-339` | High | CASE |
| INV-30 | Who can pick the vendor for a Vendor Missing line depends on the page Receive was opened from. | S6-R2 "follows today's permissions…" | C44585, C29341 | Medium | COVERED-BY-NEW (Story 6) |
| INV-31 | Inventory parts received go to the part's default bin, or General Storage for a new part, once per receipt. | S6-R4 "existing PO-to-inventory bin allocation" | C22225–C22229 | Medium | CASE |
| INV-32 | Part-number search ignores spaces, hyphens, dots, asterisks and letter case. | S6-R5: "…as today's search does" — but run log OQ-21 (still open) records search failures on asterisks and spaces | Front-end rule not located | Medium | PO-QUESTION — "The PRD says finding a part on Receive 'ignores spaces, hyphens, dots and asterisks … as today's search does'. Our product records show today's part search failing on asterisks and spaces. Which search is 'today's search' here, and should a tester expect OF51, of-51, OF.51 and OF*51 all to find the same part on Receive and in PO search?" |
| INV-33 | A part that was retired or renamed after ordering can still be received. | S6-R7 | — | Medium | CASE |
| INV-34 | Packaged inventory lines (Package, N items per package) order and receive as before. | S6-R36: "…works as today." | C1852, C1879, C2460 | Medium | CASE |
| INV-35 | Decimal quantities (for example 1.3) can be ordered, received and seen on the vendor invoice. | SILENCE | C2446–C2449 | Medium | CASE |
| INV-36 | PO and receipt dates follow the shop's time zone, whatever the user's computer time zone. | SILENCE | C2465–C2467, C1340 | Medium | CASE |
| INV-37 | A cost of 1,000 or more keeps its comma grouping after leaving the field. | SILENCE | C30617 | Low | CASE |
| INV-38 | A work-order PO line with a $0.00 sell price can still be received. | SILENCE for Receive Parts (S6-R46 needs "a Sell Price" on Quick Receive job lines; a $0.00 price is a price) | C39446 | Medium | CASE |
| INV-39 | A receipt dated in a closed accounting period is refused. | S13-R32 restates it for Fiscal Period Closure | `AcceptDeliveryCommandHandler.php:157-165` | High | COVERED-BY-NEW (Story 13) |
| INV-40 | Receive later stays behind the Work orders › Receive later right and only appears where receiving is required. | S16-R14; S8-R4 | `PartRequestActionButton.vue:247-330`; C44592, C44593, C53573, C53574 | High | CASE |
| INV-41 | With Require Receiving Parts Before Completion on, an outstanding receipt blocks work-order completion, review and invoicing (work orders only). | S8-R4; S8-R17 "applies only to work orders" | `WorkOrderSettings.vue`; C29303, C29307–C29311 | High | CASE |
| INV-42 | On a part sale, Create Invoice is allowed with a receipt still outstanding once the sale is Complete. | S8-R17: "As today, an outstanding vendor receipt doesn't stop staff from creating the customer invoice…" | — | Medium | CASE |
| INV-43 | Receiving at a new cost reprices the line to keep its margin. A price typed before the first cost is kept. The notice says "…to keep the margin." | S9-R1, S9-R2, §8 (S9-R1 row) say this is today "until Tiered Pricing is released" → **code vs PRD**: develop already runs Tiered Pricing | `ReceiptRepricingPolicy.php`; `PurchaseOrderReceiptPricer.php:20-60`; `MultiVendorReceiveModel.ts:120-121`; C55676, C10000613 | High | PO-QUESTION — "The PRD describes 'today' as: a new cost keeps the line's margin, a price typed before the part had a cost is kept at first cost, and the notice reads 'Updating the cost also updates the sell price to keep the margin.' The current development code already behaves the Tiered Pricing way: the first cost reprices by tier even over a typed price, and the notice reads 'Updating the cost also updates the sell price.' Will Tiered Pricing reach production before or with this feature? Which behaviour and which notice should testers expect at release?" |
| INV-44 | Manual price reprices. Fixed Sell Price keeps its price. Fixed Line Total: part reprices, total unchanged. Fixed Labor: total changes. | S9-R20 (four "as today") | `ReceiptRepricingPolicy.php` | High | COVERED-BY-NEW (Story 9; held with INV-43) |
| INV-45 | On an invoiced or paid service work order a filled cost can't change. The message is "The cost of part [part number] can't be changed because its work order is invoiced or paid. Reload the page and try again." | S9-R30; §8 "Today's message, unchanged." | `SpecialPartsGetsReceived.php:1425-1436`; C10000614 | High | CASE |
| INV-46 | A line received at several costs adds each receipt at its own cost. The selling price follows the latest receipt. | S9-R33 | `ReceiptRepricingPolicy.php` | Medium | COVERED-BY-NEW (Story 9) |
| INV-47 | Inventory receipt: blank cost goes into Avg Cost at $0.00, the PO line takes the received cost, and Avg Cost is the weighted average at the location. | S9-R32 (three "as today") | `PartModifier.php:83-151`; C22229 | High | CASE |
| INV-48 | Editing a received inventory line's quantity or cost on the vendor invoice re-averages the part's Avg Cost. | SILENCE (S13-R61 keeps the job's quantity; run log IT-31 "What do corrections … do to average cost?" still open) | `DeliveryItemModifier.php:788` | High | PO-QUESTION — "Today, when someone edits a received inventory part's quantity or cost on an unpaid vendor invoice, ShopView recalculates that part's Average Cost straight away. The PRD changes what happens to work-order parts after such an edit, but says nothing about Average Cost for inventory. After release, should an unpaid-invoice edit, a paid-invoice correction (linked credit or additional invoice) and a deleted vendor invoice each recalculate Average Cost as today? What should happen when some of those units were already sold or used?" |
| INV-49 | Vendor invoices saved before release export as before and are never merged, even when several share one number. | S9-R25 | `VendorBillCreateSyncService.php` | High | CASE |
| INV-50 | A partly paid vendor invoice counts as paid for edit rules. | S9-R18 | `Delivery.vue:585-586` | Medium | COVERED-BY-NEW (Story 9 / 13) |
| INV-51 | Staff without See Financial Data can still receive. They receive at the PO's cost, and money fields are removed, not masked. | S9-R1: "Staff without See Financial Data receive at the PO's cost, as today"; S16-E2 "money stays hidden … as today" | `DeliveryItemEditDialog.vue`; C44587 | High | CASE |
| INV-52 | The Vendors page and New Vendor are unchanged. | S10-R25: "…today's Vendors page, which is unchanged." | C2559, C2560 | Medium | CASE |
| INV-53 | Until a Freight item is set, the Freight line exports as the client's existing Fee Item. | S11-R22 | `Bookkeeping.php:44` (fee mapping) | Medium | COVERED-BY-NEW (Story 11) |
| INV-54 | Waiting On Parts keeps its name. It shows "N Parts Waiting" / "1 Part Waiting" or "—", is a link only for staff who can receive, is hidden by default in the Work Orders list and shown in Tech View, and has no phone column. | S12-R9 (five "as today"); v0.82 scope review | `workOrderColumns.ts:9-15, 51-58, 349-356`; `WorkOrderTableRow.vue:330-348`; `techViewColumns.ts:28-40`; C29303 | High | CASE |
| INV-55 | Receive, New PO and Quick Receive offer only open jobs as destinations. | S13-R9 | — | Medium | COVERED-BY-NEW (Story 13) |
| INV-56 | The Vendor Invoices list keeps its Work Order column and its other columns (Invoice number, Order number, Vendor name, Date received, Invoice date, Due date, Total Cost, Note). | S13-R15: "The list keeps today's Work Order column."; latest change-log entry "The Work Order column stays." (an older entry saying "no Work Order column" is superseded) | `Deliveries.vue:64-79, 186-262` | Medium | CASE |
| INV-57 | The Vendor Bill Export needs Reports access and has one row per vendor invoice line with its PO. | S13-R15 | `VendorBillExportController.php:17-19` | High | CASE |
| INV-58 | A line's core can't be changed after receipt. | S13-R16 | — | Medium | CASE |
| INV-59 | Invoice number, date and description edit in place. The due date follows the invoice date. | S13-R16 | `Delivery.vue:25-60` | Medium | COVERED-BY-NEW (Story 13) |
| INV-60 | On an unpaid vendor invoice, the invoice and its credit are settled with a $0.00 vendor payment, which closes both in QuickBooks too. | S13-R16 | — | High | CASE |
| INV-61 | Paid / closed-period tooltips are exactly "A delivery has already been paid. Delete payment before editing." and "This transaction is in a closed accounting period." | S13-R16 "with today's reasons as tooltips" | `Delivery.vue:585-586`; `useTransactionRestrictions.ts:28-29` | High | CASE |
| INV-62 | Received By shows N/A when no receiver is recorded. | S13-R58 | `Deliveries.vue:186-262` | Low | CASE |
| INV-63 | Reports other than A/P Aging and A/P Unpaid Invoices keep their layouts. The Vendor Bill Export lists held vendor invoices. | §2 "Reports keep today's layouts" (+ S13-R31 exception) | Report pages | Medium | CASE |
| INV-64 | Vendor credits stay open on Returns › Credits until applied to a vendor payment. | S13-R16 "…as today." | C2554 | Medium | CASE |
| INV-65 | A part number can't be edited once any of the line is received, or once filled and the job is invoiced or paid. | S14-R1 | C29366 | High | CASE |
| INV-66 | Inventory PO lines keep today's part-number editing. Anyone who can receive edits it. A closed Internal / No Charge work order is read-only. The description follows today's locks. | S14-R1 (five "as today") | C29363–C29368 | Medium | CASE |
| INV-67 | A second inventory part with the same number at the same location is blocked: "33234 already exists at this location." An inactive match shows today's inactive message. | S14-N3 | — | Medium | CASE |
| INV-68 | The Purchase Orders list keeps its columns. | S15-R2: "It keeps today's columns." | `Orders.vue:446-520`; C118 (label "Total Price" vs develop "Total cost") | Medium | CASE |
| INV-69 | One row per PO. The Vendor column shows the first vendor plus "+N", with all vendors in a tooltip. | S15-R20 (two "as today") | `Orders.vue:186-241` | Medium | CASE |
| INV-70 | A PO stays on the Purchase Orders list until it is fully received. | S15-R28 | `DbalOrderListQueryRepository.php:156-157` | High | CASE |
| INV-71 | Each Purchase Orders row has a Receive button (not on a fully received PO). | S15-R29 | `Orders.vue:273-298`; C120, C29369 | High | CASE |
| INV-72 | Only staff with Vendor and order management › Create & Edit can tick POs. | S15-R26: "As today, only staff with Vendor and order management › Create & Edit can tick POs." | `Orders.vue:564-566`; C29344 | Medium | CASE |
| INV-73 | Who sees Receive on the Purchase Orders list and PO detail. | S6-R2 (VOM › Create & Edit from the list) vs S16-R20 (Order parts is enough for job lines "whichever page Receive was opened from") vs C29371 ("requires the Order Parts permission") → **sources disagree** | `Orders.vue:273-298` (develop checks VOM edit) | Medium | PO-QUESTION — "Who should see the Receive button on the Purchase Orders list and on PO detail? An existing test says it needs Work orders › Order parts. The PRD says receiving from the Purchase Orders list needs Vendor and order management › Create & Edit, but also that a work-order line can be received with Work orders › Order parts 'whichever page Receive was opened from'. For a user with Order parts but not Vendor and order management, should Receive show on those pages?" |
| INV-74 | The Purchase Orders list is newest first, shows only the current location's POs, and its search keeps matching PO number, status, date, ordered-by, total, note and vendor. | SILENCE (S6-R5 adds part number) | `DbalOrderListQueryRepository.php:48-66, 165, 173` | Medium | CASE |
| INV-75 | Audit Logs other than the new Purchase Orders one are unchanged. | S15-R23: "Other Audit Logs are unchanged." | — | Low | CASE |
| INV-76 | Receiving inventory lines or adding to an inventory PO needs Vendor and order management › Create & Edit. Money stays hidden without See Financial Data. | S16-E2 | `Orders.vue:118-121`; C44587 | High | CASE |
| INV-77 | Which permission removes a PO line (and, after release, deletes a whole PO). | S16-R2: "…Vendor and order management › Delete, as today." The server checks a "Part Library and Inventory delete" atom that several permissions grant; the screen checks VOM › Delete → **cannot be settled from the PRD** | `OrderItems.vue:420-424`; `DeleteController.php:21`; `IntentionalAtomChanges.php:1360-1385` | High | PO-QUESTION — "The PRD says removing a PO line and the new Delete PO both use 'Vendor and order management › Delete, as today'. In the product today, the screen checks that permission, but the server checks a Part Library and Inventory delete right that several roles get in other ways. Should a user who has Part Library and Inventory › Delete but not Vendor and order management › Delete be able to remove a PO line or delete a PO after release?" |
| INV-78 | A vendor invoice with no hold posts to QuickBooks / Accounting Hub automatically when it is saved. | S18-R1: "A vendor invoice with no hold posts automatically, as today." | `AcceptDeliveryCommandHandler.php:219-224` | High | CASE |
| INV-79 | If the QuickBooks export fails, the receipt stays saved and appears in QB Unexported. | S17-R4 restates it (with Retry) | `VendorBillCreateSyncService.php:52-217`; `ReportLeftMenuNav.vue:333-340` | High | COVERED-BY-NEW (Story 17) |
| INV-80 | If sending a vendor invoice to Accounting Hub fails, the receipt is still saved and staff can see it failed. | SILENCE (no PRD line on an Accounting Hub delivery failure; Rule 147 check 7) | `AcceptDeliveryCommandHandler.php:224` (outbox write); delivery path not traced | High | PO-QUESTION — "If ShopView can't send a vendor invoice to Accounting Hub (for example Accounting Hub is down), what should staff see? Is the receipt still saved? Where does the failed invoice show (like QuickBooks' QB Unexported list), and who can send it again? The PRD covers a QuickBooks failure but not an Accounting Hub one." |
| INV-81 | With bookkeeping turned off, nothing is sent to QuickBooks. | SILENCE | `VendorBillCreateSyncService.php` (skip when disabled) | Low | CASE |
| INV-82 | A QuickBooks document number already in use is shown as a failure, not a crash, and the receipt stays saved. | S17-R1 (QB Unexported reason "reference already in use") | `VendorBillCreateSyncService.php:200-207` | Medium | COVERED-BY-NEW (Story 17) |
| INV-83 | A PO still missing a vendor (bought before release) is not sent to QuickBooks or the Vendor Bill Export. | SILENCE for POs open on release day | C29340, C29343 | Medium | CASE |
| INV-84 | The Open API keeps creating placed POs. Vendor invoices keep `purchase_order_id` / `purchase_order_number`. | S19-R2 (two "as today") | `api/src/OpenApi/PurchaseOrder/UI/HTTP/*` | High | CASE (API section, Rule 4; AUTOMATION: HOLD for manual testers) |
| INV-85 | Global search still finds a PO by its number, part numbers, vendor, part names and ordered-by name. | SILENCE on ordered-by and part names (S15-R1 adds work-order number) | `EntityFieldProfiles.php:315-321` | Medium | CASE |
| INV-86 | Global search still finds a vendor invoice by its number. | S13-R15 (adds linked POs) | — | Low | COVERED-BY-NEW (Story 13) |
| INV-87 | Receiving more than ordered still raises the PO's quantity and total once confirmed. | SILENCE on the PO total (S6-R9 adds a confirmation) | `receiveRequestedParts`; C44584 ("the purchase order absorbs it") | Medium | CASE |
| INV-88 | The Purchase Orders and Vendor Invoices lists show only the current location's records. | SILENCE | `DbalOrderListQueryRepository.php:165`; `ListingQueryHandler.php` | Medium | CASE |
| INV-89 | Settings › Work Orders keeps its three Parts switches with their names and descriptions. | S3-R12: "…below today's three Parts switches." | `WorkOrderSettings.vue:146-205` | Low | CASE |
| INV-90 | A part with no part number creates no inventory item and no Part History. | SILENCE | C29335 | Medium | CASE |

## Tally

| Verdict | Count |
|---|---|
| CASE | 65 |
| COVERED-BY-NEW | 18 |
| PO-QUESTION | 7 |
| **Total** | **90** |

The tally above was counted by script from this table. Re-count it after any edit.

## The 8 highest-risk silences and conflicts for the PO question page

Seven come from the table above (every row with PO-QUESTION). The eighth (item 7) is a high-risk silence in a **changed** flow, found by the REROUTED / LOST check (Skill 17 §6.0). It is listed here because a tester following the PRD alone would not know what to expect.

1. **INV-43 — Tiered Pricing already in the code.** Will Tiered Pricing ship before or with this feature? Which repricing rule and which notice wording should testers expect? (High: every repriced line on every work order.)
2. **INV-48 — Average Cost after a vendor invoice edit, correction or deletion.** Today an edit re-averages at once. The PRD is silent for inventory. (High: inventory value and margin numbers, Rule 116.)
3. **INV-80 — Accounting Hub send failure.** Is the receipt saved, where does the failure show, and who retries it? (High: silent money loss, Rule 147 check 7.)
4. **INV-77 — Which permission removes a PO line or deletes a PO.** The screen and server checks differ today. (High: destructive right.)
5. **INV-18 — Deleting a work order after its parts were returned.** Today the PO is left behind and can't be opened. The PRD says the PO is deleted. (High: orphaned money record.)
6. **INV-73 — Receive button on the PO list for staff with only Work orders › Order parts.** An existing case, the PRD and develop disagree. (Medium-high: permission matrix.)
7. **Delivery status prompt today is inventory-only** (REROUTED). The PRD's "Changes from today" says "Today a short receipt asks for the Delivery status, and Fulfilled writes the shortfall off and closes the PO". In develop only an **inventory** PO asks. A work-order PO received short simply stays Partial Delivery. Question: "On a work-order or part-sale PO received short, today nothing is asked and the PO stays Partial Delivery. After release, does Receive Parts still ask nothing for those POs, with the rest cancelled only through Cancel?" (Medium-high: an unasked question could close POs that should stay open.)
8. **INV-32 — part-number search normalisation.** Which search is "today's search" on Receive? Should OF*51 match? (Medium: known search failures in our product records.)

## REROUTED / LOST check on the changed rows (Skill 17 §6.0)

| Today's capability | PRD change | Rerouted or lost | Note |
|---|---|---|---|
| Accept Delivery page and the work-order receive dialog | Retired; Receive Parts is one modal everywhere (S6-R25, S13-R51) | REROUTED | Every entry point opens Receive Parts. |
| Delivery status "Receive as order fulfilled" (writes the shortfall off) | Replaced by Cancel (S5-R5, S5-R6) | REROUTED | The shortfall is cancelled with Cancel on Receive Parts or PO detail. |
| Bulk receive page "Back to Purchase Orders" arrow | Breadcrumbs (S15-R27) | REROUTED | — |
| Receive selected with 2+ ticked POs | Shows from 1 ticked PO (S15-R26) | REROUTED (widened) | — |
| One vendor invoice per PO on the bulk page | One vendor invoice per vendor + invoice number across POs (S13-R1) | REROUTED | Pre-release invoices stay separate (S9-R25, INV-49). |
| Edit Item per line on the vendor invoice page | One Edit Vendor Invoice button (S13-R16) | REROUTED | Every field of today's panel stays editable in place. |
| Changing the vendor of any unpaid vendor invoice | Not allowed when paid or in a closed period | REROUTED for unpaid; **removed** for paid / closed-period invoices | Correcting the vendor on a paid invoice is now a credit + new invoice. No PO task needed: the PRD states it on purpose. |
| Fully received PO redirect to its vendor invoice | Final receipt opens Vendor Invoices searched by PO number (S6-R10, S15-N1) | REROUTED | — |
| Moving a split line's ordered parts to the new work order's PO | Stays on the original PO (S7-R18) | REROUTED | The new job lists that PO among its POs. |
| Work-order PO line edits (Add Order Item hidden) | Add Part creates a Draft line (S2-R4/R29) | REROUTED | — |
| Inventory "Receive" without a vendor | Receive disabled on an inventory PO with no vendor (S6-R15) | **Removed** | Deliberate; staff assign the vendor first. |

No capability is LOST without a stated route, so no PO task-ticket candidate is raised from this check.
