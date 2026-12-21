# Setup notes — W7 (Stories 16-19), 21 Dec 2026

Feature squad: PO and Receiving. How a tester makes each kind of record the W7 drafts need. Sources: PRD v146 (via `requirements/RQ-part*.md`), `build/APP-ACTIONS-PLAYBOOK.md` (§G roles, §T QuickBooks sandboxes, routes table), `v1-baseline/V1-BASELINE.md`. No secrets here; logins stay in /tmp.

## Users and roles (every Story 16 case, and the Retry permission cases)
- Settings → Roles & Permissions → pencil on a role → Edit Role (boards 13.1/13.2). "Reset To Template" puts a role back to its template (playbook §G).
- Make one role per case where the case names it ("PR-S16-29 Role"), tick exactly the permissions in the case's first precondition, and give a test user only that role. Rule 26: reset shared roles before permission checks.
- Permission names used (PRD wording): Vendor and order management → View / Create & Edit / Delete; Work orders → Order parts; Work orders → Receive later; Part sales → Create & Edit; Part Library and Inventory → View / Create & Edit; See Financial Data; Accounting → Accounting settings.
- Two-browser cases (PR-S16-29, PR-S16-30): the admin edits the role in a second browser (or a private window) while the test user keeps the screen open.
- PR-S16-26 needs a second location the test user cannot access (users' location access is set on the user).
- PR-S18-18 and PR-S18-19 need a user with the Accounting Hub right to close periods (Fiscal Period Closure). Use an admin of the Accounting Hub client.

## Purchasing records
- Vendor: Supply Chain › Vendors (create, name it as the case says). For QuickBooks cases the vendor must also exist (or sync) in the QuickBooks test company.
- Placed inventory PO: Supply Chain › Purchase Orders › New PO, choose the vendor, add the part and cost, place it (Order). Draft PO: save as draft without placing.
- Work-order part on a placed PO: create the work order, add a job line with the part, choose the vendor, approve the line, then Order it on Tasks (Auth To Order tab) or on the work order. Part-sale part: the same on a part sale, authorized.
- Partly received line: receive fewer than ordered once (Receive Parts, Qty Received).
- Vendor invoice: made by receiving with a "Vendor Invoice #". A held vendor invoice for "Line cost missing": receive with the Cost box blank. A paid vendor invoice (PR-S17-15): pay its bill in the QuickBooks test company with Pay bills and wait for the Status column to show Paid; if the shop records vendor payments in ShopView instead, use that.
- Duplicate number held vendor invoice (PR-S17-12, PR-S18-19): save the same vendor and number at a second location of the same books.
- Cost changed after placement (PR-S16-31): change the line cost on PO detail or on the Tasks Receive tab row and Save.
- Alternate part number (PR-S16-28): an admin with Part Library and Inventory › Create & Edit links it in the Part Library and confirms with "Save Link".

## QuickBooks client (Story 17, PR-S18-09/10/12/16/17)
- QA sites qb / qb1 / qb2 use the QuickBooks sandbox companies "QA", "QA 1", "QA 2" (US or CA by the location's country); staging location Heavy Duty - 9919 uses the sandbox "STAGING Canada" on sandbox.qbo.intuit.com (playbook §T).
- Mappings: Administration › Integrations › QuickBooks (route /administration/quickbooks), Accounts section. Unmap the Freight account or the Other Vendor Charges row for the "not mapped" cases and map them again afterwards (shared setting; tell other testers before changing it).
- Find a bill in QuickBooks with the search box (bill number) or Expenses › Vendors › the vendor.
- Two locations on one QuickBooks company (PR-S17-12): use two QA locations that share a sandbox company.
- Today the QB Unexported list is Reports › "QB Unexported"; after release it is the Export filter on Vendor Invoices (S13-R23).

## Accounting Hub client (Story 18, PR-S19-10)
- Use a test location whose books are in Accounting Hub. Accounting settings holds the Freight account and Other Vendor Charges (board 5.5). Clear the Freight account (or Other Vendor Charges) for the hold cases and set it back afterwards.
- Fiscal Period Closure must be live for PR-S18-18, -19, -21, -24, -28; close October 2026 (or the month the case names) first.
- Bills are read in Accounting Hub (the PRD calls its page "Edit Bill").

## Only on staging (folder "To be Run On Staging", Rules 149/151)
- PR-S17-18, PR-S17-19, PR-S18-26 need a vendor invoice saved and exported **before** the feature reaches staging. Make it on staging before the deploy, screenshot the vendor invoice and its QuickBooks / Accounting Hub bill, and check again after the deploy with the same user, location and browser time zone.

## Not doable by hand (kept as AUTOMATION HOLD)
- Story 19 Open API reads (PR-S19-01 to PR-S19-09): need an API tool and the SV-14670 field names.
- Lost QuickBooks reply (PR-S17-13, PR-S17-23) and Accounting Hub onboarding/replay (PR-S18-30): need a developer.
