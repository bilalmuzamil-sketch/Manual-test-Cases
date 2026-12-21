# Setup notes — W3 (Stories 6, 7, 8, 12), 21 Dec 2026

How a tester (or a Claude session) creates each kind of record the W3 drafts need. Sources: PRD v146 (RQ-part1/part2), `build/APP-ACTIONS-PLAYBOOK.md` (PO and receive recipes, lines 415-492), FLOWS.md. Every record carries its case's own name prefix (for example "PR-S6-14 Napa"), so cases never share data.

## Users and roles
- Make each role in Settings → Roles & Permissions, starting from the template role and changing only the rights the case names (reset to template first, Rule 26).
- Full receiving user: 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Part Library and Inventory → Create & Edit', 'See Financial Data'.
- Restricted users named in cases: no 'Vendor and order management → Create & Edit' (missing-vendor and Quick Receive cases); no 'See Financial Data' (financial hiding, Quick Receive cost missing); no 'Work orders → Receive later'; 'Work orders → View' only (Waiting On Parts plain text).
- Technician: a staff member with the Technician switch on, assigned to the work order (playbook: Technician role swap).
- Second users ("… Buyer", "… Second User", "… Tech") sign in in a private browser window so both sessions stay open.

## Settings
- Settings → Work Orders → 'Require Ordering Parts' on: parts pass Auth To Order, then Order puts them on the Receive tab. Off: an approved vendor part goes straight to the Receive tab, and a part with no vendor shows Vendor Missing on Receive (S6-E11, S8-R17).
- Settings → Work Orders → 'Require Receiving Parts Before Completion' on/off (S8-R4, S8-R16).
- Pricing matrix: set one range so $10.00 cost gives $15.00 sell price (Quick Receive cases).
- Vendor tax rate and terms are on the vendor record (0%, 5%, 10%; Net 15, Net 30).

## Records
- **Work order part waiting to be received:** create a work order with a line, add the part with vendor, cost and quantity, approve it, then on Tasks → Auth To Order tick it and click Order (playbook: Request part dialog and Order button). It then shows on Tasks → Receive under its PO.
- **Part with no vendor on the Receive tab:** turn 'Require Ordering Parts' off, add the part with no vendor and approve it.
- **Inventory PO placed:** Parts → Purchase Orders → New PO, choose vendor and Inventory, add the part, Save & Close and place it (or order it from the Tasks Inventory tab).
- **Inventory PO draft with no lines / no vendor:** New PO, Save & Close, confirm Save as Draft (S3-R14).
- **PO with parts from two vendors:** a work order with parts from two vendors ordered one after the other; both go on the work order's PO (one PO per work order, several vendor orders).
- **Packaged part:** on PO detail use Add Part with Package (N items per package).
- **Partly received line:** receive part of the quantity on an earlier vendor invoice.
- **Saved vendor invoice (unpaid / paid):** receive a PO with that vendor invoice number; for paid, record the payment as today.
- **Carrier invoice:** Vendor Invoices → Record Carrier Invoice.
- **Retired part:** retire the inventory part after its PO is placed.
- **Part with a core / environmental fee:** use a part library part that carries a core charge or an environmental fee, as today.
- **Part sale with a vendor part:** create a part sale, add the part with vendor, approve it and order it.
- **Pre-release PO (S6-E3):** staging only — created and placed on staging before the feature is deployed there, with lines from two vendors; take pictures of PO detail and History before deployment (Rules 149, 151). The draft is in "To be Run On Staging".
- **Accounting Hub with Fiscal Period Closure and a closed month (S6-R1 / S13-R32):** a location connected to Accounting Hub with Fiscal Period Closure live and November 2026 closed; normally available only on a staging test client.

## Forcing a failed save (S6-R11, S7, S8)
- Turn off the computer's Wi-Fi (or unplug the cable) just before the save click, then turn it back on before Try Again.
- An availability change (Refresh): a second user receives one of the same lines while the first user's window is open.

## Points the drafts leave to the PO
See `PO-QUESTIONS-W3.md`: W3-Q6 (how to make a split supplier line and move a line to another job) and W3-Q8 (how to cause a vendor/location mismatch) are needed before those held drafts can be set up.
