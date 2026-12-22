# Setup file — PO and Receiving (feature squad "PO and Receiving"), 21 Dec 2026

**For Claude sessions and the coordinator. Manual testers read only the case; they never need this file.** No secrets: sign-in details stay
outside the repository (in /tmp only, Rule 82). One section per kind of record. Merged from the nine workers' setup notes
(`drafts/SETUP-NOTES-W1.md` … `W8.md`; W9, the design worker, wrote none) — **every worker's notes are also kept word for word in Appendix A**,
so nothing is lost; where the two differ, the merged sections below are the current text (question numbers now follow
`PO-QUESTIONS-ALL-2026-12-21.md`).

Sources: PRD v146 (`sources/CONFLUENCE-943128585-v146-read-2026-12-21.md`, via `requirements/RQ-part1..3.md`), the V2 design
(`design-2026-12-21/`), `v1-baseline/V1-BASELINE.md`, `build/APP-ACTIONS-PLAYBOOK.md`. **No QA build of this feature exists yet**: no recipe here
was run against a PO and Receiving build. Labels new in this feature come from the PRD and the design; anything marked **to confirm** must be
confirmed on the first build (it never changes an expected result — Rule 57).

---

## 1. Naming every record

- Every record a case uses starts with the case's own prefix: the key without zero padding (key PR-S1-03 → "PR-S1-3 Vendor", part number
  "PR-S1-3-HOSE", description "PR-S1-3 Hose"). Split cases take a letter (PR-INV-4b, PR-INV-4c …); W8 part numbers drop the dashes
  (PRINV4B-…); vendor invoice numbers are the prefix plus -1, -2.
- Typing the prefix in Tasks Search lists only that case's records. Every record is made fresh for its case (Rule 137): no case uses another's data.
- Throwaway data also carries `ZZAUTOTEST` where a free note field exists. PO, work order and part sale numbers are given by the app: write
  them down when made.

## 2. Users, roles and permissions

- **Where:** Settings → "Roles & Permissions" (App Settings group, playbook routes table) → "Create Custom Role", or the pencil on a role →
  Edit Role (design boards 13.1/13.2). "Reset To Template" puts a role back to its template (playbook §G). Give a user the role in
  Settings → "Staff". Reset shared roles before any permission check (Rule 26).
- **One role per distinct sign-in line**, named after the case's prefix ("PR-S16-29 Role", "PR-INV-51 Receiver"), with exactly the rights in the
  case's first precondition, so a missing or extra right cannot leak between cases (Rule 117, seventeenth amendment).
- **Permission names used (PRD wording):** Vendor and order management → View / Create & Edit / Delete · Part Library and Inventory → View /
  Create & Edit / Delete · See Financial Data · Work orders → View / Create & Edit / Order parts / Pick parts / Receive later / Delete · Work order lines →
  Create & Edit · Part sales → Create & Edit · Invoicing & payments → View / Create & Edit · View History Logs · Settings → App Settings · Settings — Data Import ·
  Accounting → Accounting settings · Reports and Audit Logs access where named.
- **Today's coupling:** turning on "Order parts" also turns on See Financial Data (W8 PR-INV-016). For a case that says the user does **not**
  have See Financial Data, use a role without Order parts.
- **Rights that need other rights (role editor today, ShopView develop 9bacf397; checked 22 Dec 2026, every case's sign-in line now follows
  these):** "Order parts", "Pick parts" and "Receive later" can be ticked only while Work orders → View (or Create & Edit / Delete) is on;
  Part sales and Invoicing & payments rights cannot be on without See Financial Data. What each screen needs: the work order **Parts** tab =
  Order parts + See Financial Data + Work orders → View; the **Finance** tab (work order or part sale) = Invoicing & payments → View + See
  Financial Data; **"Create invoice"** = Invoicing & payments → Create & Edit + See Financial Data; **"Reopen Work Order"** (Finance tab ⋮ menu)
  = Work orders → Delete; a line's **"Pick"** = Pick parts; **Tasks** = Part Library and Inventory → View or Vendor and order management → View
  (S16-R11); a **PO** or the Purchase Orders list = Vendor and order management → View (S16-R1); **Part History** = View History Logs.
- **View History Logs is hidden in the role editor today** (the toggle is commented out; a role that already has it keeps it). PR-S15-26 and
  PR-INV-003 now say so in their preconditions (decision B3, 22 Dec 2026): sign in with a role that already has View History Logs, for example
  the built-in Admin role (it has every right those two cases list). Never drop the right.
- **No See Financial Data with "Order parts" or invoicing rights (22 Dec 2026):** the role editor turns See Financial Data on with Order parts
  (SV-8176) and clears Part sales / Invoicing & payments without it, so PR-INV-051, PR-INV-051-2, PR-S6-53, PR-S6-78, PR-S16-17, PR-S16-18,
  PR-S16-34 and PR-S9-58 are held on PO question 116 until the PO says which role to use. PR-S3-15 no longer has Order parts (decision B2).
- **Navigation:** Purchase Orders, Vendor Invoices, Returns and Vendors sit under "Supply Chain" in the Parts left navigation (top menu
  "Parts"); there is no "Parts → Vendors → Purchase Orders" path (fixed in 74 cases on 22 Dec 2026).
- **Full receiving user:** Vendor and order management → Create & Edit, Work orders → Create & Edit, Work orders → Order parts, Part Library
  and Inventory → Create & Edit, See Financial Data.
- **Restricted users named in cases:** no Vendor and order management → Create & Edit (missing-vendor and Quick Receive cases); no See
  Financial Data (financial hiding, Quick Receive cost missing); no Work orders → Receive later; Work orders → View only (Waiting On Parts
  shows as plain text).
- **Technician:** a staff member with the Technician switch on, assigned to the work order (playbook: Technician role swap).
- **Second user / two browsers** (PR-S1-125, PR-S1-126, PR-S2-07, PR-S2-08, PR-S2-12, PR-S3-21, PR-S3-22, PR-S5-18, PR-S16-29, PR-S16-30 and
  any "… Buyer", "… Second User", "… Tech"): a second user with the named role signed in in a second browser profile or a private window, so
  both sessions stay open. In PR-S16-29/30 the admin edits the role in the second browser while the test user keeps the screen open.
- **Location access** is set on the user (Settings → Staff). PR-S16-26 needs a second location the user cannot access; PR-S14-34 and
  PR-S15-04 need access to one location only. Playbook: a single-location user lists exactly one workplace; use a fresh browser profile,
  because a reused profile keeps the previous user's column choices.
- **Accounting Hub period closer** (PR-S18-18, PR-S18-19): a user with the Accounting Hub right to close periods (Fiscal Period Closure) —
  an admin of the Accounting Hub client.

## 3. Locations and accounts

