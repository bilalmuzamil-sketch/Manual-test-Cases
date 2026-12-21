# Setup notes — W2 (Stories 3, 4 and 5), PO and Receiving

How a tester (or a Claude session) creates each kind of record the W2 drafts need. From `build/APP-ACTIONS-PLAYBOOK.md` (work orders, parts, vendors,
PO → vendor invoice chain) and the PRD v146. Every record name carries its draft's prefix (for example "PR-S5-20 Hose"); every record is made fresh for its
draft. All of this is done on a test account (staging or a production test company), never in TestRail.

## Roles
- Make a custom role per permission set named in the draft's first precondition (Settings → Roles): the arrows in the drafts are the role editor's groups,
  e.g. 'Vendor and order management → Create & Edit', '… → Delete', '… → View', 'Part Library and Inventory → View / Create & Edit', 'Work orders → Order parts',
  'Work order lines → Create & Edit', 'Work orders → Delete', 'Part sales → Create & Edit', 'Settings → App Settings', 'See Financial Data'.
  Turning on "Order parts" also turns on See Financial Data today (W8 INV-16); for drafts that say "does not have 'See Financial Data'", pick a role that has no
  Order parts.
- Two-user drafts (PR-S3-21, PR-S3-22, PR-S5-18): a second user with the same role, signed in in a second browser (or a private window).

## Settings (Settings → Work Orders → Parts)
- "Require Ordering Parts", "Require Receiving Parts Before Completion", "Require Picking Inventory Parts" and the new "Alternate purchase order numbering".
  Each draft's "Make sure …" lines name the state needed; set them before the draft, because they are shared by the whole company.

## Vendors
- Parts → Vendors → New Vendor; name "<prefix> Vendor". For email drafts give it an email address you can read.

## Work orders, lines and parts
- Work Orders → New, customer "<prefix> Customer" (create the customer if needed) and any asset.
- Lines → New Line; name the line as the draft says. "Approved line": click Approve on the line. "Waiting for approval": leave it unapproved.
  "Declined line": decline it with the line's decline action.
- Parts on a line: the line's ⋮ → Request part / Add Part (or + Add Part under the line). A part is Quoted once it has a description, a quantity and a sell price
  (a $0.00 sell price counts); without one of them it is Requested (S1-R17).
- "Ordered": with Require Ordering Parts on, click the blue Order button on the part (or tick it on Tasks → Auth To Order and click Order).
- "Received": open the PO → Receive → type the quantity and a vendor invoice number → save. Partly received = type fewer than ordered.
- "Line's approval taken back after ordering" (PR-S5-22, PR-S5-23, PR-S5-45, PR-S5-46): order the part on an approved line, then use the line's action that
  removes its approval, so the line waits for approval again (S1-R29 keeps the placed part on Receive). Build Verification confirms the control's label.
- "Completed line" (PR-S4-07): mark the line completed with the line's own complete action.
- "Complete (not invoiced)" work order (PR-S5-27): with Require Receiving Parts Before Completion off, complete the work order.
- "Invoiced and paid" work order (PR-S5-14, PR-S5-15): with Require Receiving Parts Before Completion off, complete, Create Invoice, then record a full payment.
  Every part needs a part number before invoicing (playbook).
- Deleting a work order (PR-S5-28) needs 'Work orders → Delete'; a completed work order must be uncompleted first (playbook).
- Work order with an inspection (PR-S5-33): add an inspection to the line before ordering.

## Part sales
- Parts → Part Sales → New; customer "<prefix> Buyer"; add the part with its vendor. "Authorized" = use the part sale's authorize action.
  "Not invoiced" = do not create its invoice.

## POs
- **Draft PO with no vendor and no lines (reserved):** Purchase Orders → New PO → Save & Close → Save as Draft. Write down the number.
- **Draft PO with no vendor and one line:** as above, but type the part and quantity in the first line before Save & Close (Destination stays Inventory unless the draft says a work order).
- **Draft PO with a vendor and no lines:** reserve as above, open it, Choose a vendor.
- **Draft PO with a vendor and a Draft line:** reserve, Choose a vendor, then Add Part on its PO detail (the new line is Draft, S2-R4).
- **Ordered inventory PO:** New PO → choose the vendor → type the part(s), quantity and cost → Save & Close.
- **Draft line on an ordered PO:** open the ordered PO → Add Part → save (line shows Draft until Order on PO detail).
- **Work-order PO with two vendor orders:** two approved parts with different vendors on one work order, each ordered with its Order button.
- **Work-order PO with Draft vendor orders only** (PR-S4-21): on a work order with an existing PO, use Add Part on PO detail with the work order as Destination, once per vendor; do not click Order.
- **Phone-order PO with "Parts Missing":** reserve a Draft, Choose a vendor, type the time in "Phoned in at" (09:00 where the draft says), click Order.
  Add saved lines with Add Part where the draft says; do not click Order Details Complete unless the draft says so.
- **"Freight Hold" PO** (PR-S3-37): needs a company on Accounting Hub with no Freight account set there; create an inventory PO and receive it with freight $25.00
  so its vendor invoice is held (S18-R5). Use a staging company set up for this; never change a real company's accounting settings.
- **Fully received PO:** receive every unit. It leaves the Purchase Orders list (S15-R28): find it again with the global search by its PO number.
- **Inventory parts with Min/Max** (PR-S5-48, PR-S5-49): Part Library → the part → Edit Inventory Part: tracked, Min 4, Max 10, Total Qty 1, vendor set; order from Tasks → Inventory.
- **"Location used only for this test"** (PR-S3-31, PR-S3-32): a location with no Draft PO and no PO flagged Parts Missing, so the Drafts count starts empty.
  Create a new location on the test company if needed.

## Turning the network off (failure drafts)
- PR-S3-19, PR-S3-20, PR-S3-30, PR-S4-22, PR-S4-27, PR-S4-28, PR-S5-40, PR-S5-55…58: open the screen and the dialog first, then switch off Wi-Fi or pull the cable,
  click the action, read the message, switch the network back on and click "Try Again". A Claude session can do the same with the browser's offline mode.

## Staging-only
- **PR-S5-42 (To be Run On Staging):** the work order and PO must be created on staging **before** the feature is deployed there (one line received, one ordered and
  not received) and still be open on deployment day; the steps run on staging after deployment (S15-R31, Rules 149/151).
- Existing PO numbers kept at release (S3-R2 "Keep existing assigned references intact") are W8's (INV-08), not W2's.
