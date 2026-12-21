# PO and Receiving — today's behaviour (V1 baseline)

Feature squad: **PO and Receiving** · Feature: **Fast, Flexible Purchase Orders and Receiving** · Epic **SV-13714**
Built 21 Dec 2026 for Rule 96 / Skill 17 (V2 / upgrade project, QA lead's ruling).

## Provenance (read this first)

| Item | Value |
|---|---|
| Product repository | `/home/user/shopview` (Vue 3 + Quasar app in `app/src`, Symfony PHP API in `api/src`) |
| Branch / commit | `develop` @ `9bacf397aa411ac6379d607ca15f537091238d92` (14 Dec 2026). This is the only branch in the checkout. |
| Production parity | **NOT VERIFIED.** No production branch or tag is in the checkout, and the QA lead ruled "no live-build check". Where develop already carries unreleased work (see Tiered Pricing, area 9), "today" on production may differ. |
| V2 code present? | **No.** No SV-13714 / SV-13715–32 / "Quick Receive" / Tasks code was found. The word "Supply Chain" appears only as today's navigation label. |
| PRD used for the delta | Confluence 943128585 **v146** ("Draft v1.3"), "Changes from today" section (lines 65–122 of `sources/split/PRD-part1-header-to-story5.md`) and all 333 "as today" sentences (script output kept in the scratchpad). |
| Existing cases | 144 TMS cases from 25 sections, saved in `existing-cases.json` (read only). |
| Rule | **Code establishes fact, never expectation (Rules 57 / 96).** Every line below says what develop does. The expected result in a case still comes from the PRD. Where code and the PRD disagree, it is a PO question (see `INVARIANTS.md`). |

File references are `path:line` at the commit above. Case ids are TMS ids (C-numbers).

---

## 1. Tasks — does not exist today

- No Tasks page, Overdue filter, Assignee, Quick Receive, Drafts modal or Group by vendor / work order exists in develop.
- Parts navigation today (`app/src/components/ts/parts/PartsLeftMenuNav.vue:70-84, 98-166`):
  - "Part Library" tab, gated on the catalog / inventory view right.
  - A "Supply Chain" heading over **Returns, Purchase Orders, Vendor Invoices, Vendors**. All four are gated on `permissionService.canView('vendorOrderManagement')`.
  - There is no Tasks entry.
- Everything under Tasks in the PRD (Stories 1–2, S1-*, S2-*) is **new**. No invariant applies, apart from the work-order entry points it must stay in step with (area 5).

## 2. Purchase Orders list

Source: `app/src/components/ts/parts/orders/Orders.vue`, `api/src/Inventory/Orders/Infrastructure/Persistence/Query/Dbal/DbalOrderListQueryRepository.php`.

- **Columns** (`Orders.vue:446-520`), in this order:
  1. Work Order
  2. Purchase Order number
  3. Vendor
  4. Order Status
  5. Created on
  6. Ordered by
  7. Total cost (hidden without See Financial Data, `527-532`)
  8. Note
  9. Actions
- Existing case C118 expects a column called "Total Price". Code says "Total cost". C118 is stale on that label.
- **Vendor cell** (`186-241`): first vendor name cut to 18 characters, plus "+N" with a tooltip listing every vendor, plus a Vendor Missing badge.
- **One row per PO.**
- **Fully received POs are left out** of the list (`DbalOrderListQueryRepository.php:156-157`, status FULFILLED excluded).
- Default sort is Created on, newest first (`:173`).
- The list is scoped to the current location (`:165`).
- **Search** (`:48-66, 191-213`) matches:
  - PO number, including the S/P/I prefix variants
  - status, created on
  - ordered-by name, total, note
  - vendor of open items
  - It does **not** match part number or work-order number. The PRD adds part number (S6-R5).
- **Receive button** per row, only when the PO is not fulfilled and the user can edit Vendor and order management (`273-298`). It opens the PO page with `?receive=1` (`633-637`). Cases: C120, C29369, C29371.
  - C29371 says Receive needs the Order Parts permission. The code checks Vendor and order management edit. See INV-73.
- **Selection**:
  - Only users with Vendor and order management edit can tick (`564-566`).
  - Fulfilled rows can't be ticked (`597`).
  - "Receive selected" (lower-case s, `57`) shows only when **2 or more** POs are ticked (`618-620`) and opens the bulk receive page.
  - Cases: C29344–C29349, C53488.
- **New PO** button needs Vendor and order management edit (`118-121`).
- Clicking a row opens PO detail when the user can view Vendor and order management (`676-685`).
- No Audit Log, no row ⋮, no History entry point on the list.
- API: `api/src/Inventory/UI/HTTP/Order/OrderListController.php` allows ROLE_CATALOG_INVENTORY_VIEW or ROLE_VENDOR_VIEW.

## 3. PO detail

Source: `app/src/components/ts/parts/orders/order/Order.vue`, `.../OrderItems.vue`, `api/src/Inventory/Orders/Domain/Order.php`.

- **Tabs** "Remaining Parts" and "Received Parts" (`Order.vue:49-59`).
- **"Add Order Item"** appears only on a PO that is not a work-order PO and not fulfilled, for users with Vendor and order management edit (`60-72, 187-191`). Cases: C146195, C10005949.
- **Edit Item** appears only on a non-work-order PO for users with Vendor and order management edit (`OrderItems.vue:417-418`). Cases: C2470, C2460.
- **Remove Item** needs Vendor and order management delete, and the PO must be a non-work-order PO or the line must be unreceived (`OrderItems.vue:420-424`).
  - Server rules (`Order.php:289-299`):
    - A work-order PO line with anything received can't be removed.
    - The last line that has a vendor invoice can't be removed.
  - Case: C715530.
- **No Delete PO on screen.**
  - The API endpoint `/api/inventory/orders/delete` exists (`api/src/Inventory/Orders/Application/HTTP/Delete/DeleteController.php:21`, ROLE_CATALOG_INVENTORY_DELETE; `Order::assertDeletable` `306-311` refuses when a vendor invoice points to the PO).
  - The front-end action `deleteOrder` (`app/src/store/ts/parts/actions.ts:278-290`) has no caller in any component.
  - This agrees with the PRD: "Delete PO is new" (S5-R13). Existing case C2451 ("Delete Unreceived Purchase Order Without Error", trash icon) does not match develop.
- **Vendor copy**: Print / Download / Send Email per vendor on Remaining Parts.
  - Success toast: "Successfully sent order to email." (`OrderItems.vue:562`).
  - PDF needs ROLE_CATALOG_INVENTORY_VIEW; send-email needs CATALOG_INVENTORY_CREATE_AND_EDIT.
  - Cases: C43595, C43596.
- **Fully received PO** opened by link (`Order.vue:224-261, 334-341`):
  - With exactly one vendor invoice, it goes to that invoice.
  - With several, it goes to Vendor Invoices searched by the PO number.
  - Otherwise it shows the warning "This purchase order has no parts left to receive."
  - Cases: C163082–C163084. The PRD changes this (S6-R10 / S15-N1).
- **Status** is worked out again after every receipt (`Order.php:906-927`):
  - every line fulfilled → **Fulfilled**
  - anything received → **Partial Delivery**
  - otherwise → **Ordered**
  - Status values: `OrderStatus.php:11-13`. PO types: `Type.php` (Special = 0, Inventory = 1, Part sale = 2).
- **Numbering**:
  - Work-order / part-sale PO: one PO per work order, found by work-order number. A new PO starts as Ordered. Its number is the type letter plus the work-order raw number (`api/src/Inventory/Orders/Application/Integration/EventSubscriber/RequestPartFromVendorSubscriber.php:165-206`; format `OrderNumber.php` "{type}-{raw}").
  - Inventory PO: per-location, per-type counter (`Infrastructure/Numbering/RedisPurchaseOrderNumberGenerator.php`).
- **Line split**: when a work order is split, ordered parts on the moved line move to the new work order's PO (`Domain/WorkOrderSplittedSubscriber.php`, `Domain/Service/WorkOrderPurchaseOrderConsolidator.php`). The PRD changes this (S7-R18: "Moving, splitting or reassigning a line … keeps it on its original vendor order and PO").
- **New Purchase Order modal** (`app/src/components/orders/AddOrderDialog.vue`):
  - Title "New Purchase Order" (`:11`).
  - Save & Close is disabled until there are parts and a vendor, with the tooltip "Add parts for order and choose vendor" (`335-342`). Save & Download / Email / Print behave the same way (`291-331`).
  - Cases: C121–C124, C1004, C1749, C1751, C1852, C1879, C146193, C146194.
- **Endpoints and permissions**:
  - create, add-item, remove-item, change-item, remove-unreceived, change-partially-received, save-note, send-email: CATALOG_INVENTORY_CREATE_AND_EDIT
  - delete: CATALOG_INVENTORY_DELETE
  - pdf: CATALOG_INVENTORY_VIEW
  - accept: DELIVERY_CREATE_AND_EDIT
  - Server roles are "atoms" that several on-screen permissions grant (`api/src/IAM/AccessControl/Application/AtomResolution/IntentionalAtomChanges.php:1360-1385`). The on-screen permission behind each server check is therefore not one-to-one. See INV-79.

## 4. PO receive page and bulk receive page

Source: `app/src/components/ts/parts/orders/receive/*`, `BulkReceive.vue`, `api/src/Inventory/Orders/Application/AcceptDelivery/AcceptDeliveryCommandHandler.php`.

- **Routes** (`app/src/router/routes.ts`):
  - Order page with `?receive=1` (`900-915`, rights `Parts || woOrderParts`)
  - AcceptDelivery (`918-926`)
  - BulkReceive (`930-942`)
- **Receive block labels** (`PurchaseOrderReceiveBlock.vue:63-379`): "Vendor invoice # *", "Invoice date *", Cost, Sell, "Qty ordered", "Qty received", "Receive parts (N)".
- **Vendor invoice number**:
  - At most **21** characters (`app/src/constants/ts/vendorInvoice.ts:6`). The PRD raises this to 100 (S13-R3).
- **Duplicate invoice number**:
  - Screen message: "Invoice '{n}' is already in use" (`useReceiveView.ts:71`, `ReceivePartsModal.vue:2001`).
  - Server message: "There is already invoice with number: X" (`Orders/Domain/DuplicateInvoiceNumberError.php`; `AcceptDeliveryCommandHandler.php:152-154`).
  - Rule (`Deliveries/Application/Query/InvoiceNumber/InvoiceNumberUsageQueryRepositoryInterface.php`): stock receive checks the whole organisation; work-order and part-sale receive check the location; the number is normalised; **the vendor is ignored**. The PRD changes this to vendor-scoped (S13-R4).
  - Existing C29362 says "the same invoice number can be reused (uniqueness relaxed)". That came from the Simple Flow spec and does not match develop.
- **Cost editability** (`useReceiveView.ts:133-147`): cost can be edited when it is blank or $0, or when the line is on a work-order PO whose work order is not invoiced or paid. A filled inventory cost is read-only. The PRD changes this (S9-R32). Case: C29355.
- **Cost notice**: `COST_MARGIN_NOTICE = 'Updating the cost also updates the sell price.'` (`MultiVendorReceiveModel.ts:120-121`). This is the Tiered Pricing wording. The PRD (§8) lists today's notice as "Updating the cost also updates the sell price **to keep the margin**." See INV-43.
- **Delivery status prompt** (`useReceiveView.ts:1261-1272`; `DeliveryStatusDialog.vue:4, 96-117`):
  - Shown **only for an inventory PO** (no work order) that is received short.
  - Choices: "Receive as order fulfilled" / "Receive as partial delivery". The bulk page says "Receive all PO's as …".
  - Fulfilled writes the shortfall off (`useReceiveView.ts:1525-1533`; `Order::removeUnreceivedQuantity` `313-333`).
  - The PRD replaces this with Cancel (S5-R5 / S5-R6). Note: the PRD's wording "Today a short receipt asks for the Delivery status" is true for inventory POs only.
- **Over-receipt**: there is no check. Receiving more than ordered raises the PO's quantity and total (`receiveRequestedParts`). C44584 expects the excess to be shown, not blocked. The PRD adds a confirmation (S6-R9).
- **Bulk receive page** (`BulkReceive.vue:6-28`): back arrow "Back to Work Order" / "Back to Purchase Orders" and title "Receive vendor parts". One vendor invoice is saved per PO. Cases: C29350–C29362, C29907.
- **Accept delivery** (`AcceptDeliveryCommandHandler.php`):
  - closed fiscal period guard (`157-165`)
  - due date from the vendor's credit terms (`186, 326-339`)
  - QuickBooks sync inside the transaction (`219`), then the Accounting Hub outbox event `vendor_bill_created` (`224`)
- **Inventory bin allocation** on receipt (Multi Bin): cases C22225–C22229.
- **Receipt on an invoiced job** (`SpecialPartsGetsReceived.php`):
  - An invoiced or paid **part sale** receipt is refused (`1366-1373`). `PurchaseOrderReceiptPricer` notes the accept / bulk path still allows it. The PRD's S9-R36 makes this allowed, so the inconsistency goes away.
  - A filled cost on an invoiced or paid **service work order** is refused with "The cost of part [part number] can't be changed because its work order is invoiced or paid. Reload the page and try again." (`1425-1436`). This is an exact match to the PRD's S9-R30 message. Case: C10000614.
- **Receive Later**: a split caret on the work order's Receive button, only where receiving is required and the user holds the Receive later right (`PartRequestActionButton.vue:247-330`). Cases: C44592, C44593, C53573, C53574.

## 5. Work order Order button and part statuses

- `app/src/components/work-orders/PartRequestActionButton.vue`:
  - **Order** needs `woOrderParts` (Part sales edit on a part sale) (`61-67`).
  - **Receive** needs `woOrderParts` (`79-87`).
- Server (`api/src/VehicleService/WorkOrders/Domain/PartRequest/Service/PartRequestStatusActionValidator.php`):
  - Order only on authorised lines, with "This action can only be performed on the authorized lines." (`95-111`). A completed line allows Pick only.
  - On an invoiced or paid part sale, "Parts cannot be modified on an invoiced or paid :workorder. Please reverse the invoice first." (`72-73`).
  - Voter: ROLE_WORK_ORDER_CREATE_AND_EDIT.
- Part statuses: Requested → Auth To Order → (Order) → Awaiting → received. The PO shows Ordered / Partial Delivery / Fulfilled.
- Settings (`app/src/components/ts/administration/WorkOrderSettings.vue:146-205`), three Parts switches:
  - Require Ordering Parts
  - Require Receiving Parts Before Completion (key `requireVendorInvoiceNumber`)
  - Require Picking Inventory Parts
- **Deleting a work order** (`api/src/VehicleService/WorkOrders/Domain/Service/WorkOrderDeletionService.php:47-115`; validator `WorkOrderDeletionValidator.php:24, 122-126`):
  - It is refused while the work order has received parts that were not returned: ":Workorder cannot be deleted because it has received parts. Please return or reassign all received parts before deleting."
  - It deletes the work order's POs **only when their status is Ordered** (`103-115`).
  - A PO left in Partial Delivery or Fulfilled after its parts were returned stays behind with no work order. Case C2183 expects it "visible on PO page, but it cannot be accessed". Case C2184 covers the unreceived case.
- Enabling **Order Parts** in the role editor also needs See Financial Data (`PermissionEditor.vue:136`, SV-8176).
- Permission labels:
  - "Part Library and Inventory", "Vendor and order management" (`PermissionGrid.vue:240, 247`)
  - "Order parts", "Receive later" (`WoSettingsRow.vue:83, 96`)

## 6. Part sale ordering

- Part sales always behave as if Require Ordering Parts and Require Picking were on (`work-order-lines/helpers.ts:693-696`, `PART_SALE_ACTION_SETTINGS {requireOrdering:true, requirePicking:true}`). The client's Require Ordering Parts setting is ignored on part sales today. The PRD changes this (S8-R17).
- Part-sale POs carry the type letter for part sales (Type 2). They appear on the Purchase Orders list and the bulk receive page (C29906, C29907).
- On an invoiced or paid part sale, ordering and receiving are refused (area 5). The PRD's S9-R36 allows receiving.
- Create Invoice on a part sale is not blocked by an outstanding receipt once Complete. Require Receiving applies only to work orders (PRD S8-R17 "as today"; no contrary code found).

## 7. Waiting On Parts

- Column label "Waiting On Parts" (`app/src/components/work-orders/displays/list/workOrderColumns.ts:51-58`).
  - It is **hidden by default** in the Work Orders list (`9-15`).
  - It is in Tech View's default order (`techViewColumns.ts:28-40`).
- The cell shows "N Parts Waiting" / "1 Part Waiting" only when the work order has a PO and a count, otherwise "—" (`workOrderColumns.ts:349-356`).
  - It is a link only when the user can receive parts, otherwise plain text (`WorkOrderTableRow.vue:330-348`).
- The link opens the PO page in receive mode with `returnTo=WorkOrders` (`useWorkOrderRowNavigation.ts:86-101`). The PRD changes the destination to Receive Parts (S12-R10).
- There is no phone column.
- The run log (What's New v0.68) agrees that Waiting On Parts is an optional column, not a status.

## 8. Vendor invoices

Source: `app/src/components/ts/parts/vendor-invoices/Delivery.vue`, `DeliveryItemEditDialog.vue`, `app/src/components/ts/parts/Deliveries.vue`.

- **Vendor Invoices list columns** (`Deliveries.vue:64-79, 186-262`):
  1. Work Order
  2. Invoice number
  3. Order number
  4. Received by (avatar initials; "N/A" when none; tooltip "Received by {name|Anonymous}")
  5. Vendor name
  6. Date received
  7. Invoice date
  8. Due date
  9. Total Cost
  10. Note
- The list has search only: no Status column, no row ⋮.
- **List search** (`Deliveries/Application/HTTP/Listing/ListingQueryHandler.php:35-48`) matches date received, note, order number (with S- variants), total, invoice number, receiver names and vendor name. It does **not** match work-order or part-sale numbers.
- **Vendor invoice page** (`Delivery.vue`):
  - A header pencil "Edit Vendor Invoice", disabled when not editable (`25-60`).
  - A per-line "Edit Item" (`249-285`).
  - Columns: Description, Part number, Manufacturer, Category, Cost, Items Per Package, **"Quantity delivered"**, Total Cost, Actions (`418-482`).
- **Tooltips**:
  - Paid: "A delivery has already been paid. Delete payment before editing." (`585-586`)
  - Closed period: "This transaction is in a closed accounting period." (`app/src/composables/useTransactionRestrictions.ts:28-29`)
  - These are exact matches to the PRD's S13-R16 tooltips.
- **Edit Item dialog** (`DeliveryItemEditDialog.vue:46-52`): Quantity minimum 0.01, so quantity 0 is refused. Cost shows only with See Financial Data.
- Editing a line's quantity or cost **re-averages the inventory part's Avg Cost** (`api/src/Inventory/Deliveries/Domain/Service/DeliveryItemModifier.php:788`).
- **No vendor-invoice delete** exists in API or screen. The PRD adds Delete Vendor Invoice (S13-R57).
- Vendor credits are listed on Returns › Credits and stay open until applied to a vendor payment.

## 9. Repricing at receipt, Average Cost

- **Tiered Pricing (SV-12904) is already in develop. No feature flag was found.**
  - `api/src/Inventory/Orders/Domain/Service/ReceiptRepricingPolicy.php` (rules 1–8)
  - `api/src/.../Application/Service/Part/Pricing/PurchaseOrderReceiptPricer.php:20-60`
- In develop:
  - A **first cost** reprices the part by the order's tier, **even over a price typed before the cost arrived**.
  - "Keep margin" applies only when the user typed a changed cost.
  - The accept / bulk path sends no edit signal, so margin is never kept there.
- The PRD says S9-R1 / S9-R2 behaviour is "as today … until Tiered Pricing is released" (keep margin; a typed price kept at first cost; notice "…to keep the margin."). **This is a code-vs-document conflict → PO question (INV-43).**
- Existing cases:
  - C55676 expects margin kept on receipt ($40/$90 received at $80 → $180).
  - C10000613 expects the same with a read-only Sell preview.
- **Avg Cost**: weighted average of the cost layers with stock at the location (`api/src/Inventory/Parts/Domain/Service/PartModifier.php:83-151`). Stock received with a blank cost enters at $0.00 (PRD S9-R32 "as today").

## 10. Freight and fees today

- Inventory deliveries have **no freight field and no named vendor charges**. A vendor invoice carries parts and tax only.
- The only freight item in the backend is the bookkeeping setting `costOfFreightId` (`api/src/Bookkeeping/Domain/Bookkeeping.php:44`). It is not used on receive.
- Work orders have fee and adjustment lines, but no Freight line type.
- Everything in PRD Stories 10–11 and the named vendor charges (S13-R6, S18-R2, S18-R13) is **new**. Invariants: the Vendors page (S10-R25) and the Fee Item export mapping until a Freight item is set (S11-R22).

## 11. QuickBooks bill export and Accounting Hub

- **QuickBooks** (`api/src/Bookkeeping/Application/Service/Sync/VendorBillCreateSyncService.php:52-217`):
  - One bill per vendor invoice, using the vendor invoice number as the bill number. The PO number goes only in a note (the run log confirms this from the PM's source check, OQ-37).
  - A failure is **logged, not thrown**: the receipt stays saved and appears under Reports › "QB Unexported" (`ReportLeftMenuNav.vue:333-340`).
  - A duplicate document number in QuickBooks is a logged failure (`200-207`).
  - The sync is skipped when bookkeeping is disabled.
  - Known defect (run log IT-58): only the first bill reaches QuickBooks when one vendor invoice covers several work-order POs, because the receipts share an invoice number. The PRD fixes this (Stories 13 / 17).
- **Accounting Hub**: outbox events `vendor_bill_created` / `vendor_bill_updated` / `vendor_bill_reversed` (`api/src/Accounting/Outbox/Domain/Model/AccountingEventType.php:47-49`; `VendorBillUpdatedRecorder.php`). The event is written inside the receipt transaction (`AcceptDeliveryCommandHandler.php:224`). The failure path after that (delivery to Accounting Hub) was not traced. See INV-84.
- **Vendor Bill Export** report needs ROLE_REPORT_VIEW (`api/src/Reporting/Export/Application/VendorBillExport/VendorBillExportController.php:17-19`).
- **Vendor Missing POs** are excluded from QuickBooks sync and the Vendor Bill export (Simple Flow cases C29340, C29343).

## 12. Permissions (receiving and ordering)

| Action today | Check in develop | Evidence |
|---|---|---|
| See Supply Chain pages | Vendor and order management › View | `PartsLeftMenuNav.vue:98-166`; routes `658-740` |
| Receive from PO list / tick POs / New PO | Vendor and order management › Create & Edit | `Orders.vue:118-121, 273-298, 564-566` |
| Order / Receive on the work order | Work orders › Order parts (Part sales › Create & Edit on a part sale) | `PartRequestActionButton.vue:61-87` |
| Receive later | Work orders › Receive later + the setting | `PartRequestActionButton.vue:247-330` |
| Remove PO line (screen) | Vendor and order management › Delete | `OrderItems.vue:420-424` |
| Edit / add PO item (server) | CATALOG_INVENTORY_CREATE_AND_EDIT atom | endpoints in area 3 |
| PO pdf (server) | CATALOG_INVENTORY_VIEW atom | area 3 |
| Accept delivery (server) | DELIVERY_CREATE_AND_EDIT atom | area 3 |
| Vendor invoices list / view (server) | DELIVERY_VIEW atom | area 3 |
| Part History | `viewHistoryLogs` | `routes.ts:851-858` |
| Vendor Bill Export | Reports view | `VendorBillExportController.php:17-19` |
| Money on receive / vendor invoice | See Financial Data (fields removed, not masked) | `DeliveryItemEditDialog.vue`; C44587 |
| Enable Order Parts in a role | needs See Financial Data | `PermissionEditor.vue:136` |

Role and permission cases already in TMS: C2554–C2560 (Returns, Purchase Order, Vendors tabs by role).

## 13. Other surfaces read

- **Global search, PO** (`api/src/Search/Domain/Matching/EntityFieldProfiles.php:315-321`): matches number and variants, item part numbers, vendor name, ordered-by name and part names. It does **not** match work-order number. The PRD adds work-order number for a fully received PO (S15-R1).
- **Open API** (`api/src/OpenApi/PurchaseOrder/UI/HTTP/{Create,Listing,Receive,View}`): creates placed (Ordered) POs. Existing fields include `purchase_order_id` / `purchase_order_number` on vendor invoices.
- **Part History**: route gated by `viewHistoryLogs`. A receipt records "Received".

## Not found / not traced (honest list)

1. The Inventory "Under-supplied" filter code was not opened. INV-02 rests on the PRD sentence only.
2. The Accounting Hub delivery failure path after the outbox write was not traced (INV-84).
3. The front-end rule behind the PRD's "search ignores spaces, hyphens, dots and asterisks" (S6-R5) was not located, and the run log (OQ-21) records known failures (INV-32).
4. Production parity: not verified (no production branch; no live check by ruling).
5. TMS cases under Vendor Invoices / Deliveries: none were found in the 25 sections fetched (roots 31, 3002, 310, 4061–4078, 6670–6672). Coverage of the vendor invoice page today is therefore **from code only**.

## Honest limit (Skill 17 §7)

This baseline is drawn from develop at one commit and from the 144 existing cases. It describes what the code does, not what production does today, and not what anyone intended. A behaviour no code path or case shows (for example something configured only in production data, or a third-party QuickBooks or Accounting Hub rule) is not in it. The invariant set built from it is therefore a floor, not a ceiling. Silence the PRD keeps that this baseline did not reach is still "must not change" under Rule 96. It should be found and added when the tech plan arrives (Rule 30) or when Build Verification first opens the build.