- **Default staging test location:** Staging Heavy Duty - 9919 (playbook §T); its QuickBooks sandbox is "STAGING Canada" on
  sandbox.qbo.intuit.com. QA sites qb / qb1 / qb2 use the sandbox companies "QA", "QA 1", "QA 2" (US or CA by the location's country).
- **Locations page:** Settings → Locations (App Settings group; route `/administration/locations`, playbook routes table).
  **Adding a new location: the playbook and the V1 baseline hold no recipe for creating one — the button and fields are to confirm on the
  first build.** Until then, prefer an existing second location of the test company.
- **"New location" / "location used only for this test"** (PR-S1-141, PR-S2-44, PR-S3-31, PR-S3-32): a location with no records (no Draft
  PO, no PO flagged Parts Missing), so lists and the Drafts count start empty. Needs a location created for the test (see above).
- **Two locations on one company's books** (Story 13, PR-S14-34/35, PR-S15-04, PR-S15-28, PR-S17-12, PR-S18-19, PR-INV-009-2, PR-INV-088):
  locations of one company that share accounting (the same QuickBooks company or the same Accounting Hub books). Set the tester's role at each
  location as the case says ("at both locations" / "at the first location only"). One catalog part stocked at both: create the inventory part
  at each location with the same part number.
- **Second company** (PR-S14-35): any other test company account; only a part numbered like the alternate is needed there.
- **No accounting connection:** a location with neither QuickBooks nor Accounting Hub — a vendor invoice counts as posted when saved with no
  hold, and no alert or export appears.
- **Change the active location (Claude session):** see the playbook "Change active workplace/location" recipe; on qb avoid it (playbook note).

## 4. Shared settings (every case names its own as a "Make sure …" precondition; set before the case, turn back after)

| Setting | Where | Used by |
|---|---|---|
| Require Ordering Parts on / off | Settings → Work Orders | on: most cases (parts wait on Auth To Order). Off: PR-S1-06, PR-S1-07, PR-S1-37, S15-R32 staging case; off also sends an approved vendor part straight to Receive, and a part with no vendor shows Vendor Missing (S6-E11, S8-R17) |
| Require Receiving Parts Before Completion on / off | Settings → Work Orders | off where a work order is invoiced with a part still on order (PR-S1-14, PR-S1-15, PR-S2-23, PR-S2-24, PR-S5-14/15/27, PR-S14-06/07/17/18, PR-INV-021, -040-3, -041-3); on for Receive Later (PR-S15-31, PR-S15-S10) and PR-INV-041-4, -093 (S8-R4, S8-R16) |
| Require Picking Inventory Parts | Settings → Work Orders | on: PR-INV-005, -005-2, -094, -095, PR-D-84 |
| Alternate purchase order numbering (new, off by default, design 2.4) | Settings → Work Orders | PR-S3-25, PR-S3-28 (on), PR-S3-29 (off), PR-S3-30 (held), PR-S15-S07 |
| Internal Work Orders | Settings → Work Orders | internal work order cases |
| Default pricing matrix | Settings → PARTS → Pricing → "Pricing Matrices" → "Edit Price Matrix" | one row Min Cost $0.00, Max Cost $1,000.00, Markup % 50 (W4); $120.00 cost → 50% markup (PR-S1-70, PR-S1-71); one range so $10.00 cost gives $15.00 sell price (Quick Receive cases) |
| Category pricing matrix | the category's pricing matrix choice | PR-S9-17 — route **to confirm** |
| Fixed Sell Price | Settings → PARTS → Pricing → "Fixed Rules", or the part's Fixed Sell Price field | W4 pricing cases |
| Fixed Line Total / Fixed Labor | on the job line, as today | W4 |
| Location sales tax | the location's tax rate (8% or 0% as the case says); parts taxable | W4 |
| Shop supplies and percentage fees | location fee settings (5% shop supplies; a 10%-of-grand-total fee) | PR-S11-26 to PR-S11-28 — route **to confirm** |
| Card processing fee | the location's card payment settings (3%) | route **to confirm** |
| Bookkeeping on / off | the location's QuickBooks connection settings | PR-INV-081 (off) |

## 5. Vendors and carriers

- Parts → Vendors → Vendors tab → "New Vendor" → name "<prefix> Vendor" (and default tax, credit terms Net 7 / 15 / 30, tax rate 0% / 5% / 10%
  where the case gives them) → "Save & Close" (playbook line 1781; S10-R25; design 18.2–18.5).
- Email cases: give the vendor an email address you can read.
- Carrier: a vendor made with New Vendor and used as the carrier (PR-INV-052 makes "PR-INV-52 Carrier").
- QuickBooks cases: the vendor must exist (or sync) in the QuickBooks test company and be matched to a QuickBooks vendor before receiving (PR-INV-078).

## 6. Customers

- Create the customer named in the case ("<prefix> Customer", "<prefix> Buyer") when making the work order or part sale.
- Internal customer: Edit Customer → tick "Internal customer" (with the Internal Work Orders setting on).

## 7. Inventory and catalog parts

- **New inventory part:** Parts → Inventory → "New Inventory Part" (needs Part Library and Inventory → Create & Edit) → part number,
  description, cost, default bin, Min/Max, vendor, category, Fixed Sell Price → "Save & Close". Edit later in Edit Inventory Part.
- **Starting Total Qty at a known Avg Cost:** receive that quantity at that cost on an earlier inventory PO / its own vendor invoice (for
  example 4 at $10.00 gives Avg Cost $10.00).
- **Catalog part with no stock:** create it in Inventory, then delete it in Parts → Inventory (playbook §S). Parts → Catalog (Part Library) is
  read-only without Create & Edit.
- **Inactive part:** turn the part's active switch off; it then lists on the Inactive tab. **Untracked at this location:** tracking off for
  the location (Part Lifecycle keeps Min/Max/bin). **Retired part:** retire it after its PO is placed.
- **Under-supplied part** (PR-S15-20, PR-S5-48/49): tracked, Min 2 Max 4 quantity 0 (or Min 4 Max 10 Total Qty 1, vendor set); it shows on
  the Tasks Inventory tab (S2-R20); order it from there.
- **Negative Total Qty** (PR-S2-26): put the part on an approved work order line and pick it while its bin quantity is 0.
- **Package size:** Items Per Package 12 on the part (PR-S2-56); on PO detail, Add Part with "Package" on and N items per package.
- **Core charge / environmental fee:** use a Part Library part that carries a core charge or an environmental fee, as today; "core marked Ok"
  is set on the work order.
- **Alternate part number:** Parts → Inventory → click the blue part number → "Part Numbers" dialog → type in "Alternate or superseded part
  number" → "Add Number" → "Save Link" (admin with Part Library and Inventory → Create & Edit). "Set as Current" on a row changes the Current
  number (design 12.2–12.4).
- **Pick an inventory part:** with Require Picking Inventory Parts on, the line's part shows "In Stock" and a "Pick" button; click "Pick".
- **Import file** (PR-S14-41): Settings → Imports → Inventory (permission Settings — Data Import); download today's template, fill two rows.

## 8. Work orders, lines and work-order parts

- **Work order:** Work Orders → New → customer "<prefix> Customer" → any asset → Save. **Estimate:** a work order in Estimate status
  (playbook line 1465).
- **Line:** Lines → New Line (name it as the case says). "Approved": the line's Approve button. "Waiting for approval": leave "Line Approved"
  unchecked. "Declined": the line's decline action. "Completed line": the line's complete action ("Lines" tab → "Complete").
- **Part on a line:** line ⋮ → Request part / Add Part (or + Add Part under the line): part number, description, quantity, vendor, cost, sell
  price as the case says. **Requested vs Quoted:** a part on an unapproved line is Requested while it lacks a description, quantity or sell
  price, and Quoted once it has all three ($0.00 sell price counts) (S1-R17). "With no cost" = leave the cost empty before ordering.
- **Ordered:** with Require Ordering Parts on, the part's blue "Order" button on the work order (S4-R15), or tick it on Tasks → Auth To Order
  and click "Order". It then shows Awaiting, is on the Tasks Receive tab under its PO, and shows "Ordered" on Parts → Purchase Orders. The PO
  is the work order's PO (one PO per work order, several vendor orders).
- **Parts from two vendors on one PO:** two approved parts with different vendors on one work order, each ordered with its Order button.
- **Line's approval taken back after ordering** (PR-S5-22, -23, -45, -46): order on an approved line, then use the line's action that removes
  its approval (S1-R29 keeps the placed part on Receive). Build Verification confirms the control's label.
- **Inspection on the line** (PR-S5-33): add an inspection to the line before ordering.
- **Complete (not invoiced):** with Require Receiving Parts Before Completion off, complete the work order. With it on and a part not
  received, the work order is not completed.
- **Invoice a work order:** work order → Finance tab → "Create invoice" (needs Invoicing & payments → Create & Edit and See Financial Data;
  every part needs a part number and the Review step done — playbook). **Reverse:** Finance tab → invoice ⋮ → Reverse. **Invoiced and paid:**
  record a full payment.
- **Delete a work order** (PR-S5-28): needs Work orders → Delete; a completed work order must be uncompleted first (playbook).
- **Internal work order:** Settings → Work Orders → "Internal Work Orders" on; internal customer; New Work Order for that customer. Close and
  reopen from the Finance tab (S14-R1).
- **No Charge work order:** tick "No Charge" and choose a Category (or "Convert to No Charge"). **No-charge line:** line ⋮ → "Mark as No Charge".
- **Receive Later:** role needs Work orders → Receive later and the setting on; the caret on the work order part's "Receive" button →
  "Receive Later" (V1 baseline; the permission keeps its lower-case name, the button reads "Receive Later").
- **Reorder after invoicing:** on the PO, Cancel the part (it goes to Tasks › Auth To Order), then "Order" it again (S5-R24).
- **Part with no part number** (PR-INV-090): a vendor part with only a description.

## 9. Part sales

- Parts → Part Sales → New → customer "<prefix> Buyer" → add the vendor part → authorize → order it from Tasks → Auth To Order (or its Order
  button). "Not invoiced" = do not create its invoice. Invoice with a part still on order: invoice the part sale (S8-R17 allows it). Mark
  Complete where named.

## 10. Purchase orders

| PO state | How to make it |
|---|---|
| Placed inventory PO | Parts → Purchase Orders → "New PO" → choose the vendor → part line with Destination Inventory, quantity and cost → "Add" → "Save & Close" / place it (Order) (S6-R15, S3-R14); or order from the Tasks Inventory tab |
| Draft PO with lines | New PO → vendor → part line → "Add" → "Save & Close" → "Save as Draft" |
| Reserved empty Draft (no vendor, no lines) | New PO → "Save & Close" → confirm "Save as Draft" (S3-R15); write down the number |
| Draft, no vendor, one line | as above, typing the part and quantity in the first line and clicking "Add" before Save & Close (a typed line is in the PO only after "Add": the line moves into the parts table below the line fields) |
| Draft with a vendor, no lines | reserve, open it, choose a vendor |
| Draft line on a placed PO | PO detail → "Add Part" (new lines are Draft, S2-R4); "Order" beside the vendor order places them |
| Work-order PO with Draft vendor orders only (PR-S4-21) | on a work order with an existing PO, Add Part on PO detail with the work order as Destination, once per vendor; do not click Order |
| Phone order with "Parts Missing" (PR-S15-16, W2) | reserve a Draft → choose a vendor → type the time in "Phoned in at" (09:00 where named) → "Order" with no lines (S4-R13); add lines later with Add Part; do not click "Order Details Complete" unless the case says so |
| PO with no vendor | create the inventory PO without choosing a vendor |
| Cancelled line (PR-S14-08) | PO detail → "Cancel" on the line → confirm "Cancel" in "Cancel the [N] [part] not yet received?" (S5-R5) |
| Cost changed after placement (PR-S16-31) | change the line cost on PO detail or the Tasks Receive row and Save |
| Fully received PO | receive every unit; it leaves the Purchase Orders list (S15-R28) — find it with the global search by its number |
| "Freight Hold" PO (PR-S3-37) | a staging company on Accounting Hub with no Freight account; receive an inventory PO with freight $25.00 so its vendor invoice is held (S18-R5). Never change a real company's accounting settings |
| PO with 55+ history events (PR-S15-35) | inventory PO with 30 lines added one by one, then ordered |
| List Audit Log with 55+ events (PR-S15-39) | create and order POs at the location until the Audit Log passes 55 events |
| Legacy multi-vendor PO | staging only, made before deployment (section 17) |

## 11. Receiving and vendor invoices

- **Receive Parts:** from a PO row "Receive", from PO detail "Receive", from the work order part's "Receive", or Tasks → Receive tab → tick →
  "Receive" in the black bar (several POs from one vendor in one receipt). "Receive Parts" opens (S6-R25): set Qty Received, type "Vendor
  Invoice #", "Invoice Date", click "Receive Parts (1)". Partly received = fewer than ordered.
- **Bulk receive page:** Parts → Purchase Orders → tick the PO → "Receive Selected"; its save button keeps today's name — **to confirm** (PR-S9-22).
- **Tax / freight / charges on a receipt:** click Tax; "+ Add Freight" → amount → Split evenly / Don't split → optionally tick "Charge freight
  to customers" → "Add Freight" (S10-R1, S10-R17); "+ Vendor charge".
- **Blank cost:** receive with the Cost box empty → saves with the amber "Cost missing" hint (S13-R70) and the vendor invoice shows "Needs
  Export Review".
- **Quick Receive:** Tasks toolbar (or Inventory page) → "Quick Receive" → vendor → "+ Add Part" with destinations; cost-missing case: a user
  without See Financial Data (S6-R42, S6-R50).
- **Carrier invoice:** on Receive Parts "+ Record Carrier Invoice" (carrier vendor, number, amount → "Save Carrier Invoice"), or Vendor
  Invoices → "Record Carrier Invoice".
- **Paid / partly paid:** record a vendor payment for the full / a smaller amount (Vendor Invoices row ⋮ → payment action; needs Vendor and order
  management → Create & Edit; playbook §O6 four payment states). QuickBooks-paid (PR-S17-15): pay the bill in the QuickBooks test company with
  Pay bills and wait for Status = Paid.
- **Corrections:** vendor invoice → "Edit Vendor Invoice" → change cost or Qty Received → "Save Vendor Invoice" (unpaid, open period) or
  "Save Correction" (paid, partly paid or closed period) (S9-R18, S13-R16, S13-R61). Cost edit after some units were used (PR-INV-048-2):
  receive 4 at $10.00, pick 2 onto a work order, then change the cost to $12.00.
- **Held vendor invoices:** "Line cost missing" = blank cost; "Duplicate invoice number waiting for confirmation" = the same vendor and number
  saved at a second location of the same books (PR-S17-12, PR-S18-19, PR-S15-28 "Not A Separate Vendor Invoice" from the row ⋮); "Over the
  printed total" = confirm a location share with a printed total lower than the shares added together.
- **Linked correction waiting for confirmation:** on a closed-period invoice, change a cost in Edit Vendor Invoice and click "Save Correction".
- **Vendor invoice to delete** (PR-S15-27): unpaid, open period, no payment, credit or return; needs Vendor and order management → Delete (S13-R57).

## 12. Returns and credits

- **Return:** vendor invoice → "Create Return" → the part → "Qty To Return" (→ "Restocking Fee" where named, PR-INV-096: read subtotal, tax
  and total before saving) → save, then complete the return.
- **Vendor credit:** Returns → "Credits" tab → "Create Credit" → credit memo number and amount.

## 13. Freight

- On a receipt: "+ Add Freight" (section 11). A work order with a Freight line: receive its parts with freight split evenly and "Charge
  freight to customers" ticked.

## 14. QuickBooks

- Mappings: Administration → Integrations → QuickBooks (route `/administration/quickbooks`): Accounts section "Freight account" row (S10-R6);
  "Freight Item" row in Fees & Discounts Items after "Discount Item" (S11-R22); "Other Vendor Charges". Unmap for the "not mapped" cases, map
  again afterwards (shared — tell other testers first). Unmapping cannot be done through the API (playbook).
- Find a bill in QuickBooks with the search box (bill number) or Expenses › Vendors › the vendor.
- "Books closed through 11/30/2026": in QuickBooks, Settings → Account and settings → Advanced → Close the books.
- Today the QB Unexported list is Reports › "QB Unexported"; after release it is the Export filter on Vendor Invoices (S13-R23).
- QuickBooks sandbox steps run on staging's sandbox only.

## 15. Accounting Hub

- A test location whose books are in Accounting Hub. Accounting settings hold "Freight account", "Freight income" and Other Vendor Charges
  (S10-R6, S11-R21, board 5.5). Clear one for the hold cases and set it back afterwards.
- Fiscal Period Closure must be live for the closed-period cases (PR-S18-18, -19, -21, -24, -28, S6-R1/S13-R32, Story 13): close the month the
  case names (October or November 2026) from the Accounting Hub period screen with an accounting administrator. Normally available only on a
  staging test client.
- Bills are read in Accounting Hub (the PRD calls the page "Edit Bill"); the invoice and bill posting view route is **to confirm**
  (PR-S10-23, PR-S11-36, PR-S11-37).

## 16. Failures, timing and network off

- **Network off:** open the screen and the dialog first, switch off Wi-Fi or pull the cable (a Claude session: the browser's offline mode)
  just before the save click, read the message, switch the network back on, click "Try Again". Used by PR-S3-19, -20, -30, PR-S4-22, -27,
  -28, PR-S5-40, PR-S5-55…58 and the Story 6–8 save failures (S6-R11).
- **Availability change (Refresh):** a second user receives one of the same lines while the first user's window is open.
- **Time zone:** cases with dates run around midday (10:00–14:00) at the location's local time, with the computer's time zone set to the
  location's time zone, and name the time zone (Rule 141). PR-INV-036 deliberately sets the computer one day ahead (location
  America/Denver, computer Asia/Karachi, 00:00–11:00 Karachi time) with a midday control vendor invoice PR-INV-36-C.
- **Advance data (Overdue, PR-S1-34 … PR-S1-41):** order the parts 10, 11 or 21 calendar days before the test day, counted in the location's
  time zone; PR-S1-36 also needs the line approved 12 days ahead and ordered 3 days ahead. They cannot be back-dated from the screens.
- **Large data:** PR-S1-43, -44, -46: 51 work orders (or 50 vendors and 51 work orders) — make them with the seeding kit
  (`build/skills/20-FEATURE-DATA-SEEDING.md`, `scaffold_seeding.py po-receiving "PO and Receiving"`). PR-S1-45, PR-S2-60: one work order with
  60 part lines. PR-S1-68, PR-S2-46: 30 lines.

## 17. Only on staging (folder "To be Run On Staging", Rules 149 and 151)

On staging the deployment day plays the release day (no feature flag). **The coordinator or a Claude session — not the tester — creates these
records on staging BEFORE the feature is deployed there, signs in as the named user at one fixed location with a recorded app time-zone setting
and computer time zone, takes the "before" screenshots named in each case and attaches them** (Rule 151 amendment). After deployment the same
user, location and time zones are used for the "after" side. Name the location's time zone in the run notes (Rule 141).

| Case | Create before deployment | "Before" picture |
|---|---|---|
| PR-S1-42 | a work order part ordered at least 11 days before the deployment and still waiting (release-day Overdue clock, S15-R10) | record numbers |
| PR-S1-53 | two parts put on Auth To Order before the deployment, updated at known different times (release-time sort, S1-R24) | Auth To Order tab |
| PR-S1-133 | a part ordered by user "PR-S1-133 Orderer" before the deployment, plus a part never quoted, ordered or received (assignee back-fill, S1-R22) | record numbers |
| PR-S1-139 | note the deployment date (New pill, S1-R41; held on a PO question) | — |
| PR-S5-42 | work order and PO with one line received and one ordered, not received, still open on deployment day (S15-R31) | — |
| PR-S6 pre-release PO (S6-E3) | a placed PO with lines from two vendors | PO detail and History |
| PR-S9-50 to PR-S9-54 | two work-order POs from the same vendor received separately under one vendor invoice number (today saves one per PO); PR-S9-53: second saved a day later with a later invoice date; PR-S9-54: both paid in full | — |
| Story 13 pre-release case | two vendor invoices with the same number from one vendor; note their PO numbers | — |
| PR-S17-18, PR-S17-19, PR-S18-26 | a vendor invoice saved and exported | the vendor invoice and its QuickBooks / Accounting Hub bill |
| PR-S15-S01 … S17 | see the table below (W6) | as listed |
| W8 "what must not change" (46 cases) | see the table below (W8) | as listed |

Timing: PR-S15-S04 needs a record at least 11 days old on deployment day (create early); PR-S15-S05 runs on the 11th calendar day after
deployment (location time zone).

### W6 staging cases (Stories 14–15)

| Case | Create before deployment | "Before" picture |
|---|---|---|
| PR-S15-S01 | Fully received inventory PO; note its number | none needed |
| PR-S15-S02 | Open inventory PO (quantity 3, not received) | PO detail |
| PR-S15-S03 | Work order with an ordered, unreceived part; note the PO number | PO detail |
| PR-S15-S04 | Work order whose part was ordered **at least 11 days before deployment**; run on the deployment day | none |
| PR-S15-S05 | Work order with an ordered, unreceived part; run on the **11th calendar day after deployment** (location time zone) | none |
| PR-S15-S06 | With Require Ordering Parts off: open part sale with an unordered vendor part | the part sale |
| PR-S15-S07 | Two inventory POs for two vendors; note numbers | Purchase Orders list |
| PR-S15-S08 | Two vendor invoices sent to the QuickBooks test company, one whose bill number has a suffix such as -1 | both bills in QuickBooks |
| PR-S15-S09 | One vendor invoice sent to Accounting Hub | the bill in Accounting Hub |
| PR-S15-S10 | Work order with Receive Later used | the work order |
| PR-S15-S11 / S12 / S13 | One open PO each with an unreceived work-order / part-sale / inventory line | none |
| PR-S15-S14 | Inventory PO with one received and one unreceived line | none |
| PR-S15-S15 | Work order whose PO holds lines from two vendors (legacy multi-vendor PO); note the number | PO detail |
| PR-S15-S16 | Fully received inventory PO with its vendor invoice | PO detail |
| PR-S15-S17 | Work order with two POs for the same vendor (older and newer) | none |

### W8 staging cases ("what must not change") — 46 drafts

| Draft | Title | Pre-release records and "before" screenshots |
|---|---|---|
| PR-INV-002 | Inventory Under-supplied filter lists the same parts as before | Have two inventory parts created on staging for this test before the deployment: "PR-INV-2 Low Filter" (part number PRINV2-LOW) with Total Qty 1 and a minimum of 4, and "PR-INV-2 Full Filter" (part number PRINV2-FULL) with Total Qty 10 and a minimum of 4. Neither has been received or sold since the "before" screenshot. |
| PR-INV-003-2 | Part History page keeps the same layout and entry names | Have an inventory part created on staging for this test before the deployment, "PR-INV-3b Air Filter" (part number PRINV3B-AF), received before the deployment on vendor invoice PR-INV-3b-1 (quantity 4, cost $6.00). Nothing else has happened to it since. |
| PR-INV-008 | PO numbers given before the deployment stay the same after it | Have two POs created on staging for this test before the deployment: the PO of a work order for the customer "PR-INV-8 Customer" (its number is the work order's number) and an inventory PO for the vendor "PR-INV-8 Vendor". Both are still open. The "before" screenshot of the Purchase Orders list shows both numbers. |
| PR-INV-009 | Inventory PO numbers keep their own series at each location | Have a vendor created for this test, "PR-INV-9 Vendor", and an inventory part "PR-INV-9 Clamp" (part number PRINV9-CL, cost $2.00) at the location you work at. The "before" screenshot shows the number of the inventory PO made at the location you work at just before the deployment. |
| PR-INV-009-2 | Inventory PO numbers keep their own series at the second location | Work at a second location of this account (not the first location used by this test); the attached "before" screenshot was taken there. Have a vendor created for this test, "PR-INV-9b Vendor", and an inventory part "PR-INV-9b Clamp" (part number PRINV9B-CL, cost $2.00) at the second location. The "before" screenshot shows the number of the inventory PO made at the second location just before the deployment. |
| PR-INV-014-3 | Without Order parts the work-order Order control stays as before | Make sure Settings → Work Orders → 'Require Ordering Parts' is on. Have a work order created on staging for this test before the deployment, for the customer "PR-INV-14c Customer", with one approved line holding the vendor part "PR-INV-14c Pad" (part number PRINV14C-PAD, vendor "PR-INV-14c Vendor") in Auth To Order. Nothing has changed on it since. |
| PR-INV-015 | Ordering a part on an unapproved line is refused as before | Make sure Settings → Work Orders → 'Require Ordering Parts' is on. Have a work order created on staging for this test before the deployment, for the customer "PR-INV-15 Customer", with two lines: an estimate line, not approved, holding the vendor part "PR-INV-15 Strut" (part number PRINV15-STR, vendor "PR-INV-15 Vendor"), and an approved line holding the vendor part "PR-INV-15 Mount" (part number PRINV15-MNT, vendor "PR-INV-15 Vendor") in Auth To Order. The "before" screenshot shows both rows. Nothing has changed on it since. |
| PR-INV-016 | Turning on Order parts in a role still turns on See Financial Data | The "before" screenshot shows a new custom role right after "Order parts" was turned on in its Work orders section. |
| PR-INV-017-2 | A work order with received parts still cannot be deleted | Have a work order created on staging for this test before the deployment, for the customer "PR-INV-17b Customer", with the vendor part "PR-INV-17b Pump" (part number PRINV17B-PMP, vendor "PR-INV-17b Vendor", quantity 1) received on vendor invoice PR-INV-17b-1 and not returned. The "before" screenshot shows the message after trying to delete it. |
| PR-INV-021 | An invoiced work order's part quantity still cannot be changed | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off. Have a work order created on staging for this test before the deployment, for the customer "PR-INV-21 Customer", with one approved line holding the vendor part "PR-INV-21 Hose" (part number PRINV21-HSE, vendor "PR-INV-21 Vendor", quantity 2) ordered and not received; the work order is completed and invoiced. The "before" screenshot shows the try to change the quantity. |
| PR-INV-022 | Returns tab and Create Return page keep their layout and fields | Have a vendor invoice received on staging for this test before the deployment, PR-INV-22-1 from "PR-INV-22 Vendor", with the inventory part "PR-INV-22 Filter" (part number PRINV22-FLT, quantity 3, cost $8.00). |
| PR-INV-022-2 | Credits tab and Create Credit page keep their layout and fields | Have a vendor credit created on staging for this test before the deployment, PR-INV-22b-C1 from "PR-INV-22b Vendor" for $20.00, not applied. |
| PR-INV-035 | A PO line can still be ordered with a decimal quantity | Have a vendor "PR-INV-35 Vendor" and an inventory part "PR-INV-35 Coolant" (part number PRINV35-CL, cost $12.00) created for this test. The "before" screenshot shows the same steps with quantity 1.3. |
| PR-INV-035-2 | A decimal quantity can still be received and shows on the vendor invoice | Have an inventory PO created for this test for the vendor "PR-INV-35b Vendor", with one placed line: "PR-INV-35b Coolant" (part number PRINV35B-CL), quantity 1.3, cost $12.00. The "before" screenshot shows the vendor invoice page of the same receipt done before the deployment. |
| PR-INV-036 | PO and receipt dates still follow the location's time zone | Set the computer's time zone so its date is one day ahead of the location's local date (location on America/Denver time, computer on Asia/Karachi time, tested between 00:00 and 11:00 Karachi time). The "before" screenshots were taken the same way. Have a vendor "PR-INV-36 Vendor" with credit terms Net 7 and an inventory part "PR-INV-36 Filter" (part number PRINV36-FLT, cost $8.00) created for this test. Have a control vendor invoice for this test, PR-INV-36-C, received at midday location time on an earlier day, so its dates cannot move with the time zone. |
| PR-INV-037 | A PO cost of 1,000 or more keeps its comma grouping | Have a vendor "PR-INV-37 Vendor" and an inventory part "PR-INV-37 Engine" (part number PRINV37-ENG) created for this test. |
| PR-INV-038 | A work-order part with a $0.00 sell price can still be received | Have a work order created for this test for the customer "PR-INV-38 Customer", not invoiced, with the vendor part "PR-INV-38 Bulb" (part number PRINV38-BLB, vendor "PR-INV-38 Vendor", quantity 1, cost $4.00, sell price $0.00) ordered on its PO and not received. |
| PR-INV-040-3 | With Require Receiving off the Receive control stays as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off. Have a work order created for this test for the customer "PR-INV-40c Customer", with the vendor part "PR-INV-40c Pump" (part number PRINV40C-PMP, vendor "PR-INV-40c Vendor", quantity 1) ordered on its PO and not received. |
| PR-INV-041-3 | With Require Receiving off completion works as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off. Have a work order created for this test for the customer "PR-INV-41c Customer", with one approved line, its work done, holding the vendor part "PR-INV-41c Pump" (part number PRINV41C-PMP, vendor "PR-INV-41c Vendor", quantity 1) ordered on its PO and not received. The "before" screenshot shows the screen after clicking "Complete" on the line with the same set-up. |
| PR-INV-041-4 | With Require Receiving on invoicing waits for the receipt as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on. Have a work order created for this test for the customer "PR-INV-41d Customer", with one approved line, its work done, holding the vendor part "PR-INV-41d Pump" (part number PRINV41D-PMP, vendor "PR-INV-41d Vendor", quantity 1) ordered on its PO and not received. |
| PR-INV-049 | Vendor invoices saved before the deployment under one number stay separate | Have two work orders created on staging for this test before the deployment, for the customer "PR-INV-49 Customer", each with one part from "PR-INV-49 Vendor" received under the same vendor invoice number PR-INV-49-1, which saved two vendor invoices (one per work order's PO). The "before" screenshot of the Vendor Invoices list shows both rows. |
| PR-INV-049-2 | Editing an older shared-number vendor invoice without changing its number saves | The "before" screenshot of the screen named in the steps, same user, location and records, taken before deployment. |
| PR-INV-049-3 | Older vendor invoices with -1 and -2 numbers keep their numbers and export rows | Have two vendor invoices received on staging for this test before the deployment from "PR-INV-49c Vendor", numbered PR-INV-49c-88412-1 and PR-INV-49c-88412-2 (one per PO). The "before" screenshots show both rows on the Vendor Invoices list and their rows in the Vendor Bill Export for the same date range. |
| PR-INV-052 | The Vendors page and New Vendor keep their layout and fields | Have a carrier vendor created for this test with New Vendor, "PR-INV-52 Carrier", and a vendor "PR-INV-52 Vendor", both created on staging before the deployment. |
| PR-INV-054-3 | Waiting On Parts column defaults stay as before in both views | The "before" screenshot of the screen named in the steps, same user, location and records, taken before deployment. |
| PR-INV-056 | Vendor Invoices list keeps its Work Order column and other columns | Have vendor invoice PR-INV-56-1 received on staging for this test before the deployment, on the PO of a work order for the customer "PR-INV-56 Customer". Have vendor invoice PR-INV-56-2 received for this test after the deployment, on an inventory PO, with one line's cost left blank, so it shows "Needs Export Review". |
| PR-INV-062 | Received By shows N/A when no receiver is recorded | Have a second vendor invoice, PR-INV-62-2, received in ShopView by a named user for this test. |
| PR-INV-063 | Inventory Value and Vendor Bill Export keep their layouts | The "before" screenshots show the Inventory Value report and the Vendor Bill Export, each run with the same filters and dates as below. |
| PR-INV-067-2 | A number matching an inactive part shows the same inactive message | Have an inactive inventory part on staging at this location, "PR-INV-67b Bolt", with part number PRINV67B-55120. The "before" screenshot shows the message from the same steps. |
| PR-INV-068 | The Purchase Orders list keeps its columns | Have two POs on staging for this test: one placed inventory PO for "PR-INV-68 Vendor" created before the deployment, and one Draft PO for "PR-INV-68 Vendor" created after it. |
| PR-INV-074 | The Purchase Orders list still opens newest first | Have three inventory POs on staging for "PR-INV-74 Vendor", made before the deployment on three different days. |
| PR-INV-074-2 | The Purchase Orders search still matches note and ordered-by | Have an inventory PO on staging made before the deployment by "PR-INV-74b Tester" for "PR-INV-74b Vendor", with the note "PR-INV-74b Rush note". The "before" screenshots show the list searched by each value below. |
| PR-INV-074-3 | The Purchase Orders search still matches status, date and total | Have an inventory PO on staging made before the deployment for "PR-INV-74c Vendor", status Ordered, with a total of $437.19. The "before" screenshots show the list searched by each value below. |
| PR-INV-075 | The Work Order Audit Log is unchanged | The "before" screenshot shows the Work Order Audit Log filtered to the same work order and dates as below. |
| PR-INV-081 | With bookkeeping off nothing is sent to QuickBooks | Make sure this staging location is linked to a QuickBooks test company but bookkeeping is turned off in its settings. Have an inventory PO created for this test for "PR-INV-81 Vendor", with one placed line: "PR-INV-81 Filter" (part number PRINV81-FLT, quantity 1, cost $8.00). |
| PR-INV-083 | A pre-release PO still missing a vendor is not exported | Make sure this staging location is connected to QuickBooks with bookkeeping on. Have an inventory PO on staging created before the deployment with no vendor chosen, holding one line "PR-INV-83 Filter" (part number PRINV83-FLT, quantity 1, cost $8.00). |
| PR-INV-085 | Global search still finds a PO by vendor and part number | Have an inventory PO on staging made before the deployment for "PR-INV-85 Vendor", with one line "PR-INV-85 Filter" (part number PRINV85-FLT). The "before" screenshots show the global search results for each value below. |
| PR-INV-085-2 | Global search still finds a PO by part name and ordered-by name | Have an inventory PO on staging made before the deployment by "PR-INV-85b Tester" for "PR-INV-85b Vendor", with one line described "PR-INV-85b Wiper Blade". The "before" screenshots show the global search results for each value below. |
| PR-INV-087 | Receiving more than ordered still raises the PO quantity and total | Have an inventory PO created for this test for "PR-INV-87 Vendor", with one placed line: "PR-INV-87 Filter" (part number PRINV87-FLT, quantity 2, cost $5.00, line total $10.00). |
| PR-INV-088 | Purchase Orders and Vendor Invoices show only this location's records | Have, on staging, an inventory PO for "PR-INV-88 Vendor" received as vendor invoice PR-INV-88-1 at the first location, and another received as vendor invoice PR-INV-88-2 at the second location. |
| PR-INV-089-2 | The three Parts switches keep their descriptions | The "before" screenshot of the screen named in the steps, same user, location and records, taken before deployment. |
| PR-INV-090 | A received part with no part number creates no inventory item | Have a work order created for this test for the customer "PR-INV-90 Customer", with a vendor part that has no part number, described "PR-INV-90 Custom Bracket" (vendor "PR-INV-90 Vendor", quantity 1), ordered on its PO and not received. |
| PR-INV-093 | The message when a waiting part blocks completion reads as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on. Have a work order created for this test for the customer "PR-INV-93 Customer", with one approved line, its work done, holding the vendor part "PR-INV-93 Pump" (part number PRINV93-PMP, vendor "PR-INV-93 Vendor", quantity 1) ordered on its PO and not received. The "before" screenshot shows the message from the same steps with the same set-up. |
| PR-INV-094 | An In Stock part counts in the line total only after Pick | Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is on. Have an inventory part created for this test, "PR-INV-94 Wiper" (part number PRINV94-WP, sell price $25.00), with Total Qty 5. Have a work order created for this test for the customer "PR-INV-94 Customer", with one approved line holding "PR-INV-94 Wiper" from inventory, quantity 1, not yet picked. The two "before" screenshots show the line's total before and after Pick with the same set-up. |
| PR-INV-095 | A received vendor part and a picked stock part show the same status as before | Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is on. Have a work order created for this test for the customer "PR-INV-95 Customer", with one approved line holding the vendor part "PR-INV-95 Pump" (part number PRINV95-PMP, vendor "PR-INV-95 Vendor") received on vendor invoice PR-INV-95-1, and the inventory part "PR-INV-95 Wiper" (part number PRINV95-WP) picked. The "before" screenshot shows the Parts tab of the same set-up. |
| PR-INV-096 | Create Return with a restocking fee totals the same as before | Have vendor invoice PR-INV-96-1 received for this test from "PR-INV-96 Vendor" (a vendor that charges tax), with one inventory line "PR-INV-96 Filter" (part number PRINV96-FLT, quantity 1, cost $100.00). The "before" screenshot shows Create Return filled in the same way: "PR-INV-96 Filter" with Qty To Return 1 and a restocking fee of $15.00. |

## 18. Not doable by hand (kept as AUTOMATION HOLD, said plainly in each case)

- Forced save failures that the network switch cannot cause: receipt, carrier invoice, Confirm Correction, Discard Correction (PR-S9-46,
  PR-S9-47, PR-S10-31, PR-S10-36); the PO history / Purchase Orders Audit Log failing to load (PR-S15-42, PR-S15-43).
- IBS batch invoices (read inside IBS) and the Open API invoice (read with an API client): PR-S11-24, PR-S11-25.
- Story 19 Open API reads (PR-S19-01 to PR-S19-09): need an API tool and the SV-14670 field names. Open API saves (S13-R3, S13-R28, S13-R72) and
  the vendor invoice API (S19-R9). PR-INV-084, -084-2: an API key for the location; Open API Purchase Orders and Vendor Invoices endpoints.
- A lost QuickBooks reply (PR-S17-13, PR-S17-23), QuickBooks unreachable for ShopView alone (Story 13), Accounting Hub onboarding/replay
  (PR-S18-30) and an Accounting Hub send failure (held PR-INV-080, question 119): need a developer.

## 19. Routes to confirm on the first build

Adding a new location (section 3) · Customer Invoice Export (PR-S11-23) · IBS batch invoices (PR-S11-24) · Accounting Hub posting view
(PR-S10-23, PR-S11-36, PR-S11-37) · fee settings (PR-S11-26 to PR-S11-28) · card processing fee setting · category pricing matrix (PR-S9-17) ·
bulk receive page save button (PR-S9-22) · the control that takes back a line's approval (PR-S5-22/23/45/46).

## 20. Open points that block setup

- How to make a split supplier line and move a line to another job: question 52 (held PR-S6-82, PR-S7-09, PR-S15-10).
- How to cause a vendor/location mismatch: question 54 (held PR-S6-59).
- Every other held case waits on the question named in its AUTOMATION line; the full list of held cases per question is in
  `PO-QUESTIONS-ALL-2026-12-21.md` and `QUESTION-NUMBER-MAP.json`.

## 21. Traceability and state check

Each draft's `basis` lists the PRD requirement ids (and, for W8, the INVARIANTS row); `refs` gives the story ticket. State check (Rule 152) was
done from the requirements only. Expected results come from the PRD (W8: its "as today" sentences) or, where the PRD is silent, from the
"before" screenshot taken on staging; product code was used only to know what exists today, never as an expected result.

---

## 22. Records added 22 Dec 2026 (coverage audit, Rule 155)

- **PR-S3-53 — Draft with a line missing its destination:** Purchase Orders → New PO → choose "PR-S3-53 Vendor" → part number "PR-S3-53 Belt",
  Quantity 1 → clear the line's Destination box → Add → Save & Close → "Save as Draft". The Drafts row should then miss only the destination.
- **PR-S6-75:** Settings → Work Orders → "Alternate purchase order numbering" off (result 19 expects the work order's own number). The three
  POs end fully received, so they are found with the global search box (top of the page) by part number, not on the Purchase Orders list.
- **PR-S1-29:** a second work order "PR-S1-29 Other" with approved part PR-S1-29-BELT12 (vendor PR-S1-29 Vendor), not ordered — the
  search's control group.
- **PR-S1-34:** nothing new; the PO number shown on PO detail is typed in the Purchase Orders list's search.
- **PR-S3-46:** nothing new; the final New PO → Save & Close confirmation only shows a number (press Cancel afterwards).
- **PR-S5-64:** work order for "PR-S5-64 Customer", vendor part PR-S5-64-HOS × 3 from "PR-S5-64 Vendor" at $10.00, ordered (Order on the
  work order or Tasks), not received; note the work order number.
- **PR-S15-59:** inventory PO for "PR-S15-59 Vendor", line PR-S15-59-A × 1 at $10.00, received on vendor invoice "PR-S15-59-INV".
- **PR-D-88, PR-D-93:** no records (a search text that matches nothing).
- **PR-D-89 / PR-D-90:** work order with one line ("PR-D-89 Labor" / "PR-D-90 Labor") and no parts, saved with "Line Approved" unchecked;
  set Require Ordering Parts on (89) / off (90) first and put it back after.
- **PR-D-91:** inventory PO for "PR-D-91 Vendor", line PR-D-91-FLT × 1 at $10.00, placed (Order), not received. The case uses two browser tabs
  signed in as the same user.
- **PR-D-92:** vendor "PR-D-92 Freight Co"; the case records the carrier invoice itself.
- **PR-D-94:** a user with two locations and Part Library and Inventory › Create & Edit at both (as PR-D-52).
- **PR-D-95:** vendor "PR-D-95 Vendor"; work order for "PR-D-95 Customer" with one approved line and no parts (one line, so no line picker).
- **PR-D-96:** work order for "PR-D-96 Customer", one unapproved line with vendor part "PR-D-96 Hose" and no sell price (Requested tab).
  The failed refresh is made as for PR-S1-32 (§16); the case is held on question 114 and marked AUTOMATION HOLD.
- **Staging (Rule 149/151), before the feature reaches staging:**
  - **PR-S14-48:** user "PR-S14-48 Tester" (Part Library and Inventory View + Create & Edit); inventory part PR-S14-48-AB12 "PR-S14-48 Seal";
    take the "before" screenshot of New Inventory Part with "pr-s14-48 ab*12" saved (today's duplicate message) and attach it to the case.
  - **PR-S15-S18:** vendors "PR-S15-S18 Napa" and "PR-S15-S18 Valley"; one work order with two Napa POs (older: PR-S15-S18-A × 1 $30.00;
    newer: PR-S15-S18-B × 1 $20.00), both ordered, made as for PR-S15-S17; note both PO numbers and the work order number.

## 23. Records added 22 Dec 2026 for the PRD Validation answers (Rule 156; ledger PRD-VALIDATION-ANSWER-LEDGER.md)

- **PR-S1-145:** order 2 of the 3 hoses on Tasks › Auth To Order (Qty 2, then "Order"), receive those 2 on "PR-S1-145-INV"; set the contact and a
  VIN on the unit first.
- **PR-S5-65 / PR-S5-66:** held on question 35 — the way a part line is moved to another job is not named yet, so the move in the preconditions
  cannot be made until the PO answers.
- **PR-INV-058-2:** vendor invoice with one line and no core. **PR-S13-136:** a user without See Financial Data.
- **PR-S13-137 / PR-S13-138:** a QuickBooks test company you can sign in to; mark the bill paid in QuickBooks (137) or close the books through
  11/30/2026 in QuickBooks (138), as for PR-S13-113 / PR-S13-114.
- **PR-S16-38 / PR-S16-39:** a role made for the test and a second browser signed in as an admin, as for PR-S16-30.
- **PR-INV-097:** a **US** QuickBooks test company connected to the location (PR-S17-01 now names a company outside the US, for example Canadian).
- **PR-S19-12:** Open API access; vendor invoice with freight $15.00 and a vendor charge "Fuel surcharge" $5.00.
- **PR-INV-098 / PR-INV-100:** the part set up by a second user ("… Advisor") so the assignee check shows the change to you.
- **PR-INV-101:** prepare 11 calendar days before the test day: one Requested part ordered with the work order bar's "Order (1)", one unordered
  part ordered by completing its work order with Require Receiving Parts Before Completion off.
- **Staging, before the feature reaches staging:** PR-S15-S19 (inventory PO, 1 of 3 received with "Receive as order fulfilled"), PR-S15-S20 (the
  same on a work order part, plus a screenshot of the Parts tab showing "Awaiting"), PR-S15-S21 / PR-S15-S22 (approved part left with an "Order"
  button, then Require Ordering Parts turned off). PR-S15-S19 and PR-S15-S22 are run 11 days after the deployment day.

## Appendix A — every worker's setup notes, word for word (question numbers updated)


<!-- from drafts/SETUP-NOTES-W1.md -->
### Setup notes — W1 (Stories 1 and 2), PO and Receiving, 21 Dec 2026

How to set up the data the W1 drafts need. This is for a Claude session or the QA team; manual testers read only the case. There are no secrets here. Recipes come from `build/APP-ACTIONS-PLAYBOOK.md` (lines 418–470, 536–548, 2186–2200, 3109–3135) and the PRD. They have **not** been run against a PO and Receiving build, because no QA build exists yet.

#### 1. Naming

- Every record a draft uses starts with the draft's own prefix: the key without the zero padding (key PR-S1-03 → "PR-S1-3 Vendor", "PR-S1-3-HOSE"). This keeps the records unique and easy to search. Typing the prefix in Tasks Search lists only that draft's records.
- Part numbers are typed as free text in the form `<prefix>-<WORD>`. Descriptions use `<prefix> <Word>`.
- Throwaway data also carries `ZZAUTOTEST` where a free note field exists (playbook rule).

#### 2. Shared settings (written as "Make sure …" in the drafts)

| Setting | Where | Drafts |
|---|---|---|
| Require Ordering Parts on / off | Settings → Work Orders | on: most drafts; off: PR-S1-06, PR-S1-07, PR-S1-37 |
| Require Receiving Parts Before Completion off | Settings → Work Orders | PR-S1-14, PR-S1-15, PR-S2-23, PR-S2-24 (so an invoice can be made while a part is still on order) |
| Pricing matrix row: $120.00 cost → 50% markup | Settings → PARTS → Pricing | PR-S1-70, PR-S1-71 |

Turn each setting back afterwards.

#### 3. Record recipes

- **Vendor:** Parts → Vendors → New Vendor → Name → Save & Close (playbook line 1781).
- **Work order with a part:** New → customer → asset → Save → New Line; leave "Line Approved" unchecked for a line awaiting approval → add the vendor part (part number, description, quantity, vendor, cost, sell price as the draft states) → Save & Close. Approve a line with the line's Approve button.
- **Requested vs Quoted:** a part on an unapproved line is Requested while it lacks a description, quantity or sell price, and Quoted once it has all three ($0.00 sell price counts) (S1-R17).
- **Estimate:** a work order in Estimate status (playbook line 1465).
- **Part sale:** Part Sales → New → customer → add the vendor part → authorize.
- **Ordered part:** on the work order, the part row's blue Order button (S4-R15), or Order on the Tasks Auth To Order row.
- **Receive Later:** the caret on the work order part's Receive button → Receive Later (needs Work orders → Receive later).
- **Partly received:** Tasks Receive tab → Receive on the row → vendor invoice number → receive fewer than ordered → save.
- **Inventory part:** Parts → Inventory → New Inventory Part; set Min, Max, vendor, cost and default bin in Edit Inventory Part. Inactive: the part's active switch off. Untracked at this location: tracking off for the location (Part Lifecycle keeps Min/Max/bin).
- **Negative Total Qty (PR-S2-26):** put the inventory part on an approved work order line and pick it while its bin quantity is 0.
- **On order:** a placed inventory PO (New PO → vendor → Add Part, Destination Inventory → Save & Close) that is not received.
- **On draft PO:** New PO → vendor → part → Save as Draft. A Draft line on a placed PO: PO detail → Add Part (S2-R4).
- **Parts Missing PO:** New PO → vendor → Save as Draft → PO detail → Order with no lines (S4-R13).
- **Reserved empty PO:** New PO → Save as Draft with no vendor and no parts (S3-R15).
- **Invoice a work order:** Create Invoice on the work order. To reverse it afterwards: Finance tab → invoice ⋮ → Reverse.
- **Package size (PR-S2-56):** inventory part with Items Per Package 12.
- **New location (PR-S2-44, PR-S1-141):** a location with no records. The playbook has no recipe for adding a location; confirm the path before use.
- **Second user (PR-S1-125, PR-S1-126, PR-S2-07, PR-S2-08, PR-S2-12):** a role with the same permissions, signed in in a second browser profile.

#### 4. Drafts that need time or advance data

- **Overdue (PR-S1-34 … PR-S1-41):** order the parts 10, 11 or 21 calendar days before the test day, counted in the location's time zone. PR-S1-36 also needs the line approved 12 days ahead and ordered 3 days ahead. These cannot be back-dated from the screens, so the data is made in advance.
- **Staging folder ("To be Run On Staging", Rules 149 and 151):** the four drafts below need records made **on staging before the PO and Receiving feature is deployed there**. A Claude session makes them, records the record numbers, takes "before" screenshots and attaches both to the case:
  - PR-S1-42 — a work order part ordered at least 11 days before the deployment and still waiting (release-day Overdue clock, S15-R10).
  - PR-S1-53 — two parts put on Auth To Order before the deployment, updated at known different times (release-time sort, S1-R24).
  - PR-S1-133 — a part ordered by user "PR-S1-133 Orderer" before the deployment, plus a part never quoted, ordered or received (assignee back-fill, S1-R22).
  - PR-S1-139 — note the deployment date (New pill, S1-R41; held on a PO question).

#### 5. Large data sets

- PR-S1-43, PR-S1-44, PR-S1-46: 51 work orders (or 50 vendors and 51 work orders). Make them in bulk with the seeding kit (`build/skills/20-FEATURE-DATA-SEEDING.md`, scaffold `scaffold_seeding.py po-receiving "PO and Receiving"`).
- PR-S1-45, PR-S2-60: one work order with 60 part lines. PR-S1-68, PR-S2-46: one work order with 30 lines.

#### 6. Open points that block setup

None for the runnable drafts. Held drafts wait on the PO questions in `PO-QUESTIONS-ALL-2026-12-21.md`.

<!-- from drafts/SETUP-NOTES-W2.md -->
### Setup notes — W2 (Stories 3, 4 and 5), PO and Receiving

How a tester (or a Claude session) creates each kind of record the W2 drafts need. From `build/APP-ACTIONS-PLAYBOOK.md` (work orders, parts, vendors,
PO → vendor invoice chain) and the PRD v146. Every record name carries its draft's prefix (for example "PR-S5-20 Hose"); every record is made fresh for its
draft. All of this is done on a test account (staging or a production test company), never in TestRail.

#### Roles
- Make a custom role per permission set named in the draft's first precondition (Settings → Roles): the arrows in the drafts are the role editor's groups,
  e.g. 'Vendor and order management → Create & Edit', '… → Delete', '… → View', 'Part Library and Inventory → View / Create & Edit', 'Work orders → Order parts',
  'Work order lines → Create & Edit', 'Work orders → Delete', 'Part sales → Create & Edit', 'Settings → App Settings', 'See Financial Data'.
  Turning on "Order parts" also turns on See Financial Data today (W8 INV-16); for drafts that say "does not have 'See Financial Data'", pick a role that has no
  Order parts.
- Two-user drafts (PR-S3-21, PR-S3-22, PR-S5-18): a second user with the same role, signed in in a second browser (or a private window).

#### Settings (Settings → Work Orders → Parts)
- "Require Ordering Parts", "Require Receiving Parts Before Completion", "Require Picking Inventory Parts" and the new "Alternate purchase order numbering".
  Each draft's "Make sure …" lines name the state needed; set them before the draft, because they are shared by the whole company.

#### Vendors
- Parts → Vendors → New Vendor; name "<prefix> Vendor". For email drafts give it an email address you can read.

#### Work orders, lines and parts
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

#### Part sales
- Parts → Part Sales → New; customer "<prefix> Buyer"; add the part with its vendor. "Authorized" = use the part sale's authorize action.
  "Not invoiced" = do not create its invoice.

#### POs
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

#### Turning the network off (failure drafts)
- PR-S3-19, PR-S3-20, PR-S3-30, PR-S4-22, PR-S4-27, PR-S4-28, PR-S5-40, PR-S5-55…58: open the screen and the dialog first, then switch off Wi-Fi or pull the cable,
  click the action, read the message, switch the network back on and click "Try Again". A Claude session can do the same with the browser's offline mode.

#### Staging-only
- **PR-S5-42 (To be Run On Staging):** the work order and PO must be created on staging **before** the feature is deployed there (one line received, one ordered and
  not received) and still be open on deployment day; the steps run on staging after deployment (S15-R31, Rules 149/151).
- Existing PO numbers kept at release (S3-R2 "Keep existing assigned references intact") are W8's (INV-08), not W2's.

<!-- from drafts/SETUP-NOTES-W3.md -->
### Setup notes — W3 (Stories 6, 7, 8, 12), 21 Dec 2026

How a tester (or a Claude session) creates each kind of record the W3 drafts need. Sources: PRD v146 (RQ-part1/part2), `build/APP-ACTIONS-PLAYBOOK.md` (PO and receive recipes, lines 415-492), FLOWS.md. Every record carries its case's own name prefix (for example "PR-S6-14 Napa"), so cases never share data.

#### Users and roles
- Make each role in Settings → Roles & Permissions, starting from the template role and changing only the rights the case names (reset to template first, Rule 26).
- Full receiving user: 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Part Library and Inventory → Create & Edit', 'See Financial Data'.
- Restricted users named in cases: no 'Vendor and order management → Create & Edit' (missing-vendor and Quick Receive cases); no 'See Financial Data' (financial hiding, Quick Receive cost missing); no 'Work orders → Receive later'; 'Work orders → View' only (Waiting On Parts plain text).
- Technician: a staff member with the Technician switch on, assigned to the work order (playbook: Technician role swap).
- Second users ("… Buyer", "… Second User", "… Tech") sign in in a private browser window so both sessions stay open.

#### Settings
- Settings → Work Orders → 'Require Ordering Parts' on: parts pass Auth To Order, then Order puts them on the Receive tab. Off: an approved vendor part goes straight to the Receive tab, and a part with no vendor shows Vendor Missing on Receive (S6-E11, S8-R17).
- Settings → Work Orders → 'Require Receiving Parts Before Completion' on/off (S8-R4, S8-R16).
- Pricing matrix: set one range so $10.00 cost gives $15.00 sell price (Quick Receive cases).
- Vendor tax rate and terms are on the vendor record (0%, 5%, 10%; Net 15, Net 30).

#### Records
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

#### Forcing a failed save (S6-R11, S7, S8)
- Turn off the computer's Wi-Fi (or unplug the cable) just before the save click, then turn it back on before Try Again.
- An availability change (Refresh): a second user receives one of the same lines while the first user's window is open.

#### Points the drafts leave to the PO
See `PO-QUESTIONS-ALL-2026-12-21.md`: question 52 (how to make a split supplier line and move a line to another job) and question 54 (how to cause a vendor/location mismatch) are needed before those held drafts can be set up.

<!-- from drafts/SETUP-NOTES-W4.md -->
### Setup notes — W4 (Stories 9, 10, 11)

Feature squad: PO and Receiving · how a tester creates each kind of record the W4 drafts use. Sources: the PRD (v146), the design
(EGZySpWd8PyEb7DSxmiHsV) and `build/APP-ACTIONS-PLAYBOOK.md`. Tag throwaway data with the case's own prefix (PR-S9-n, PR-S10-n, PR-S11-n).
No QA build exists yet (no live check was run, QA lead's answer); routes marked **to confirm** come from the PRD's labels and must be
confirmed on the first build.

#### Records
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

#### Settings
- **Default pricing matrix** — Settings → PARTS → Pricing → "Pricing Matrices" → "Edit Price Matrix": one row Min Cost $0.00, Max Cost
  $1,000.00, Markup % 50 (playbook pricing section). A category's own matrix: the category's pricing matrix choice (route **to confirm**).
- **Fixed Sell Price** — Settings → PARTS → Pricing → "Fixed Rules", or the part's own Fixed Sell Price field.
- **Fixed Line Total / Fixed Labor** — set on the job line, as today.
- **Location tax** — the location's sales tax rate (8% or 0% as the case says); parts taxable.

#### Accounting
- **No accounting connection** — a location with neither QuickBooks nor Accounting Hub: a vendor invoice counts as posted when saved with no hold.
- **QuickBooks** — a location connected to a QuickBooks sandbox company. Administration → Integrations → QuickBooks: "Freight account" row in
  Accounts (S10-R6); "Freight Item" row in Fees & Discounts Items after "Discount Item" (S11-R22). Unmapping an item is done on that page (the
  playbook notes it cannot be done through the API). Closing the books through November 30, 2026 is set in the QuickBooks sandbox.
- **Accounting Hub** — Accounting settings: "Freight account" and "Freight income" (S10-R6, S11-R21). The invoice and bill postings are opened
  in Accounting Hub (route **to confirm**). Fiscal Period Closure live with November 2026 closed is needed for the closed-period cases.

#### Only on staging (Rule 151)
- **Pre-release same-number vendor invoices** (PR-S9-50 to PR-S9-54): before the feature is deployed to staging, receive two work-order POs
  from the same vendor separately under one vendor invoice number (today's behaviour saves one vendor invoice per PO). For PR-S9-53 save the
  second one a day later with the later invoice date; for PR-S9-54 pay both in full. Then run the cases on staging after deployment.

#### Not doable by hand
- Forced save failures (receipt, carrier invoice, Confirm Correction, Discard Correction): PR-S9-46, PR-S9-47, PR-S10-31, PR-S10-36.
- IBS batch invoices (read inside IBS) and the Open API invoice (read with an API client): PR-S11-24, PR-S11-25.

#### Routes to confirm on the first build
Customer Invoice Export (PR-S11-23), IBS batch invoices (PR-S11-24), Accounting Hub posting view (PR-S10-23, PR-S11-36, PR-S11-37),
fee settings (PR-S11-26 to PR-S11-28), category pricing matrix (PR-S9-17), bulk receive page save button (PR-S9-22).

<!-- from drafts/SETUP-NOTES-W5.md -->
### Setup notes — W5, Story 13 "Keep one vendor invoice across POs"

How a tester creates each kind of record the PR-S13 drafts need. Every record is created fresh for its case and named with the case's prefix (for example a vendor "PR-S13-07 Vendor"). Purchase order, work order and part sale numbers are given by the app.

#### Accounts and locations
- Staging: the Staging Heavy Duty - 9919 location is the default test location (`build/APP-ACTIONS-PLAYBOOK.md` §T). Sign-in details are kept outside this repository.
- Roles: give the tester's role exactly the permissions named in each case (Administration → roles). Cases that check a missing permission need a second role without it.
- Two or three locations on the same company books: use locations of one company that share accounting (same QuickBooks company or Accounting Hub books). The tester's role must be set at each location as the case says ("at both locations" or "at the first location only").
- QuickBooks: staging's QuickBooks sandbox "STAGING Canada" is linked to Staging Heavy Duty - 9919 (playbook §T). Cases that open bills "in QuickBooks" need a sign-in to that sandbox company. A bill paid "in QuickBooks only" is made by recording a bill payment inside the sandbox. "Books closed through 11/30/2026" is set in QuickBooks: Settings → Account and settings → Advanced → Close the books.
- Accounting Hub with Fiscal Period Closure: needed for the closed-period, payment-run and period-close cases. Close a month from the Accounting Hub period screen with an accounting administrator.
- No accounting connection: cases saying "connected to neither QuickBooks nor Accounting Hub" need a location with no integration, so no alert or export appears.

#### Records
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

#### Only possible on staging
- The pre-release vendor invoice case (folder "To be Run On Staging"): two vendor invoices with the same number from one vendor must be saved on staging **before** the new receiving release is deployed there (today's app allows them, the new one never merges them). Create them on staging now, note their PO numbers, and run the case once the release is on staging.
- QuickBooks sandbox steps run on staging's sandbox only.

#### Not doable by hand
- Making QuickBooks unreachable for ShopView alone (kept as a no-manual case).
- Open API saves (S13-R3, S13-R28, S13-R72 API parts) and the vendor invoice API (S19-R9).

<!-- from drafts/SETUP-NOTES-W6.md -->
### W6 setup notes: Stories 14 and 15 (PO and Receiving)

How a tester creates each kind of record the W6 drafts need. Sources: `build/APP-ACTIONS-PLAYBOOK.md` (navigation table, Part History,
Finance tab, Data Import, §S parts set-up facts), PRD v146 (S1-R15, S1-R48, S2-R4, S4-R13, S4-R15, S5-R5, S5-R13, S6-R15, S6-R25, S6-R37,
S10-R1, S13-R57, S13-R44) and `v1-baseline/V1-BASELINE.md` (Receive Later). Labels new in this feature come from the PRD and the V2 design;
nothing here was checked on a build (no QA build exists). Every record name carries the case key, so cases never share data.

#### Shared settings (each case says which it needs as a "Make sure" line)
- Settings → Work Orders → "Require Ordering Parts" on (parts wait on Auth To Order for an Order action) or off (S15-R32 staging case).
- Settings → Work Orders → "Require Receiving Parts Before Completion": off where a work order is invoiced with a part still on order
  (PR-S14-06, 07, 17, 18); on for Receive Later (PR-S15-31, PR-S15-S10).
- Settings → Work Orders → "Alternate purchase order numbering" (new, off by default, design 2.4) for PR-S15-S07.

#### Records
| Record | How to create it |
|---|---|
| Vendor "PR-…-xx Vendor" | Parts → Vendors → Vendors tab → add vendor. |
| Catalog part | Parts → Catalog (Part Library); read-only without Create & Edit. A catalog part with no stock: create it in Inventory, then delete it in Parts → Inventory (playbook §S). |
| Inventory part with quantity | Parts → Inventory → "New Inventory Part" (needs Part Library and Inventory → Create & Edit); set quantity on hand. Inactive part: make it inactive from the part (it then lists on the Inactive tab). |
| Under-supplied inventory part (PR-S15-20) | Inventory part with Min 2, Max 4, quantity 0; it shows on the Tasks Inventory tab (S2-R20). |
| Work order with an approved vendor part, ordered | Work Orders → create a work order with a line and a vendor part (description, quantity, cost, vendor); approve the line; with Require Ordering Parts on, click the part's blue "Order" button on the work order (S4-R15) or tick it on Tasks → Auth To Order and click "Order". It then shows Awaiting and is on the Tasks Receive tab. |
| Part received partly or fully | From the work order click "Receive" on the part (or tick it on Tasks → Receive and click "Receive" in the black bar). "Receive Parts" opens (S6-R25); set Qty Received, type a Vendor Invoice #, click "Receive Parts (1)". |
| Part sale, ordered / invoiced with a part still on order | Parts → Part Sales → new part sale with a vendor part; authorize it; order it from Tasks → Auth To Order. To invoice with the part still on order: invoice the part sale (S8-R17 lets it be invoiced). |
| Work order invoiced with a part still on order | Make sure "Require Receiving Parts Before Completion" is off; work order → Finance tab → Create Invoice (needs Invoicing and payments → Create & Edit and See Financial Data; playbook: every part must have a part number and the Review step done). |
| Internal / No Charge work order, closed and reopened | Create the work order as Internal; close it from the Finance tab; reopen from the Finance tab (S14-R1). |
| Inventory PO (draft, ordered, no lines, no vendor) | Parts → Vendors → Purchase Orders → "New PO", choose the vendor, "Save as Draft" when asked (S3-R14, S6-R15). Add lines with "Add Part" on PO detail (S2-R4; new lines are Draft); click "Order" beside the vendor order to place them. A PO with no vendor: create the inventory PO without choosing a vendor. |
| Phone order with Parts Missing (PR-S15-16) | Draft PO with vendor and no lines → set "Phoned in at" → "Order" (S4-R13); add the lines later with "Add Part". |
| Cancelled line (PR-S14-08) | On PO detail, "Cancel" on the line; confirm "Cancel" in "Cancel the [N] [part] not yet received?" (S5-R5). |
| Alternate part number | Parts → Inventory → click the blue part number → "Part Numbers" dialog → type in "Alternate or superseded part number" → "Add Number" → "Save Link". "Set as Current" on a row changes the Current number (design 12.2-12.4). |
| Two locations | Settings → Locations; give the user access to both (or to one only, for PR-S14-34, PR-S15-04). One catalog part stocked at both: create the inventory part at each location with the same part number. |
| Second company (PR-S14-35) | Any other test company account; only a part numbered like the alternate is needed there. |
| Held vendor invoice for Not A Separate Vendor Invoice (PR-S15-28) | Record the same supplier document (same vendor and Vendor Invoice #) at the second location so it is held under S13-R19, then use the row ⋮. |
| Vendor invoice to delete (PR-S15-27) | Unpaid, open period, no payment, credit or return; needs Vendor and order management → Delete (S13-R57). |
| Freight on a receipt | In Receive Parts click "+ Add Freight", type the amount; tick "Charge freight to customers" to put it on the work order (S10-R1, S10-R17). |
| Receive Later | Role needs Work orders → Receive later and the setting on; the caret on the work order's "Receive" button offers "Receive Later" (V1 baseline). |
| PO with 55+ history events (PR-S15-35) | Inventory PO with 30 lines added one by one, then ordered. |
| List Audit Log with 55+ events (PR-S15-39) | Create and order POs at the location until the Audit Log passes 55 events. |
| Import file (PR-S14-41) | Settings → Imports → Inventory (permission 'Settings — Data Import'); download today's template, fill two rows. |

#### Staging-only records (folder "To be Run On Staging", Rules 149 and 151)
These cases need records made **before the release**. On staging the deployment day plays the release day (no feature flag; QA tests on
staging before release). **The coordinator (not the tester) must create these on staging before the feature is deployed there, and take the
"before" screenshots named in each case, and attach them to the case** (Rule 151 amendment). After deployment the tester runs the steps.

| Case | Create before deployment | "Before" picture |
|---|---|---|
| PR-S15-S01 | Fully received inventory PO; note its number | none needed |
| PR-S15-S02 | Open inventory PO (quantity 3, not received) | PO detail |
| PR-S15-S03 | Work order with an ordered, unreceived part; note the PO number | PO detail |
| PR-S15-S04 | Work order whose part was ordered **at least 11 days before deployment**; run on the deployment day | none |
| PR-S15-S05 | Work order with an ordered, unreceived part; run on the **11th calendar day after deployment** (location time zone) | none |
| PR-S15-S06 | With Require Ordering Parts off: open part sale with an unordered vendor part | the part sale |
| PR-S15-S07 | Two inventory POs for two vendors; note numbers | Purchase Orders list |
| PR-S15-S08 | Two vendor invoices sent to the QuickBooks test company, one whose bill number has a suffix such as -1 | both bills in QuickBooks |
| PR-S15-S09 | One vendor invoice sent to Accounting Hub | the bill in Accounting Hub |
| PR-S15-S10 | Work order with Receive Later used | the work order |
| PR-S15-S11 / S12 / S13 | One open PO each with an unreceived work-order / part-sale / inventory line | none |
| PR-S15-S14 | Inventory PO with one received and one unreceived line | none |
| PR-S15-S15 | Work order whose PO holds lines from two vendors (legacy multi-vendor PO); note the number | PO detail |
| PR-S15-S16 | Fully received inventory PO with its vendor invoice | PO detail |
| PR-S15-S17 | Work order with two POs for the same vendor (older and newer) | none |

Timing: PR-S15-S04 needs a record at least 11 days old on deployment day, so it must be created early; PR-S15-S05 runs 11 days after
deployment. Name the location's time zone in the run notes (Rule 141).

<!-- from drafts/SETUP-NOTES-W7.md -->
### Setup notes — W7 (Stories 16-19), 21 Dec 2026

Feature squad: PO and Receiving. How a tester makes each kind of record the W7 drafts need. Sources: PRD v146 (via `requirements/RQ-part*.md`), `build/APP-ACTIONS-PLAYBOOK.md` (§G roles, §T QuickBooks sandboxes, routes table), `v1-baseline/V1-BASELINE.md`. No secrets here; logins stay in /tmp.

#### Users and roles (every Story 16 case, and the Retry permission cases)
- Settings → Roles & Permissions → pencil on a role → Edit Role (boards 13.1/13.2). "Reset To Template" puts a role back to its template (playbook §G).
- Make one role per case where the case names it ("PR-S16-29 Role"), tick exactly the permissions in the case's first precondition, and give a test user only that role. Rule 26: reset shared roles before permission checks.
- Permission names used (PRD wording): Vendor and order management → View / Create & Edit / Delete; Work orders → Order parts; Work orders → Receive later; Part sales → Create & Edit; Part Library and Inventory → View / Create & Edit; See Financial Data; Accounting → Accounting settings.
- Two-browser cases (PR-S16-29, PR-S16-30): the admin edits the role in a second browser (or a private window) while the test user keeps the screen open.
- PR-S16-26 needs a second location the test user cannot access (users' location access is set on the user).
- PR-S18-18 and PR-S18-19 need a user with the Accounting Hub right to close periods (Fiscal Period Closure). Use an admin of the Accounting Hub client.

#### Purchasing records
- Vendor: Supply Chain › Vendors (create, name it as the case says). For QuickBooks cases the vendor must also exist (or sync) in the QuickBooks test company.
- Placed inventory PO: Supply Chain › Purchase Orders › New PO, choose the vendor, add the part and cost, place it (Order). Draft PO: save as draft without placing.
- Work-order part on a placed PO: create the work order, add a job line with the part, choose the vendor, approve the line, then Order it on Tasks (Auth To Order tab) or on the work order. Part-sale part: the same on a part sale, authorized.
- Partly received line: receive fewer than ordered once (Receive Parts, Qty Received).
- Vendor invoice: made by receiving with a "Vendor Invoice #". A held vendor invoice for "Line cost missing": receive with the Cost box blank. A paid vendor invoice (PR-S17-15): pay its bill in the QuickBooks test company with Pay bills and wait for the Status column to show Paid; if the shop records vendor payments in ShopView instead, use that.
- Duplicate number held vendor invoice (PR-S17-12, PR-S18-19): save the same vendor and number at a second location of the same books.
- Cost changed after placement (PR-S16-31): change the line cost on PO detail or on the Tasks Receive tab row and Save.
- Alternate part number (PR-S16-28): an admin with Part Library and Inventory › Create & Edit links it in the Part Library and confirms with "Save Link".

#### QuickBooks client (Story 17, PR-S18-09/10/12/16/17)
- QA sites qb / qb1 / qb2 use the QuickBooks sandbox companies "QA", "QA 1", "QA 2" (US or CA by the location's country); staging location Heavy Duty - 9919 uses the sandbox "STAGING Canada" on sandbox.qbo.intuit.com (playbook §T).
- Mappings: Administration › Integrations › QuickBooks (route /administration/quickbooks), Accounts section. Unmap the Freight account or the Other Vendor Charges row for the "not mapped" cases and map them again afterwards (shared setting; tell other testers before changing it).
- Find a bill in QuickBooks with the search box (bill number) or Expenses › Vendors › the vendor.
- Two locations on one QuickBooks company (PR-S17-12): use two QA locations that share a sandbox company.
- Today the QB Unexported list is Reports › "QB Unexported"; after release it is the Export filter on Vendor Invoices (S13-R23).

#### Accounting Hub client (Story 18, PR-S19-10)
- Use a test location whose books are in Accounting Hub. Accounting settings holds the Freight account and Other Vendor Charges (board 5.5). Clear the Freight account (or Other Vendor Charges) for the hold cases and set it back afterwards.
- Fiscal Period Closure must be live for PR-S18-18, -19, -21, -24, -28; close October 2026 (or the month the case names) first.
- Bills are read in Accounting Hub (the PRD calls its page "Edit Bill").

#### Only on staging (folder "To be Run On Staging", Rules 149/151)
- PR-S17-18, PR-S17-19, PR-S18-26 need a vendor invoice saved and exported **before** the feature reaches staging. Make it on staging before the deploy, screenshot the vendor invoice and its QuickBooks / Accounting Hub bill, and check again after the deploy with the same user, location and browser time zone.

#### Not doable by hand (kept as AUTOMATION HOLD)
- Story 19 Open API reads (PR-S19-01 to PR-S19-09): need an API tool and the SV-14670 field names.
- Lost QuickBooks reply (PR-S17-13, PR-S17-23) and Accounting Hub onboarding/replay (PR-S18-30): need a developer.

<!-- from drafts/SETUP-NOTES-W8.md -->
### Setup notes — W8 "What must not change" (PO and Receiving, 21 Dec 2026, re-checked the same day)

For Claude sessions and the coordinator. No secrets here. Record names use the prefix PR-INV-<n> (split cases take a letter: PR-INV-4b, PR-INV-4c …);
part numbers are the same prefix without dashes (PRINV4B-…); vendor invoice numbers are the record prefix plus -1, -2.

#### Roles (Settings → "Roles & Permissions" → "Create Custom Role", then Settings → "Staff" to give a user the role)
Each case's sign-in line names the exact rights. Make one role per distinct line, named after the case's record prefix (for example "PR-INV-51 Receiver"),
so a missing or extra right cannot leak between cases. Rights used: Vendor and order management → View / Create & Edit / Delete; Part Library and
Inventory → View / Create & Edit / Delete; See Financial Data; Work orders → Create & Edit / Order parts / Receive later; Work order lines → Create & Edit;
Part sales → Create & Edit; Invoicing and payments → Create & Edit; Settings → App Settings; Reports and Audit Logs access where named.

#### Records
- **Vendor:** Parts → Vendors → "New Vendor" → name → "Save & Close". Credit terms (Net 7 / 15 / 30) on the vendor record where a case names them.
- **Inventory part:** Parts → Inventory → "New Inventory Part" → part number, description, cost, default bin, minimum → "Save & Close". Starting Total Qty and Avg Cost: receive an inventory PO at that cost first (for example 4 at $10.00 gives Avg Cost $10.00).
- **Inventory PO:** Parts → Purchase Orders → "New PO" → vendor → part line, quantity, cost → "Save & Close" (placed). Package lines: "Package" on, items per package.
- **Work order with an ordered vendor part:** new work order for the named customer → line → add vendor part (part number, vendor, quantity, cost, sell price) → approve the line → "Order" (with Settings → Work Orders → "Require Ordering Parts" on, where the case says so). The PO is the work order's PO.
- **Part sale with an ordered part:** new part sale → add vendor part → "Order" → mark Complete where named.
- **Receive:** PO row "Receive" (or the part's "Receive" on the work order) → tick → "Vendor Invoice #" → "Invoice Date" → "Receive Parts (1)". Partly received = set "Qty Received" lower.
- **Complete a work-order line:** open the work order → "Lines" tab → "Complete" on the line (PR-INV-041 to -041-3, PR-INV-093). With 'Require Receiving Parts Before Completion' on and a part not received, the work order is not completed.
- **Receive Later:** the part's "Receive Later" on the work order needs 'Work orders → Receive later' (the permission keeps its lower-case name; the button reads "Receive Later").
- **Pick an inventory part:** with Settings → Work Orders → 'Require Picking Inventory Parts' on, the line's inventory part shows "In Stock" and a "Pick" button; click "Pick" (PR-INV-005, -005-2, PR-INV-094, PR-INV-095).
- **Create Return with a restocking fee (PR-INV-096):** vendor invoice → "Create Return" → the part → "Qty To Return" → "Restocking Fee" → read subtotal, tax and total before saving.
- **Cost edit after some units were used (PR-INV-048-2):** receive 4 at $10.00 on an inventory PO, pick 2 onto a work order, then "Edit Vendor Invoice" on the unpaid vendor invoice and change the cost to $12.00.
- **Returned parts:** vendor invoice → "Create Return" → the part → save, then complete the return.
- **Vendor credit:** Returns → "Credits" tab → "Create Credit" → credit memo number and amount.
- **Vendor payment:** Vendor Invoices row ⋮ → payment action → amount, credits to apply → save (see `build/APP-ACTIONS-PLAYBOOK.md` §O6 for the four payment states).
- **Closed accounting period:** accounting settings → close the period that contains the invoice date (after receiving).
- **Held for export review:** receive an inventory line with the cost left blank → the vendor invoice shows "Needs Export Review".
- **Internal work order, closed:** new work order with type Internal → order the part → complete and close it.
- **QuickBooks / Accounting Hub:** use the staging test company connections already set up for the location; bookkeeping on unless the case says off. The vendor must be matched to a QuickBooks vendor before receiving (PR-INV-078).
- **Open API (PR-INV-084, -084-2):** an API key for the location; create a purchase order and read a vendor invoice through the Open API Purchase Orders and Vendor Invoices endpoints.
- **Accounting Hub failure (held PR-INV-080):** needs a developer to make the staging connection refuse sends; revisit after question question 119.

#### Staging cases (folder "To be Run On Staging", Rules 149 and 151) — 46 drafts
Every case below is a before-and-after comparison or needs a record made before the release. **The coordinator (or a Claude session) must, on
staging, BEFORE this feature is deployed there:** create the named pre-release records, sign in as the named "<prefix> Tester" user at one fixed
location with a recorded app time-zone setting and browser/computer time zone, run the case's steps, and attach the "before" screenshots to the case.
Without them these cases cannot be judged. After deployment the same user, location and time zones are used for the "after" side.

| Draft | Title | Pre-release records and "before" screenshots |
|---|---|---|
| PR-INV-002 | Inventory Under-supplied filter lists the same parts as before | Have two inventory parts created on staging for this test before the deployment: "PR-INV-2 Low Filter" (part number PRINV2-LOW) with Total Qty 1 and a minimum of 4, and "PR-INV-2 Full Filter" (part number PRINV2-FULL) with Total Qty 10 and a minimum of 4. Neither has been received or sold since the "before" screenshot. |
| PR-INV-003-2 | Part History page keeps the same layout and entry names | Have an inventory part created on staging for this test before the deployment, "PR-INV-3b Air Filter" (part number PRINV3B-AF), received before the deployment on vendor invoice PR-INV-3b-1 (quantity 4, cost $6.00). Nothing else has happened to it since. |
| PR-INV-008 | PO numbers given before the deployment stay the same after it | Have two POs created on staging for this test before the deployment: the PO of a work order for the customer "PR-INV-8 Customer" (its number is the work order's number) and an inventory PO for the vendor "PR-INV-8 Vendor". Both are still open. The "before" screenshot of the Purchase Orders list shows both numbers. |
| PR-INV-009 | Inventory PO numbers keep their own series at each location | Have a vendor created for this test, "PR-INV-9 Vendor", and an inventory part "PR-INV-9 Clamp" (part number PRINV9-CL, cost $2.00) at the location you work at. The "before" screenshot shows the number of the inventory PO made at the location you work at just before the deployment. |
| PR-INV-009-2 | Inventory PO numbers keep their own series at the second location | Work at a second location of this account (not the first location used by this test); the attached "before" screenshot was taken there. Have a vendor created for this test, "PR-INV-9b Vendor", and an inventory part "PR-INV-9b Clamp" (part number PRINV9B-CL, cost $2.00) at the second location. The "before" screenshot shows the number of the inventory PO made at the second location just before the deployment. |
| PR-INV-014-3 | Without Order parts the work-order Order control stays as before | Make sure Settings → Work Orders → 'Require Ordering Parts' is on. Have a work order created on staging for this test before the deployment, for the customer "PR-INV-14c Customer", with one approved line holding the vendor part "PR-INV-14c Pad" (part number PRINV14C-PAD, vendor "PR-INV-14c Vendor") in Auth To Order. Nothing has changed on it since. |
| PR-INV-015 | Ordering a part on an unapproved line is refused as before | Make sure Settings → Work Orders → 'Require Ordering Parts' is on. Have a work order created on staging for this test before the deployment, for the customer "PR-INV-15 Customer", with two lines: an estimate line, not approved, holding the vendor part "PR-INV-15 Strut" (part number PRINV15-STR, vendor "PR-INV-15 Vendor"), and an approved line holding the vendor part "PR-INV-15 Mount" (part number PRINV15-MNT, vendor "PR-INV-15 Vendor") in Auth To Order. The "before" screenshot shows both rows. Nothing has changed on it since. |
| PR-INV-016 | Turning on Order parts in a role still turns on See Financial Data | The "before" screenshot shows a new custom role right after "Order parts" was turned on in its Work orders section. |
| PR-INV-017-2 | A work order with received parts still cannot be deleted | Have a work order created on staging for this test before the deployment, for the customer "PR-INV-17b Customer", with the vendor part "PR-INV-17b Pump" (part number PRINV17B-PMP, vendor "PR-INV-17b Vendor", quantity 1) received on vendor invoice PR-INV-17b-1 and not returned. The "before" screenshot shows the message after trying to delete it. |
| PR-INV-021 | An invoiced work order's part quantity still cannot be changed | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off. Have a work order created on staging for this test before the deployment, for the customer "PR-INV-21 Customer", with one approved line holding the vendor part "PR-INV-21 Hose" (part number PRINV21-HSE, vendor "PR-INV-21 Vendor", quantity 2) ordered and not received; the work order is completed and invoiced. The "before" screenshot shows the try to change the quantity. |
| PR-INV-022 | Returns tab and Create Return page keep their layout and fields | Have a vendor invoice received on staging for this test before the deployment, PR-INV-22-1 from "PR-INV-22 Vendor", with the inventory part "PR-INV-22 Filter" (part number PRINV22-FLT, quantity 3, cost $8.00). |
| PR-INV-022-2 | Credits tab and Create Credit page keep their layout and fields | Have a vendor credit created on staging for this test before the deployment, PR-INV-22b-C1 from "PR-INV-22b Vendor" for $20.00, not applied. |
| PR-INV-035 | A PO line can still be ordered with a decimal quantity | Have a vendor "PR-INV-35 Vendor" and an inventory part "PR-INV-35 Coolant" (part number PRINV35-CL, cost $12.00) created for this test. The "before" screenshot shows the same steps with quantity 1.3. |
| PR-INV-035-2 | A decimal quantity can still be received and shows on the vendor invoice | Have an inventory PO created for this test for the vendor "PR-INV-35b Vendor", with one placed line: "PR-INV-35b Coolant" (part number PRINV35B-CL), quantity 1.3, cost $12.00. The "before" screenshot shows the vendor invoice page of the same receipt done before the deployment. |
| PR-INV-036 | PO and receipt dates still follow the location's time zone | Set the computer's time zone so its date is one day ahead of the location's local date (location on America/Denver time, computer on Asia/Karachi time, tested between 00:00 and 11:00 Karachi time). The "before" screenshots were taken the same way. Have a vendor "PR-INV-36 Vendor" with credit terms Net 7 and an inventory part "PR-INV-36 Filter" (part number PRINV36-FLT, cost $8.00) created for this test. Have a control vendor invoice for this test, PR-INV-36-C, received at midday location time on an earlier day, so its dates cannot move with the time zone. |
| PR-INV-037 | A PO cost of 1,000 or more keeps its comma grouping | Have a vendor "PR-INV-37 Vendor" and an inventory part "PR-INV-37 Engine" (part number PRINV37-ENG) created for this test. |
| PR-INV-038 | A work-order part with a $0.00 sell price can still be received | Have a work order created for this test for the customer "PR-INV-38 Customer", not invoiced, with the vendor part "PR-INV-38 Bulb" (part number PRINV38-BLB, vendor "PR-INV-38 Vendor", quantity 1, cost $4.00, sell price $0.00) ordered on its PO and not received. |
| PR-INV-040-3 | With Require Receiving off the Receive control stays as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off. Have a work order created for this test for the customer "PR-INV-40c Customer", with the vendor part "PR-INV-40c Pump" (part number PRINV40C-PMP, vendor "PR-INV-40c Vendor", quantity 1) ordered on its PO and not received. |
| PR-INV-041-3 | With Require Receiving off completion works as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off. Have a work order created for this test for the customer "PR-INV-41c Customer", with one approved line, its work done, holding the vendor part "PR-INV-41c Pump" (part number PRINV41C-PMP, vendor "PR-INV-41c Vendor", quantity 1) ordered on its PO and not received. The "before" screenshot shows the screen after clicking "Complete" on the line with the same set-up. |
| PR-INV-041-4 | With Require Receiving on invoicing waits for the receipt as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on. Have a work order created for this test for the customer "PR-INV-41d Customer", with one approved line, its work done, holding the vendor part "PR-INV-41d Pump" (part number PRINV41D-PMP, vendor "PR-INV-41d Vendor", quantity 1) ordered on its PO and not received. |
| PR-INV-049 | Vendor invoices saved before the deployment under one number stay separate | Have two work orders created on staging for this test before the deployment, for the customer "PR-INV-49 Customer", each with one part from "PR-INV-49 Vendor" received under the same vendor invoice number PR-INV-49-1, which saved two vendor invoices (one per work order's PO). The "before" screenshot of the Vendor Invoices list shows both rows. |
| PR-INV-049-2 | Editing an older shared-number vendor invoice without changing its number saves | The "before" screenshot of the screen named in the steps, same user, location and records, taken before deployment. |
| PR-INV-049-3 | Older vendor invoices with -1 and -2 numbers keep their numbers and export rows | Have two vendor invoices received on staging for this test before the deployment from "PR-INV-49c Vendor", numbered PR-INV-49c-88412-1 and PR-INV-49c-88412-2 (one per PO). The "before" screenshots show both rows on the Vendor Invoices list and their rows in the Vendor Bill Export for the same date range. |
| PR-INV-052 | The Vendors page and New Vendor keep their layout and fields | Have a carrier vendor created for this test with New Vendor, "PR-INV-52 Carrier", and a vendor "PR-INV-52 Vendor", both created on staging before the deployment. |
| PR-INV-054-3 | Waiting On Parts column defaults stay as before in both views | The "before" screenshot of the screen named in the steps, same user, location and records, taken before deployment. |
| PR-INV-056 | Vendor Invoices list keeps its Work Order column and other columns | Have vendor invoice PR-INV-56-1 received on staging for this test before the deployment, on the PO of a work order for the customer "PR-INV-56 Customer". Have vendor invoice PR-INV-56-2 received for this test after the deployment, on an inventory PO, with one line's cost left blank, so it shows "Needs Export Review". |
| PR-INV-062 | Received By shows N/A when no receiver is recorded | Have a second vendor invoice, PR-INV-62-2, received in ShopView by a named user for this test. |
| PR-INV-063 | Inventory Value and Vendor Bill Export keep their layouts | The "before" screenshots show the Inventory Value report and the Vendor Bill Export, each run with the same filters and dates as below. |
| PR-INV-067-2 | A number matching an inactive part shows the same inactive message | Have an inactive inventory part on staging at this location, "PR-INV-67b Bolt", with part number PRINV67B-55120. The "before" screenshot shows the message from the same steps. |
| PR-INV-068 | The Purchase Orders list keeps its columns | Have two POs on staging for this test: one placed inventory PO for "PR-INV-68 Vendor" created before the deployment, and one Draft PO for "PR-INV-68 Vendor" created after it. |
| PR-INV-074 | The Purchase Orders list still opens newest first | Have three inventory POs on staging for "PR-INV-74 Vendor", made before the deployment on three different days. |
| PR-INV-074-2 | The Purchase Orders search still matches note and ordered-by | Have an inventory PO on staging made before the deployment by "PR-INV-74b Tester" for "PR-INV-74b Vendor", with the note "PR-INV-74b Rush note". The "before" screenshots show the list searched by each value below. |
| PR-INV-074-3 | The Purchase Orders search still matches status, date and total | Have an inventory PO on staging made before the deployment for "PR-INV-74c Vendor", status Ordered, with a total of $437.19. The "before" screenshots show the list searched by each value below. |
| PR-INV-075 | The Work Order Audit Log is unchanged | The "before" screenshot shows the Work Order Audit Log filtered to the same work order and dates as below. |
| PR-INV-081 | With bookkeeping off nothing is sent to QuickBooks | Make sure this staging location is linked to a QuickBooks test company but bookkeeping is turned off in its settings. Have an inventory PO created for this test for "PR-INV-81 Vendor", with one placed line: "PR-INV-81 Filter" (part number PRINV81-FLT, quantity 1, cost $8.00). |
| PR-INV-083 | A pre-release PO still missing a vendor is not exported | Make sure this staging location is connected to QuickBooks with bookkeeping on. Have an inventory PO on staging created before the deployment with no vendor chosen, holding one line "PR-INV-83 Filter" (part number PRINV83-FLT, quantity 1, cost $8.00). |
| PR-INV-085 | Global search still finds a PO by vendor and part number | Have an inventory PO on staging made before the deployment for "PR-INV-85 Vendor", with one line "PR-INV-85 Filter" (part number PRINV85-FLT). The "before" screenshots show the global search results for each value below. |
| PR-INV-085-2 | Global search still finds a PO by part name and ordered-by name | Have an inventory PO on staging made before the deployment by "PR-INV-85b Tester" for "PR-INV-85b Vendor", with one line described "PR-INV-85b Wiper Blade". The "before" screenshots show the global search results for each value below. |
| PR-INV-087 | Receiving more than ordered still raises the PO quantity and total | Have an inventory PO created for this test for "PR-INV-87 Vendor", with one placed line: "PR-INV-87 Filter" (part number PRINV87-FLT, quantity 2, cost $5.00, line total $10.00). |
| PR-INV-088 | Purchase Orders and Vendor Invoices show only this location's records | Have, on staging, an inventory PO for "PR-INV-88 Vendor" received as vendor invoice PR-INV-88-1 at the first location, and another received as vendor invoice PR-INV-88-2 at the second location. |
| PR-INV-089-2 | The three Parts switches keep their descriptions | The "before" screenshot of the screen named in the steps, same user, location and records, taken before deployment. |
| PR-INV-090 | A received part with no part number creates no inventory item | Have a work order created for this test for the customer "PR-INV-90 Customer", with a vendor part that has no part number, described "PR-INV-90 Custom Bracket" (vendor "PR-INV-90 Vendor", quantity 1), ordered on its PO and not received. |
| PR-INV-093 | The message when a waiting part blocks completion reads as before | Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on. Have a work order created for this test for the customer "PR-INV-93 Customer", with one approved line, its work done, holding the vendor part "PR-INV-93 Pump" (part number PRINV93-PMP, vendor "PR-INV-93 Vendor", quantity 1) ordered on its PO and not received. The "before" screenshot shows the message from the same steps with the same set-up. |
| PR-INV-094 | An In Stock part counts in the line total only after Pick | Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is on. Have an inventory part created for this test, "PR-INV-94 Wiper" (part number PRINV94-WP, sell price $25.00), with Total Qty 5. Have a work order created for this test for the customer "PR-INV-94 Customer", with one approved line holding "PR-INV-94 Wiper" from inventory, quantity 1, not yet picked. The two "before" screenshots show the line's total before and after Pick with the same set-up. |
| PR-INV-095 | A received vendor part and a picked stock part show the same status as before | Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is on. Have a work order created for this test for the customer "PR-INV-95 Customer", with one approved line holding the vendor part "PR-INV-95 Pump" (part number PRINV95-PMP, vendor "PR-INV-95 Vendor") received on vendor invoice PR-INV-95-1, and the inventory part "PR-INV-95 Wiper" (part number PRINV95-WP) picked. The "before" screenshot shows the Parts tab of the same set-up. |
| PR-INV-096 | Create Return with a restocking fee totals the same as before | Have vendor invoice PR-INV-96-1 received for this test from "PR-INV-96 Vendor" (a vendor that charges tax), with one inventory line "PR-INV-96 Filter" (part number PRINV96-FLT, quantity 1, cost $100.00). The "before" screenshot shows Create Return filled in the same way: "PR-INV-96 Filter" with Qty To Return 1 and a restocking fee of $15.00. |

#### Traceability and state check
Each draft's `basis` lists the PRD requirement ids and the INVARIANTS row; `refs` gives the story ticket. State check (Rule 152) was done from the
requirements only. Expected results come from the PRD "as today" sentences (extracted verbatim, 100% read) or, where the PRD is silent, from the
"before" screenshot taken on staging; product code was used only to know what exists today, never as an expected result.


#### Held cases and their questions (`PO-QUESTIONS-ALL-2026-12-21.md`)
PR-INV-043, PR-INV-043-2 → question 64 · PR-INV-080 → question 119 · PR-INV-018 → question 120 · PR-INV-073 → question 121 · PR-INV-091 → question 122. Released after the re-check (the sources answer them): PR-INV-032, PR-INV-048, PR-INV-077.

#### Reading coverage (Rule 119)
| Source | Size | Read |
|---|---|---|
| build/skills/IDEAL-TEST-CASE-STANDARD.md | 181 lines | 1–181, 100% |
| requirements/REVIEW-DECISIONS-digest.md | 464 lines | 1–464, 100% |
| design-2026-12-21/FLOWS.md | 373 lines | 1–373, 100% |
| design-2026-12-21/DESIGN-VS-PRD.md | 808 lines | 1–40 plus every line on the screens these cases use (labels only, as the coordinator asked); the design-vs-PRD check itself is the design worker's (Rule 130) |
| v1-baseline/INVARIANTS.md, V1-BASELINE.md, RUN-LOG-digest.md, existing-cases.json | — | read in full in the first pass |
| requirements/RQ-part1..3.md | — | every requirement these cases cite, verbatim |
