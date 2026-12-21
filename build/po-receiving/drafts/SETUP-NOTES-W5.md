# Setup notes — W5, Story 13 "Keep one vendor invoice across POs"

How a tester creates each kind of record the PR-S13 drafts need. Every record is created fresh for its case and named with the case's prefix (for example a vendor "PR-S13-07 Vendor"). Purchase order, work order and part sale numbers are given by the app.

## Accounts and locations
- Staging: the Staging Heavy Duty - 9919 location is the default test location (`build/APP-ACTIONS-PLAYBOOK.md` §T). Sign-in details are kept outside this repository.
- Roles: give the tester's role exactly the permissions named in each case (Administration → roles). Cases that check a missing permission need a second role without it.
- Two or three locations on the same company books: use locations of one company that share accounting (same QuickBooks company or Accounting Hub books). The tester's role must be set at each location as the case says ("at both locations" or "at the first location only").
- QuickBooks: staging's QuickBooks sandbox "STAGING Canada" is linked to Staging Heavy Duty - 9919 (playbook §T). Cases that open bills "in QuickBooks" need a sign-in to that sandbox company. A bill paid "in QuickBooks only" is made by recording a bill payment inside the sandbox. "Books closed through 11/30/2026" is set in QuickBooks: Settings → Account and settings → Advanced → Close the books.
- Accounting Hub with Fiscal Period Closure: needed for the closed-period, payment-run and period-close cases. Close a month from the Accounting Hub period screen with an accounting administrator.
- No accounting connection: cases saying "connected to neither QuickBooks nor Accounting Hub" need a location with no integration, so no alert or export appears.

## Records
- Vendor: Vendors → New vendor; set the tax rate (none or 5%) and payment terms (Net 30) when a case names them.
- Inventory part: Inventory → Add part, with the cost given; for "In Stock N at Avg Cost $X" receive N at $X first on its own vendor invoice.
- Placed inventory purchase order: Purchase Orders → New PO, choose the vendor, add the part and quantity, then place it.
- Work order with an ordered part: create a work order for the case's customer, add an approved part line with the vendor and cost, and order it (Tasks → Auth To Order → order) so it sits on a placed purchase order. "With no cost" = leave the cost empty before ordering.
- Part sale with an ordered part: Part sales → New, add the part with the vendor and cost, authorize, order.
- Saved vendor invoice: receive the part(s) on Receive Parts (Tasks → Receive tab → tick → Receive, or PO detail → Receive), type the vendor invoice number and click "Receive Parts". Add tax by clicking Tax, freight with "+ Add Freight", charges with "+ Vendor charge".
- Paid / partly paid vendor invoice: record a vendor payment for the full amount / a smaller amount (Partial).
- Vendor invoice in a closed period: save it with an invoice date in a month, then close that month in Accounting Hub.
- Held vendor invoices: "Line cost missing" = receive with a blank cost; "Duplicate invoice number waiting for confirmation" = receive at the second location with a number already saved at the first; "Over the printed total" = confirm a location share with a printed total lower than the shares added together.
- Linked correction waiting for confirmation: on a closed-period invoice, change a cost in Edit Vendor Invoice and click "Save Correction".
- Carrier invoice: on Receive Parts, "+ Record Carrier Invoice" with the carrier vendor, number and amount.
- Quick Receive receipt: Tasks → "Quick Receive", choose the vendor, add parts with "+ Add Part" and destinations.
- Return naming a vendor invoice: open the vendor invoice → "Create Return".
- Core: a part with a core charge received with its core; "core marked Ok" is set on the work order.
- Work order Complete or invoiced: complete it / create its invoice after the part is received. "Require Receiving Parts Before Completion" is a Settings → Work Orders switch.

## Only possible on staging
- The pre-release vendor invoice case (folder "To be Run On Staging"): two vendor invoices with the same number from one vendor must be saved on staging **before** the new receiving release is deployed there (today's app allows them, the new one never merges them). Create them on staging now, note their PO numbers, and run the case once the release is on staging.
- QuickBooks sandbox steps run on staging's sandbox only.

## Not doable by hand
- Making QuickBooks unreachable for ShopView alone (kept as a no-manual case).
- Open API saves (S13-R3, S13-R28, S13-R72 API parts) and the vendor invoice API (S19-R9).
