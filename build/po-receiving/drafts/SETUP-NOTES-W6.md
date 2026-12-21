# W6 setup notes: Stories 14 and 15 (PO and Receiving)

How a tester creates each kind of record the W6 drafts need. Sources: `build/APP-ACTIONS-PLAYBOOK.md` (navigation table, Part History,
Finance tab, Data Import, §S parts set-up facts), PRD v146 (S1-R15, S1-R48, S2-R4, S4-R13, S4-R15, S5-R5, S5-R13, S6-R15, S6-R25, S6-R37,
S10-R1, S13-R57, S13-R44) and `v1-baseline/V1-BASELINE.md` (Receive Later). Labels new in this feature come from the PRD and the V2 design;
nothing here was checked on a build (no QA build exists). Every record name carries the case key, so cases never share data.

## Shared settings (each case says which it needs as a "Make sure" line)
- Settings → Work Orders → "Require Ordering Parts" on (parts wait on Auth To Order for an Order action) or off (S15-R32 staging case).
- Settings → Work Orders → "Require Receiving Parts Before Completion": off where a work order is invoiced with a part still on order
  (PR-S14-06, 07, 17, 18); on for Receive Later (PR-S15-31, PR-S15-S10).
- Settings → Work Orders → "Alternate purchase order numbering" (new, off by default, design 2.4) for PR-S15-S07.

## Records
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

## Staging-only records (folder "To be Run On Staging", Rules 149 and 151)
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
