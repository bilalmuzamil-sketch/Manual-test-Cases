# Setup notes — W4 (Stories 9, 10, 11)

Feature squad: PO and Receiving · how a tester creates each kind of record the W4 drafts use. Sources: the PRD (v146), the design
(EGZySpWd8PyEb7DSxmiHsV) and `build/APP-ACTIONS-PLAYBOOK.md`. Tag throwaway data with the case's own prefix (PR-S9-n, PR-S10-n, PR-S11-n).
No QA build exists yet (no live check was run, QA lead's answer); routes marked **to confirm** come from the PRD's labels and must be
confirmed on the first build.

## Records
- **Vendor or carrier** — Parts → Vendors → "New Vendor" → name (and default tax where the case gives one) → "Save & Close" (S10-R25; design 18.2–18.5).
- **Work order with a part line** — New Work Order for a customer created for the case; add a job line and a part with the quantity, cost
  and price the case gives. Approve the job line where the case says so.
- **Placed PO for a work-order part** — order the part from the work order or from Parts › Supply Chain › Tasks › Requested / Auth To
  Order with "Order" (PRD Stories 1–2). It shows "Ordered" on Parts → Purchase Orders.
- **Inventory part** — Part Library and Inventory → new part with the category, Fixed Sell Price and stock the case gives. To have stock at a
  known Avg Cost, receive that quantity at that cost on an earlier inventory PO.
- **Inventory PO** — Parts → Purchase Orders → "New PO" → choose the vendor → add the part with quantity and cost → place it (PRD S6-R15,
  S3-R14). A line with "no cost entered" is added with the cost left empty.
- **Receive Parts** — Parts → Purchase Orders → "Receive" on the PO's row (from a PO), or Parts › Supply Chain › Tasks → Receive tab → tick
  the parts → Receive (several POs from one vendor in one receipt).
- **Bulk receive page** — Parts → Purchase Orders → tick the PO → "Receive Selected". The page's own save button (today's page, unchanged
  name, **to confirm**).
- **Vendor invoice received with a blank cost** — receive with the Cost box empty; it saves with the amber "Cost missing" hint (S13-R70).
- **Quick Receive line with cost missing** — Quick Receive (Tasks toolbar or Inventory page) by a user without See Financial Data (S6-R42, S6-R50).
- **Paying a vendor invoice in full or in part** — record a vendor payment against the vendor invoice (needs Vendor and order management →
  Create & Edit); paying less leaves it partly paid (playbook §PO → vendor invoice → payment chain).
- **Corrections** — vendor invoice page → "Edit Vendor Invoice" → change cost or Qty Received → "Save Vendor Invoice" (unpaid, open period)
  or "Save Correction" (paid, partly paid or closed period) (S9-R18, S13-R16, S13-R61).
- **Invoicing a work order with parts still awaiting** — make sure Settings → Work Orders → "Require Receiving Parts Before Completion" is
  off, complete the job line, then "Create Invoice".
- **Reordering a part after invoicing** — on the PO, Cancel the part (it goes to Tasks › Auth To Order), then "Order" it again (S5-R24).
- **Internal work order** — Settings → Work Orders → turn on "Internal Work Orders"; Edit Customer → tick "Internal customer"; New Work Order
  for that customer (from the Internal Work Orders setup file).
- **No Charge work order** — tick "No Charge" and choose a Category on the work order (or "Convert to No Charge").
- **No-charge line** — line ⋮ → "Mark as No Charge".
- **Part sale** — Parts → Part Sales → new part sale for a customer with the part, quantity and price; order it like a work-order part.
- **Freight on a receipt** — "+ Add Freight" → amount → Split evenly / Don't split → optionally tick "Charge freight to customers" → "Add Freight".
- **A work order with a Freight line** — receive its parts with freight split evenly and "Charge freight to customers" ticked.
- **Shop supplies and percentage fees** — Settings fees for the location (5% shop supplies; a 10%-of-grand-total fee); route **to confirm**.
- **Card processing fee** — the location's card payment settings (3%); route **to confirm**.

## Settings
- **Default pricing matrix** — Settings → PARTS → Pricing → "Pricing Matrices" → "Edit Price Matrix": one row Min Cost $0.00, Max Cost
  $1,000.00, Markup % 50 (playbook pricing section). A category's own matrix: the category's pricing matrix choice (route **to confirm**).
- **Fixed Sell Price** — Settings → PARTS → Pricing → "Fixed Rules", or the part's own Fixed Sell Price field.
- **Fixed Line Total / Fixed Labor** — set on the job line, as today.
- **Location tax** — the location's sales tax rate (8% or 0% as the case says); parts taxable.

## Accounting
- **No accounting connection** — a location with neither QuickBooks nor Accounting Hub: a vendor invoice counts as posted when saved with no hold.
- **QuickBooks** — a location connected to a QuickBooks sandbox company. Administration → Integrations → QuickBooks: "Freight account" row in
  Accounts (S10-R6); "Freight Item" row in Fees & Discounts Items after "Discount Item" (S11-R22). Unmapping an item is done on that page (the
  playbook notes it cannot be done through the API). Closing the books through November 30, 2026 is set in the QuickBooks sandbox.
- **Accounting Hub** — Accounting settings: "Freight account" and "Freight income" (S10-R6, S11-R21). The invoice and bill postings are opened
  in Accounting Hub (route **to confirm**). Fiscal Period Closure live with November 2026 closed is needed for the closed-period cases.

## Only on staging (Rule 151)
- **Pre-release same-number vendor invoices** (PR-S9-50 to PR-S9-54): before the feature is deployed to staging, receive two work-order POs
  from the same vendor separately under one vendor invoice number (today's behaviour saves one vendor invoice per PO). For PR-S9-53 save the
  second one a day later with the later invoice date; for PR-S9-54 pay both in full. Then run the cases on staging after deployment.

## Not doable by hand
- Forced save failures (receipt, carrier invoice, Confirm Correction, Discard Correction): PR-S9-46, PR-S9-47, PR-S10-31, PR-S10-36.
- IBS batch invoices (read inside IBS) and the Open API invoice (read with an API client): PR-S11-24, PR-S11-25.

## Routes to confirm on the first build
Customer Invoice Export (PR-S11-23), IBS batch invoices (PR-S11-24), Accounting Hub posting view (PR-S10-23, PR-S11-36, PR-S11-37),
fee settings (PR-S11-26 to PR-S11-28), category pricing matrix (PR-S9-17), bulk receive page save button (PR-S9-22).
