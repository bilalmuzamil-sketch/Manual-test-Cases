# Setup notes — W8 "What must not change" (PO and Receiving, 21 Dec 2026)

For Claude sessions and the coordinator. No secrets here. Record names use the prefix PR-INV-<n> (split cases take a letter: PR-INV-4b, PR-INV-4c …);
part numbers are the same prefix without dashes (PRINV4B-…); vendor invoice numbers are the record prefix plus -1, -2.

## Roles (Settings → "Roles & Permissions" → "Create Custom Role", then Settings → "Staff" to give a user the role)
Each case's sign-in line names the exact rights. Make one role per distinct line, named after the case's record prefix (for example "PR-INV-51 Receiver"),
so a missing or extra right cannot leak between cases. Rights used: Vendor and order management → View / Create & Edit / Delete; Part Library and
Inventory → View / Create & Edit / Delete; See Financial Data; Work orders → Create & Edit / Order parts / Receive later; Work order lines → Create & Edit;
Part sales → Create & Edit; Invoicing and payments → Create & Edit; Settings → App Settings; Reports and Audit Logs access where named.

## Records
- **Vendor:** Parts → Vendors → "New Vendor" → name → "Save & Close". Credit terms (Net 7 / 15 / 30) on the vendor record where a case names them.
- **Inventory part:** Parts → Inventory → "New Inventory Part" → part number, description, cost, default bin, minimum → "Save & Close". Starting Total Qty and Avg Cost: receive an inventory PO at that cost first (for example 4 at $10.00 gives Avg Cost $10.00).
- **Inventory PO:** Parts → Purchase Orders → "New PO" → vendor → part line, quantity, cost → "Save & Close" (placed). Package lines: "Package" on, items per package.
- **Work order with an ordered vendor part:** new work order for the named customer → line → add vendor part (part number, vendor, quantity, cost, sell price) → approve the line → "Order" (with Settings → Work Orders → "Require Ordering Parts" on, where the case says so). The PO is the work order's PO.
- **Part sale with an ordered part:** new part sale → add vendor part → "Order" → mark Complete where named.
- **Receive:** PO row "Receive" (or the part's "Receive" on the work order) → tick → "Vendor Invoice #" → "Invoice Date" → "Receive Parts (1)". Partly received = set "Qty Received" lower.
- **Returned parts:** vendor invoice → "Create Return" → the part → save, then complete the return.
- **Vendor credit:** Returns → "Credits" tab → "Create Credit" → credit memo number and amount.
- **Vendor payment:** Vendor Invoices row ⋮ → payment action → amount, credits to apply → save (see `build/APP-ACTIONS-PLAYBOOK.md` §O6 for the four payment states).
- **Closed accounting period:** accounting settings → close the period that contains the invoice date (after receiving).
- **Held for export review:** receive an inventory line with the cost left blank → the vendor invoice shows "Needs Export Review".
- **Internal work order, closed:** new work order with type Internal → order the part → complete and close it.
- **QuickBooks / Accounting Hub:** use the staging test company connections already set up for the location; bookkeeping on unless the case says off. The vendor must be matched to a QuickBooks vendor before receiving (PR-INV-078).
- **Open API (PR-INV-084, -084-2):** an API key for the location; create a purchase order and read a vendor invoice through the Open API Purchase Orders and Vendor Invoices endpoints.
- **Accounting Hub failure (held PR-INV-080):** needs a developer to make the staging connection refuse sends; revisit after question W8-Q3.

## Staging cases (folder "To be Run On Staging", Rules 149 and 151)
Every case below is a before-and-after comparison or needs a record made before the release. **The coordinator (or a Claude session) must, on
staging, BEFORE this feature is deployed there:** create the named pre-release records, sign in as the named "<prefix> Tester" user at one fixed
location with a recorded app time-zone setting and browser/computer time zone, run the case's steps, and attach the "before" screenshots to the case.
Without them these cases cannot be judged. After deployment the same user, location and time zones are used for the "after" side.

| Draft | Title | Pre-release records and "before" screenshots |
|---|---|---|
| PR-INV-002 | Inventory Under-supplied filter lists the same parts as before | Have two inventory parts created on staging for this test before the deployment: "PR-INV-2 Low Filter" (part number PRINV2-LOW) with Total Qty 1 and a minimum of 4, and "PR-INV-2 Full Filter" (part number PRINV2-FULL) with Total Qty 10 and a minimum of 4. Neither has been received or sold since the "before" screenshot. |
| PR-INV-003-2 | Part History page keeps the same layout and entry names | Have an inventory part created on staging for this test before the deployment, "PR-INV-3b Air Filter" (part number PRINV3B-AF), received before the deployment on vendor invoice PR-INV-3b-1 (quantity 4, cost $6.00). Nothing else has happened to it since. |
| PR-INV-008 | PO numbers given before the deployment stay the same after it | Have two POs created on staging for this test before the deployment: the PO of a work order for the customer "PR-INV-8 Customer" (its number is the work order's number) and an inventory PO for the vendor "PR-INV-8 Vendor". Both are still open. The "before" screenshot of the Purchase Orders list shows both numbers. |
| PR-INV-009 | Inventory PO numbers keep their own series at each location | The "before" screenshot shows the number of the inventory PO made at the location you work at just before the deployment. |
| PR-INV-009-2 | Inventory PO numbers keep their own series at the second location | Work at a second location of this account (not the first location used by this test); the attached "before" screenshot was taken there. The "before" screenshot shows the number of the inventory PO made at the second location just before the deployment. |
| PR-INV-014-3 | Without Order parts the work-order Order control stays as before | Have a work order created on staging for this test before the deployment, for the customer "PR-INV-14c Customer", with one approved line holding the vendor part "PR-INV-14c Pad" (part number PRINV14C-PAD, vendor "PR-INV-14c Vendor") in Auth To Order. Nothing has changed on it since. |
| PR-INV-015 | Ordering a part on an unapproved line is refused as before | Have a work order created on staging for this test before the deployment, for the customer "PR-INV-15 Customer", with two lines: an estimate line, not approved, holding the vendor part "PR-INV-15 Strut" (part number PRINV15-STR, vendor "PR-INV-15 Vendor"), and an approved line holding the vendor part "PR-INV-15 Mount" (part number PRINV15-MNT, vendor "PR-INV-15 Vendor") in Auth To Order. The "before" screenshot shows both rows. Nothing has changed on it since. |
| PR-INV-016 | Turning on Order parts in a role still turns on See Financial Data | The "before" screenshot shows a new custom role right after "Order parts" was turned on in its Work orders section. |
| PR-INV-017-2 | A work order with received parts still cannot be deleted | Have a work order created on staging for this test before the deployment, for the customer "PR-INV-17b Customer", with the vendor part "PR-INV-17b Pump" (part number PRINV17B-PMP, vendor "PR-INV-17b Vendor", quantity 1) received on vendor invoice PR-INV-17b-1 and not returned. The "before" screenshot shows the message after trying to delete it. |
| PR-INV-021 | An invoiced work order's part quantity still cannot be changed | Have a work order created on staging for this test before the deployment, for the customer "PR-INV-21 Customer", with one approved line holding the vendor part "PR-INV-21 Hose" (part number PRINV21-HSE, vendor "PR-INV-21 Vendor", quantity 2) ordered and not received; the work order is completed and invoiced. The "before" screenshot shows the try to change the quantity. |
| PR-INV-022 | Returns tab and Create Return page keep their layout and fields | Have a vendor invoice received on staging for this test before the deployment, PR-INV-22-1 from "PR-INV-22 Vendor", with the inventory part "PR-INV-22 Filter" (part number PRINV22-FLT, quantity 3, cost $8.00). |
| PR-INV-022-2 | Credits tab and Create Credit page keep their layout and fields | Have a vendor credit created on staging for this test before the deployment, PR-INV-22b-C1 from "PR-INV-22b Vendor" for $20.00, not applied. |
| PR-INV-035 | A PO line can still be ordered with a decimal quantity | Have a vendor "PR-INV-35 Vendor" and an inventory part "PR-INV-35 Coolant" (part number PRINV35-CL, cost $12.00) created for this test. The "before" screenshot shows the same steps with quantity 1.3. |
| PR-INV-035-2 | A decimal quantity can still be received and shows on the vendor invoice | Have an inventory PO created for this test for the vendor "PR-INV-35b Vendor", with one placed line: "PR-INV-35b Coolant" (part number PRINV35B-CL), quantity 1.3, cost $12.00. The "before" screenshot shows the vendor invoice page of the same receipt done before the deployment. |
| PR-INV-036 | PO and receipt dates still follow the location's time zone | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-037 | A PO cost of 1,000 or more keeps its comma grouping | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-038 | A work-order part with a $0.00 sell price can still be received | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-040-3 | With Require Receiving off the Receive control stays as before | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-041-3 | With Require Receiving off completion works as before | Have a work order created for this test for the customer "PR-INV-41c Customer", with one approved line, its work done, holding the vendor part "PR-INV-41c Pump" (part number PRINV41C-PMP, vendor "PR-INV-41c Vendor", quantity 1) ordered on its PO and not received. The "before" screenshot shows the completion window of the same set-up. |
| PR-INV-041-4 | With Require Receiving on invoicing waits for the receipt as before | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-049 | Vendor invoices saved before the deployment under one number stay separate | Have two work orders created on staging for this test before the deployment, for the customer "PR-INV-49 Customer", each with one part from "PR-INV-49 Vendor" received under the same vendor invoice number PR-INV-49-1, which saved two vendor invoices (one per work order's PO). The "before" screenshot of the Vendor Invoices list shows both rows. |
| PR-INV-049-2 | Editing an older shared-number vendor invoice without changing its number saves | Use the staging site. Have two work orders created on staging for this test before the deployment, for the customer "PR-INV-49b Customer", each with one part from "PR-INV-49b Vendor" received under the same vendor invoice number PR-INV-49b-1, which saved two vendor invoices. Both are unpaid, in an open accounting period. |
| PR-INV-049-3 | Older vendor invoices with -1 and -2 numbers keep their numbers and export rows | Have two vendor invoices received on staging for this test before the deployment from "PR-INV-49c Vendor", numbered PR-INV-49c-88412-1 and PR-INV-49c-88412-2 (one per PO). The "before" screenshots show both rows on the Vendor Invoices list and their rows in the Vendor Bill Export for the same date range. |
| PR-INV-052 | The Vendors page and New Vendor keep their layout and fields | Have a carrier vendor created for this test with New Vendor, "PR-INV-52 Carrier", and a vendor "PR-INV-52 Vendor", both created on staging before the deployment. |
| PR-INV-054-3 | Waiting On Parts column defaults stay as before in both views | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-056 | Vendor Invoices list keeps its Work Order column and other columns | Have vendor invoice PR-INV-56-1 received on staging for this test before the deployment, on the PO of a work order for the customer "PR-INV-56 Customer". |
| PR-INV-062 | Received By shows N/A when no receiver is recorded | Use the staging site. Have a vendor invoice on staging with no receiver recorded, made before the deployment for this test: PR-INV-62-1 from "PR-INV-62 Vendor" (for example one saved through the Open API, which records no receiver). |
| PR-INV-063 | Inventory Value and Vendor Bill Export keep their layouts | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-067-2 | A number matching an inactive part shows the same inactive message | Have an inactive inventory part on staging at this location, "PR-INV-67b Bolt", with part number PRINV67B-55120. The "before" screenshot shows the message from the same steps. |
| PR-INV-068 | The Purchase Orders list keeps its columns | Have two POs on staging for this test: one placed inventory PO for "PR-INV-68 Vendor" created before the deployment, and one Draft PO for "PR-INV-68 Vendor" created after it. |
| PR-INV-074 | The Purchase Orders list still opens newest first | Have three inventory POs on staging for "PR-INV-74 Vendor", made before the deployment on three different days. |
| PR-INV-074-2 | The Purchase Orders search still matches note and ordered-by | Have an inventory PO on staging made before the deployment by "PR-INV-74b Tester" for "PR-INV-74b Vendor", with the note "PR-INV-74b Rush note". The "before" screenshots show the list searched by each value below. |
| PR-INV-074-3 | The Purchase Orders search still matches status, date and total | Have an inventory PO on staging made before the deployment for "PR-INV-74c Vendor", status Ordered, with a total of $437.19. The "before" screenshots show the list searched by each value below. |
| PR-INV-075 | The Work Order Audit Log is unchanged | The "before" screenshot shows the Work Order Audit Log filtered to the same work order and dates as below. |
| PR-INV-081 | With bookkeeping off nothing is sent to QuickBooks | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-083 | A pre-release PO still missing a vendor is not exported | Have an inventory PO on staging created before the deployment with no vendor chosen, holding one line "PR-INV-83 Filter" (part number PRINV83-FLT, quantity 1, cost $8.00). |
| PR-INV-085 | Global search still finds a PO by vendor and part number | Have an inventory PO on staging made before the deployment for "PR-INV-85 Vendor", with one line "PR-INV-85 Filter" (part number PRINV85-FLT). The "before" screenshots show the global search results for each value below. |
| PR-INV-085-2 | Global search still finds a PO by part name and ordered-by name | Have an inventory PO on staging made before the deployment by "PR-INV-85b Tester" for "PR-INV-85b Vendor", with one line described "PR-INV-85b Wiper Blade". The "before" screenshots show the global search results for each value below. |
| PR-INV-087 | Receiving more than ordered still raises the PO quantity and total | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-088 | Purchase Orders and Vendor Invoices show only this location's records | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-089-2 | The three Parts switches keep their descriptions | Screenshot of the screen named in the steps, same records, taken before deployment. |
| PR-INV-090 | A received part with no part number creates no inventory item | Screenshot of the screen named in the steps, same records, taken before deployment. |

## Traceability and state check
Each draft's `basis` lists the PRD requirement ids and the INVARIANTS row; `refs` gives the story ticket. State check (Rule 152) was done from the
requirements only. Expected results come from the PRD "as today" sentences (extracted verbatim, 100% read) or, where the PRD is silent, from the
"before" screenshot taken on staging; product code was used only to know what exists today, never as an expected result.
