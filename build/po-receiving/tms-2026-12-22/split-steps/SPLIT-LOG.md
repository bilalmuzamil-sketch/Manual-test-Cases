# PO and Receiving - Rule 135 split log (22 Dec 2026)

QA lead, 22 Dec 2026: "1. Yes, split them and write everything". One UI action per step; each step keeps one "Step N:" result; the result of a bundled step stays on the step whose action produces it; intermediate steps get a short observable result. Nothing else in a case changes except step-number references (Rule 134 per-part record in SPLIT-LOG.json).

- Cases split: 423 (held 45, developer-only 4); steps split: 508 {'navigation path': 469, 'manual': 30, 'fill-in line': 9}
- Added to NEXT-WRITE-LIST.json as updates: 404; write list now {'create': 32, 'update': 541, 'total': 573, 'held': 66}
- Coverage (Rule 155): no step and no result was removed; every original result is kept word for word on the step that produces it, except where one bundled result described two separate actions and was divided between them (listed below with before/after).

## Reviewed by hand and not split

- PR-S1-46 step 4: one UI action (next page); noting the part number is reading, not a UI action (Rule 136 5a)
- PR-S2-29 step 5: one UI action (open the part); "look under Part Lifecycle" is reading
- PR-S6-11 step 5: one repeated key (Tab) with writing down; no second control
- PR-S6-11 step 10: same as step 5
- PR-S6-82 step 5: HELD case; the sources do not say whether the split is one control or two fields - splitting would invent a UI; left for the PO answer that releases the case
- PR-S8-01 step 4: precondition-like action done as another user ("complete the job line"); the sources give no click path to split into
- PR-S15-S08 step 4: one screenshot
- PR-S13-76 step 8: one tick

## Every case changed (before -> after)

### PR-S1-80 (steps 8 -> 9)

- step 6 (manual): `Tick both rows.` => The bar shows.
  - `Tick the row of "PR-S1-80-ROTOR".` => "PR-S1-80-ROTOR" is ticked.
  - `Tick the row of "PR-S1-80-PAD".` => "PR-S1-80-PAD" is ticked. | The bar shows.

### PR-S2-32 (steps 13 -> 16)

- step 7 (navigation path): `Open "PR-S2-32-FILTER" in Edit Inventory Part from Parts → Inventory.` => The part's own vendor is still "PR-S2-32 Vendor".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S2-32-FILTER" in the Inventory list to open Edit Inventory Part.` => The part's own vendor is still "PR-S2-32 Vendor".
- step 8 (manual): `Set Min to 30 and save the part.` => Min is 30.
  - `Type 30 in "Min".` => "Min" reads 30.
  - `Save the part.` => Min is 30.

### PR-S2-39 (steps 13 -> 15)

- step 13 (navigation path): `Open "PR-S2-39-FILTER" in Parts → Inventory.` => Total Qty is 7 (2 + 5 = 7).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S2-39-FILTER" in the Inventory list.` => Total Qty is 7 (2 + 5 = 7).

### PR-S3-10 (steps 10 -> 11)

- step 10 (manual): `Open "Tasks" and the "Receive" tab.` => "PR-S3-10 Wiper" is listed in the part sale's group on the Receive tab
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => "PR-S3-10 Wiper" is listed in the part sale's group on the Receive tab

### PR-S6-02 (steps 10 -> 11)

- step 9 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-04 (steps 10 -> 11)

- step 9 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-05 (steps 10 -> 11)

- step 9 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-07 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-08 (steps 9 -> 10)

- step 4 (manual): `Click the "Group By" chip and choose "Vendor".` => The chip reads "Group By: Vendor" and the parts are grouped under "PR-S6-8 Napa" and "PR-S6-8 Valley".
  - `Click the "Group By" chip.` => The Group By choices open.
  - `Choose "Vendor".` => The chip reads "Group By: Vendor" and the parts are grouped under "PR-S6-8 Napa" and "PR-S6-8 Valley".

### PR-S6-11 (steps 10 -> 11)

- step 7 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-12 [held] (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-15 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-16 (steps 11 -> 13)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 10 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-17 (steps 14 -> 15)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-18 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-19 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-20 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-21 (steps 9 -> 10)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-23 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-24 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-25 (steps 10 -> 12)

- step 10 (manual): `Open the work order's PO from "Parts" and then "Purchase Orders".` => The PO line shows part number "PR-S6-25 Hose-2" and description "Upper radiator hose".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the work order's PO from the list.` => The PO line shows part number "PR-S6-25 Hose-2" and description "Upper radiator hose".

### PR-S6-26 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-27 (steps 8 -> 10)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 7 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-30 (steps 12 -> 13)

- step 8 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-31 [held] (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-35 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-37 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-40 (steps 11 -> 13)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 7 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-41 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-43 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-45 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-46 (steps 6 -> 7)

- step 5 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-47 (steps 11 -> 12)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-48 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-49 [held] (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-50 (steps 17 -> 19)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 8 (manual): `Type "PR-S6-50 Filter" as the part number and choose it from the suggestions.` => The row shows "PR-S6-50 Filter".
  - `Type "PR-S6-50 Filter" as the part number.` => "PR-S6-50 Filter" is offered in the suggestions.
  - `Choose "PR-S6-50 Filter" from the suggestions.` => The row shows "PR-S6-50 Filter".

### PR-S6-51 (steps 6 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 5 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-52 (steps 11 -> 12)

- step 10 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-55 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list shows the PO's total as $1,234.50 with no CAD or USD label.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-56 (steps 11 -> 12)

- step 8 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-58 (steps 9 -> 11)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 4 (manual): `Type "PR-S6-58 Hose" as the part number and choose the work order's "PR-S6-58 Hose".` => The row shows "PR-S6-58 Hose" for the work order.
  - `Type "PR-S6-58 Hose" as the part number.` => The work order's "PR-S6-58 Hose" is offered in the suggestions.
  - `Choose the work order's "PR-S6-58 Hose".` => The row shows "PR-S6-58 Hose" for the work order.

### PR-S6-60 (steps 12 -> 13)

- step 11 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-63 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-64 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-65 [held] (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-68 (steps 11 -> 13)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 7 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-72 (steps 14 -> 18)

- step 8 (manual): `Fill in the line: "Part Number" "PR-S6-72 Pad", "Description" "Brake pad", "Cost" 30.00, "Sell Price" 50.00, "Qty" 1.` => "Total" reads $30.00 (1 × $30.00).
  - `Type "PR-S6-72 Pad" in "Part Number".` => "Part Number" reads "PR-S6-72 Pad".
  - `Type "Brake pad" in "Description".` => "Description" reads "Brake pad".
  - `Type 30.00 in "Cost".` => "Cost" reads 30.00.
  - `Type 50.00 in "Sell Price".` => "Sell Price" reads 50.00.
  - `Type 1 in "Qty".` => "Total" reads $30.00 (1 × $30.00).

### PR-S6-75 (steps 19 -> 37)

- step 6 (fill-in line): `Fill in the new line: "PR-S6-75 Filter", "Oil filter", destination "Inventory", cost 10.00, quantity 2.` => The line "Total" reads $20.00 (2 × $10.00).
  - `Type "PR-S6-75 Filter" in "Part Number".` => "Part Number" reads "PR-S6-75 Filter".
  - `Type "Oil filter" in "Description".` => "Description" reads "Oil filter".
  - `Choose "Inventory" in "Destination".` => "Destination" reads "Inventory".
  - `Type 10.00 in "Cost".` => "Cost" reads 10.00.
  - `Type 2 in "Qty".` => The line "Total" reads $20.00 (2 × $10.00).
- step 8 (fill-in line): `Fill in the new line: "PR-S6-75 Belt", "Belt", destination "Inventory", cost 20.00, quantity 1.` => The line "Total" reads $20.00.
  - `Type "PR-S6-75 Belt" in "Part Number".` => "Part Number" reads "PR-S6-75 Belt".
  - `Type "Belt" in "Description".` => "Description" reads "Belt".
  - `Choose "Inventory" in "Destination".` => "Destination" reads "Inventory".
  - `Type 20.00 in "Cost".` => "Cost" reads 20.00.
  - `Type 1 in "Qty".` => The line "Total" reads $20.00.
- step 10 (fill-in line): `Fill in the new line: "PR-S6-75 Hose", "Hose", destination the work order whose PO holds "PR-S6-75 Wiper", cost 40.00, sell price 60.00, quantity 1.` => The line "Total" reads $40.00.
  - `Type "PR-S6-75 Hose" in "Part Number".` => "Part Number" reads "PR-S6-75 Hose".
  - `Type "Hose" in "Description".` => "Description" reads "Hose".
  - `Choose the work order whose PO holds "PR-S6-75 Wiper" in "Destination".` => "Destination" shows the work order whose PO holds "PR-S6-75 Wiper".
  - `Type 40.00 in "Cost".` => "Cost" reads 40.00.
  - `Type 60.00 in "Sell Price".` => "Sell Price" reads 60.00.
  - `Type 1 in "Qty".` => The line "Total" reads $40.00.
- step 12 (fill-in line): `Fill in the new line: "PR-S6-75 Pad", "Brake pad", destination the second work order, cost 30.00, sell price 45.00, quantity 1.` => The line "Total" reads $30.00 and the receipt "Total" reads $110.00 ($20.00 + $20.00 + $40.00 + $30.00).
  - `Type "PR-S6-75 Pad" in "Part Number".` => "Part Number" reads "PR-S6-75 Pad".
  - `Type "Brake pad" in "Description".` => "Description" reads "Brake pad".
  - `Choose the second work order in "Destination".` => "Destination" shows the second work order.
  - `Type 30.00 in "Cost".` => "Cost" reads 30.00.
  - `Type 45.00 in "Sell Price".` => "Sell Price" reads 45.00.
  - `Type 1 in "Qty".` => The line "Total" reads $30.00 and the receipt "Total" reads $110.00 ($20.00 + $20.00 + $40.00 + $30.00).

### PR-S6-76 (steps 11 -> 20)

- step 6 (fill-in line): `Fill in the new line: "PR-S6-76 Filter", "Oil filter", destination "Inventory", cost 10.00, quantity 3.` => The line "Total" reads $30.00 (3 × $10.00).
  - `Type "PR-S6-76 Filter" in "Part Number".` => "Part Number" reads "PR-S6-76 Filter".
  - `Type "Oil filter" in "Description".` => "Description" reads "Oil filter".
  - `Choose "Inventory" in "Destination".` => "Destination" reads "Inventory".
  - `Type 10.00 in "Cost".` => "Cost" reads 10.00.
  - `Type 3 in "Qty".` => The line "Total" reads $30.00 (3 × $10.00).
- step 8 (fill-in line): `Fill in the new line: "PR-S6-76 Belt", "Belt", destination "Inventory", cost 25.00, quantity 1.` => "Subtotal" reads $55.00 ($30.00 + $25.00), "Tax" reads $2.75 (5% of $55.00) and "Total" reads $57.75. | The grey hint under "Total" reads "Check this against the total on the vendor invoice."
  - `Type "PR-S6-76 Belt" in "Part Number".` => "Part Number" reads "PR-S6-76 Belt".
  - `Type "Belt" in "Description".` => "Description" reads "Belt".
  - `Choose "Inventory" in "Destination".` => "Destination" reads "Inventory".
  - `Type 25.00 in "Cost".` => "Cost" reads 25.00.
  - `Type 1 in "Qty".` => "Subtotal" reads $55.00 ($30.00 + $25.00), "Tax" reads $2.75 (5% of $55.00) and "Total" reads $57.75. | The grey hint under "Total" reads "Check this against the total on the vendor invoice."
- step 10 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-77 (steps 14 -> 16)

- step 6 (manual): `Type "PR-S6-77 Filter" in "Part Number" and choose it from the suggestions.` => The line shows "PR-S6-77 Filter" and its description.
  - `Type "PR-S6-77 Filter" in "Part Number".` => "PR-S6-77 Filter" is offered in the suggestions.
  - `Choose "PR-S6-77 Filter" from the suggestions.` => The line shows "PR-S6-77 Filter" and its description.
- step 10 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-79 (steps 10 -> 16)

- step 6 (fill-in line): `Fill in the new line: "PR-S6-79 Filter", "Oil filter", destination "Inventory", cost 10.00, quantity 1.` => "Total" reads $10.00.
  - `Type "PR-S6-79 Filter" in "Part Number".` => "Part Number" reads "PR-S6-79 Filter".
  - `Type "Oil filter" in "Description".` => "Description" reads "Oil filter".
  - `Choose "Inventory" in "Destination".` => "Destination" reads "Inventory".
  - `Type 10.00 in "Cost".` => "Cost" reads 10.00.
  - `Type 1 in "Qty".` => "Total" reads $10.00.
- step 8 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 10 (navigation path): `Open "Parts" and then "Purchase Orders".` => Exactly one new inventory PO holds "PR-S6-79 Filter".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S6-80 (steps 12 -> 15)

- step 6 (fill-in line): `Fill in the new line: "PR-S6-80 Filter", "Oil filter", cost 10.00, quantity 1.` => "Destination" reads "Inventory".
  - `Type "PR-S6-80 Filter" in "Part Number".` => "Part Number" reads "PR-S6-80 Filter".
  - `Type "Oil filter" in "Description".` => "Description" reads "Oil filter".
  - `Type 10.00 in "Cost".` => "Cost" reads 10.00.
  - `Type 1 in "Qty".` => "Destination" reads "Inventory".

### PR-S6-81 (steps 12 -> 17)

- step 6 (fill-in line): `Fill in the new line: "PR-S6-81 Filter", "Oil filter", destination "Inventory", cost 10.00, quantity 1.` => "Total" reads $10.00.
  - `Type "PR-S6-81 Filter" in "Part Number".` => "Part Number" reads "PR-S6-81 Filter".
  - `Type "Oil filter" in "Description".` => "Description" reads "Oil filter".
  - `Choose "Inventory" in "Destination".` => "Destination" reads "Inventory".
  - `Type 10.00 in "Cost".` => "Cost" reads 10.00.
  - `Type 1 in "Qty".` => "Total" reads $10.00.
- step 11 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S6-83 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders" on staging.` => The Purchase Orders list opens.
  - `On staging, click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S7-02 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-03 (steps 7 -> 9)

- step 1 (navigation path): `Open "Parts" and then "Returns".` => The Returns page opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
- step 5 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-04 (steps 4 -> 6)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 3 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-05 (steps 3 -> 5)

- step 1 (navigation path): `Open "Parts" and then "Returns".` => The Returns page opens with no "Create Return" button, so this role cannot open the Create Return page.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
- step 2 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-06 (steps 11 -> 14)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 7 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 11 (navigation path): `Open "Parts" and then "Returns".` => The return of 1 "PR-S7-6 Filter" is listed as its own record, separate from the receipt on "PR-S7-6-320".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.

### PR-S7-07 [held] (steps 10 -> 12)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 8 (navigation path): `Open "Parts" and then "Returns".` => The Returns page opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.

### PR-S7-08 (steps 4 -> 5)

- step 3 (navigation path): `Open "Parts" and then "Returns".` => The Returns page opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.

### PR-S7-09 [held] (steps 5 -> 6)

- step 3 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-10 (steps 16 -> 18)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 9 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-11 (steps 9 -> 12)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 7 (navigation path): `Open "Parts" and then "Returns".` => The Returns page opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
- step 9 (navigation path): `Open "Parts" and then "Vendor Invoices".` => Vendor invoice "PR-S7-11-330" still shows paid, total $20.00. | Vendor invoice "PR-S7-11-331" still shows $25.00 owing; the credit was not applied to it and no refund was recorded.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-12 (steps 11 -> 13)

- step 1 (navigation path): `Open "Parts" and then "Purchase Orders".` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 6 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S7-13 (steps 9 -> 11)

- step 1 (navigation path): `Open "Parts" and then "Vendor Invoices".` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 9 (navigation path): `Open "Parts" and then "Returns".` => No return of "PR-S7-13 Filter" was recorded.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.

### PR-S8-01 (steps 7 -> 8)

- step 7 (navigation path): `Open "Parts" and then "Vendor Invoices".` => No vendor invoice exists for "PR-S8-1 Filter"; the packing slip added nothing. | The Vendor Invoices list opens with its search box.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S8-02 (steps 8 -> 9)

- step 8 (navigation path): `Open "Parts" and then "Vendor Invoices".` => No vendor invoice exists for "PR-S8-2 Filter", while the list shows.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S8-06 (steps 13 -> 14)

- step 13 (navigation path): `Open "Parts" and then "Vendor Invoices".` => Vendor invoice "PR-S8-6-70" is listed with total $160.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-14 (steps 7 -> 10)

- step 5 (navigation path): `Open "PR-S9-14 Oil Filter" from Parts → Inventory.` => The quantity in stock reads 4. | Avg Cost reads $12.50 (4 × $12.50 ÷ 4), not $0.00. | Sell Price reads $18.75 ($12.50 + 50%).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-14 Oil Filter" in the Inventory list.` => The quantity in stock reads 4. | Avg Cost reads $12.50 (4 × $12.50 ÷ 4), not $0.00. | Sell Price reads $18.75 ($12.50 + 50%).
- step 6 (navigation path): `Go to Parts → Purchase Orders.` => The PO that holds the filters shows "Partial Delivery".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S9-15 (steps 7 -> 10)

- step 5 (navigation path): `Open "PR-S9-15 Air Filter" from Parts → Inventory.` => The quantity in stock reads 9. | Avg Cost reads $8.50. | Sell Price reads $12.75 ($8.50 + 50%).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-15 Air Filter" in the Inventory list.` => The quantity in stock reads 9. | Avg Cost reads $8.50. | Sell Price reads $12.75 ($8.50 + 50%).
- step 6 (navigation path): `Go to Parts → Purchase Orders.` => The PO that holds the filters shows "Partial Delivery".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S9-16 (steps 3 -> 5)

- step 3 (navigation path): `Open "PR-S9-16 Spark Plug" from Parts → Inventory.` => The quantity in stock reads 8. | Avg Cost reads $9.00 ((6 × $8.00 + 2 × $12.00) ÷ 8 = $72.00 ÷ 8), not the simple average $10.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-16 Spark Plug" in the Inventory list.` => The quantity in stock reads 8. | Avg Cost reads $9.00 ((6 × $8.00 + 2 × $12.00) ÷ 8 = $72.00 ÷ 8), not the simple average $10.00.

### PR-S9-17 (steps 4 -> 6)

- step 4 (navigation path): `Open "PR-S9-17 Cabin Filter" from Parts → Inventory.` => Avg Cost reads $10.00. | Sell Price reads $14.00 ($10.00 + 40% from the category's matrix), not $15.00 from the default matrix.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-17 Cabin Filter" in the Inventory list.` => Avg Cost reads $10.00. | Sell Price reads $14.00 ($10.00 + 40% from the category's matrix), not $15.00 from the default matrix.

### PR-S9-18 (steps 4 -> 6)

- step 4 (navigation path): `Open "PR-S9-18 Wiper" from Parts → Inventory.` => Avg Cost reads $10.00. | Sell Price still reads $25.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-18 Wiper" in the Inventory list.` => Avg Cost reads $10.00. | Sell Price still reads $25.00.

### PR-S9-19 (steps 3 -> 5)

- step 3 (navigation path): `Open "PR-S9-19 Bulb" from Parts → Inventory.` => The quantity in stock reads 10. | Avg Cost reads $0.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-19 Bulb" in the Inventory list.` => The quantity in stock reads 10. | Avg Cost reads $0.00.

### PR-S9-20 (steps 7 -> 10)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Open "PR-S9-20 Bulb" from Parts → Inventory.` => The quantity in stock reads 6. | Avg Cost reads $5.00 (6 × $5.00 ÷ 6).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-20 Bulb" in the Inventory list.` => The quantity in stock reads 6. | Avg Cost reads $5.00 (6 × $5.00 ÷ 6).

### PR-S9-21 [held] (steps 6 -> 9)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Open "PR-S9-21 Belt" from Parts → Inventory.` => The quantity in stock reads 10. | Avg Cost reads the value the PO gives in answer to the question on this case.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-21 Belt" in the Inventory list.` => The quantity in stock reads 10. | Avg Cost reads the value the PO gives in answer to the question on this case.

### PR-S9-22 (steps 7 -> 10)

- step 1 (navigation path): `Go to Parts → Purchase Orders.` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 7 (navigation path): `Open "PR-S9-22 Hose" from Parts → Inventory.` => The quantity in stock reads 10. | Avg Cost reads $8.50. | Sell Price reads $12.75 ($8.50 + 50%).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-22 Hose" in the Inventory list.` => The quantity in stock reads 10. | Avg Cost reads $8.50. | Sell Price reads $12.75 ($8.50 + 50%).

### PR-S9-23 (steps 5 -> 7)

- step 5 (navigation path): `Open "PR-S9-23 Fuse" from Parts → Inventory.` => The quantity in stock reads 5. | Avg Cost reads $9.00, the PO's cost.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-23 Fuse" in the Inventory list.` => The quantity in stock reads 5. | Avg Cost reads $9.00, the PO's cost.

### PR-S9-24 (steps 6 -> 9)

- step 4 (navigation path): `Open "PR-S9-24 Gasket" from Parts → Inventory.` => Avg Cost reads $8.50, not $8.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-24 Gasket" in the Inventory list.` => Avg Cost reads $8.50, not $8.00.
- step 5 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-25 (steps 4 -> 7)

- step 3 (navigation path): `Open "PR-S9-25 Seal" from Parts → Inventory.` => The quantity in stock reads 10, not 20. | Avg Cost reads $8.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-25 Seal" in the Inventory list.` => The quantity in stock reads 10, not 20. | Avg Cost reads $8.00.
- step 4 (navigation path): `Go to Parts → Vendor Invoices.` => Vendor invoice 92501 is listed once, with a total of $80.00 (10 × $8.00).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-28 (steps 9 -> 10)

- step 7 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-32 (steps 6 -> 7)

- step 5 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-35 (steps 9 -> 10)

- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-37 (steps 8 -> 12)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => An additional vendor invoice of $10.00 (10 × ($9.00 − $8.00)) is linked to vendor invoice 93701. | Vendor invoice 93701 still totals $80.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 7 (navigation path): `Open "PR-S9-37 Filter" from Parts → Inventory.` => The quantity in stock reads 6. | Avg Cost reads $9.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-37 Filter" in the Inventory list.` => The quantity in stock reads 6. | Avg Cost reads $9.00.

### PR-S9-38 (steps 7 -> 9)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => An additional vendor invoice of $13.00 ($93.00 − $80.00) is linked to vendor invoice 93801.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-39 (steps 7 -> 8)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-40 (steps 6 -> 9)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Open "PR-S9-40 Clamp" from Parts → Inventory.` => The quantity in stock reads 8. | Avg Cost reads $5.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-40 Clamp" in the Inventory list.` => The quantity in stock reads 8. | Avg Cost reads $5.00.

### PR-S9-41 (steps 6 -> 8)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => An additional vendor invoice of $10.00 (10 × $1.00) is linked to vendor invoice 94101. | Vendor invoice 94101 still totals $100.00 with $50.00 paid.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-42 (steps 7 -> 11)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => The correction shows the hold reason "Closed period correction waiting for confirmation". | It is dated in December 2026, the first open period.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 7 (navigation path): `Open "PR-S9-42 Rotor" from Parts → Inventory.` => Avg Cost still reads $8.00 while the correction waits. | The quantity in stock still reads 10.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-42 Rotor" in the Inventory list.` => Avg Cost still reads $8.00 while the correction waits. | The quantity in stock still reads 10.

### PR-S9-43 (steps 4 -> 7)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 4 (navigation path): `Open "PR-S9-43 Rotor" from Parts → Inventory.` => Avg Cost reads $9.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-43 Rotor" in the Inventory list.` => Avg Cost reads $9.00.

### PR-S9-44 (steps 9 -> 12)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 9 (navigation path): `Open "PR-S9-44 Rotor" from Parts → Inventory.` => Avg Cost reads $8.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-44 Rotor" in the Inventory list.` => Avg Cost reads $8.00.

### PR-S9-45 (steps 7 -> 11)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => No row shows "Closed period correction waiting for confirmation". | The correction of 94501 is listed with no hold reason.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 7 (navigation path): `Open "PR-S9-45 Rotor" from Parts → Inventory.` => Avg Cost reads $9.00 straight away.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-45 Rotor" in the Inventory list.` => Avg Cost reads $9.00 straight away.

### PR-S9-46 (steps 4 -> 5)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-47 (steps 4 -> 5)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-48 (steps 4 -> 7)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 4 (navigation path): `Open "PR-S9-48 Rotor" from Parts → Inventory.` => Avg Cost reads $9.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S9-48 Rotor" in the Inventory list.` => Avg Cost reads $9.00.

### PR-S9-49 (steps 5 -> 6)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-50 (steps 2 -> 3)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-51 (steps 5 -> 6)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-52 (steps 6 -> 7)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-54 (steps 5 -> 6)

- step 4 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-55 [held] (steps 7 -> 8)

- step 2 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-59 (steps 6 -> 7)

- step 4 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S9-60 [held] (steps 6 -> 7)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-02 (steps 4 -> 5)

- step 3 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-03 (steps 7 -> 8)

- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-07 [held] (steps 3 -> 4)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-08 (steps 8 -> 9)

- step 7 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-11 (steps 1 -> 2)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens with its search box. | "Record Carrier Invoice" does not show.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-12 (steps 7 -> 8)

- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-14 (steps 7 -> 8)

- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-16 (steps 5 -> 6)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-17 (steps 5 -> 6)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-18 (steps 8 -> 11)

- step 6 (navigation path): `Open "PR-S10-18 Part A" from Parts → Inventory.` => Avg Cost reads $20.00, not $22.00. | Sell Price reads $30.00 ($20.00 + 50%), worked out with no freight share.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S10-18 Part A" in the Inventory list.` => Avg Cost reads $20.00, not $22.00. | Sell Price reads $30.00 ($20.00 + 50%), worked out with no freight share.
- step 7 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-19 (steps 9 -> 12)

- step 7 (navigation path): `Open "PR-S10-19 Stock A" from Parts → Inventory.` => Avg Cost reads $20.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
  - `Click "PR-S10-19 Stock A" in the Inventory list.` => Avg Cost reads $20.00.
- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-20 (steps 1 -> 3)

- step 1 (navigation path): `Go to Administration → Integrations → QuickBooks.` => The QuickBooks settings page opens. | A "Freight account" row shows beside "Cost of Parts", under the "ShopView Accounts" and "QuickBooks Accounts" headings. | The section shows without opening "Advanced mapping".
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "QuickBooks" under "Integrations" in the left navigation.` => The QuickBooks settings page opens. | A "Freight account" row shows beside "Cost of Parts", under the "ShopView Accounts" and "QuickBooks Accounts" headings. | The section shows without opening "Advanced mapping".

### PR-S10-23 (steps 12 -> 14)

- step 4 (navigation path): `Go to Parts → Purchase Orders.` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 11 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-25 (steps 10 -> 11)

- step 10 (navigation path): `Go to Parts → Vendor Invoices.` => Vendor invoice P102501 from "PR-S10-25 Carrier" is listed with a total of $31.50 ($30.00 + 5% tax). | Its row shows no work order, part sale or PO. | Vendor invoice 102501 from "PR-S10-25 Vendor" totals $20.00 (1 × $20.00) with no freight added.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-26 (steps 8 -> 9)

- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => No vendor invoice from "PR-S10-26 Carrier" is listed; vendor invoices of other vendors still show.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-27 (steps 8 -> 9)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-28 (steps 7 -> 8)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-29 (steps 9 -> 11)

- step 1 (navigation path): `Go to Parts → Vendors.` => "New Vendor" shows above the vendor list.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendors" in the Parts left navigation.` => The Vendors list opens.
- step 5 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-30 (steps 7 -> 8)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-32 (steps 6 -> 7)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-33 (steps 7 -> 8)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-35 (steps 8 -> 9)

- step 7 (navigation path): `Go to Parts → Vendor Invoices.` => Vendor invoice 103501 is listed once, total $50.00 ($40.00 + $10.00 freight).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-38 (steps 8 -> 9)

- step 7 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S10-39 [held] (steps 8 -> 9)

- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => Vendor invoice P103901 from "PR-S10-39 Carrier" is listed or not as the PO's answer to the question on this case says.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-01 (steps 9 -> 10)

- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-02 (steps 8 -> 9)

- step 7 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-03 (steps 10 -> 11)

- step 9 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-04 (steps 9 -> 10)

- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-06 (steps 10 -> 11)

- step 9 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-10 (steps 7 -> 8)

- step 6 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-14 (steps 9 -> 10)

- step 8 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-32 (steps 2 -> 4)

- step 1 (navigation path): `Go to Administration → Integrations → QuickBooks.` => The QuickBooks settings page opens.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "QuickBooks" under "Integrations" in the left navigation.` => The QuickBooks settings page opens.

### PR-S11-39 (steps 6 -> 7)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-40 (steps 4 -> 5)

- step 1 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-42 [held] (steps 5 -> 8)

- step 2 (navigation path): `Go to Returns → Credits.` => The credit shows Needs Freight Review with a link to the work order. | It shows the vendor freight $30.00, the credit $10.00, the customer charge $30.00 and the difference $10.00.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
  - `Open "Credits".` => The credit shows Needs Freight Review with a link to the work order. | It shows the vendor freight $30.00, the credit $10.00, the customer charge $30.00 and the difference $10.00.
- step 3 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S11-43 (steps 11 -> 12)

- step 9 (navigation path): `Go to Parts → Vendor Invoices.` => The Vendor Invoices list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S13-01 (steps 9 -> 10)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists both parts.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists both parts.

### PR-S13-02 (steps 8 -> 9)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the three parts.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the three parts.

### PR-S13-03 (steps 7 -> 8)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-04 (steps 8 -> 10)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.
- step 8 (manual): `In QuickBooks, open the bills for "PR-S13-04 Napa" and "PR-S13-04 Fleet".` => QuickBooks shows two separate bills numbered "PR-S13-04-123": $300.00 for "PR-S13-04 Napa" and $160.00 for "PR-S13-04 Fleet".
  - `In QuickBooks, open the bill for "PR-S13-04 Napa".` => QuickBooks shows a bill numbered "PR-S13-04-123" for "PR-S13-04 Napa" at $300.00.
  - `In QuickBooks, open the bill for "PR-S13-04 Fleet".` => QuickBooks shows a separate bill numbered "PR-S13-04-123" for "PR-S13-04 Fleet" at $160.00.

### PR-S13-05 (steps 6 -> 7)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-07 (steps 8 -> 9)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-08 (steps 7 -> 8)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-09 (steps 13 -> 14)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-10 [held] (steps 8 -> 9)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-11 (steps 5 -> 6)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-12 (steps 5 -> 6)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-15 (steps 9 -> 10)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-16 (steps 5 -> 6)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-17 (steps 6 -> 7)

- step 6 (navigation path): `Open the "Receive" tab on "Tasks".` => The 5 filters are still listed as waiting to be received.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The 5 filters are still listed as waiting to be received.

### PR-S13-24 (steps 14 -> 16)

- step 1 (navigation path): `In browser 1, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `In browser 1, open "Tasks".` => Tasks opens.
  - `In browser 1, click the "Receive" tab.` => The Receive tab of "Tasks" opens.
- step 6 (navigation path): `In browser 2, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `In browser 2, open "Tasks".` => Tasks opens.
  - `In browser 2, click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-25 (steps 7 -> 8)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the pads.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the pads.

### PR-S13-26 (steps 5 -> 6)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-27 (steps 10 -> 11)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-28 (steps 7 -> 8)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-29 (steps 6 -> 7)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-30 (steps 3 -> 4)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-32 (steps 11 -> 12)

- step 1 (navigation path): `At the second location, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `At the second location, open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-33 (steps 8 -> 9)

- step 2 (navigation path): `At the second location, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `At the second location, open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-34 (steps 11 -> 12)

- step 1 (navigation path): `At the first location, open the "Receive" tab on "Tasks".` => The Receive tab lists both parts.
  - `At the first location, open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists both parts.

### PR-S13-35 (steps 14 -> 15)

- step 1 (navigation path): `At the second location, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `At the second location, open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-37 (steps 11 -> 12)

- step 1 (navigation path): `At the second location, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `At the second location, open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-40 (steps 11 -> 12)

- step 1 (navigation path): `At the third location, open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `At the third location, open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-51 (steps 6 -> 7)

- step 5 (navigation path): `Open the "Receive" tab on "Tasks".` => The 2 filters are back on the Receive tab.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The 2 filters are back on the Receive tab.

### PR-S13-54 (steps 6 -> 7)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-55 (steps 4 -> 5)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists the radiator.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists the radiator.

### PR-S13-58 [held] (steps 6 -> 7)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-63 (steps 8 -> 9)

- step 5 (manual): `Type 1 in "Qty Received" for the hose and leave its Cost box blank.` => The hose shows "Qty Received" 1 and its Cost box shows "Cost missing".
  - `Type 1 in "Qty Received" for the hose.` => The hose shows "Qty Received" 1.
  - `Leave the hose's Cost box blank.` => The hose's Cost box shows "Cost missing".

### PR-S13-75 (steps 13 -> 16)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.
- step 6 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.
- step 13 (manual): `In QuickBooks, open the bills for both vendors.` => Two separate bills show: $300.00 and $160.00.
  - `In QuickBooks, open the bill for "PR-S13-75 Napa".` => A bill of $300.00 shows.
  - `In QuickBooks, open the bill for "PR-S13-75 Fleet".` => A separate bill of $160.00 shows.

### PR-S13-76 (steps 15 -> 17)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.
- step 7 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-77 (steps 9 -> 10)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists both parts.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists both parts.

### PR-S13-79 (steps 3 -> 4)

- step 3 (navigation path): `Open the "Receive" tab on "Tasks".` => The radiator row still shows "1 remaining" (2 ordered − 1 received).
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The radiator row still shows "1 remaining" (2 ordered − 1 received).

### PR-S13-85 (steps 5 -> 7)

- step 5 (navigation path): `Go to "Returns" and open "Credits".` => Credit "PR-S13-85-INV-C1" is listed, open, for $13.65 ($13.00 + 5% tax $0.65).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
  - `Open "Credits".` => Credit "PR-S13-85-INV-C1" is listed, open, for $13.65 ($13.00 + 5% tax $0.65).

### PR-S13-89 (steps 6 -> 7)

- step 6 (navigation path): `Open the "Receive" tab on "Tasks".` => The hose shows with 3 to receive.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The hose shows with 3 to receive.

### PR-S13-92 (steps 3 -> 5)

- step 3 (manual): `Hover over the vendor, invoice number and invoice date fields.` => Each header field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."
  - `Hover over the vendor field.` => The vendor field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."
  - `Hover over the invoice number field.` => The invoice number field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."
  - `Hover over the invoice date field.` => The invoice date field is disabled with the tooltip "A delivery has already been paid. Delete payment before editing."

### PR-S13-93 (steps 3 -> 5)

- step 3 (manual): `Hover over the vendor, invoice number and invoice date fields.` => Each header field is disabled with the tooltip "This transaction is in a closed accounting period."
  - `Hover over the vendor field.` => The vendor field is disabled with the tooltip "This transaction is in a closed accounting period."
  - `Hover over the invoice number field.` => The invoice number field is disabled with the tooltip "This transaction is in a closed accounting period."
  - `Hover over the invoice date field.` => The invoice date field is disabled with the tooltip "This transaction is in a closed accounting period."

### PR-S13-99 (steps 6 -> 9)

- step 5 (navigation path): `Go to "Returns" and open "Credits".` => Credit "PR-S13-99-INV-C1" is listed, open, for $230.00 ($200.00 + $10.00 + $15.00 + $5.00).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
  - `Open "Credits".` => Credit "PR-S13-99-INV-C1" is listed, open, for $230.00 ($200.00 + $10.00 + $15.00 + $5.00).
- step 6 (navigation path): `Open the "Receive" tab on "Tasks".` => The radiator is back on the Receive tab.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The radiator is back on the Receive tab.

### PR-S13-100 (steps 10 -> 11)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab lists both parts.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab lists both parts.

### PR-S13-111 (steps 6 -> 7)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-117 (steps 6 -> 7)

- step 5 (navigation path): `Open the "Receive" tab on "Tasks".` => The 2 filters are back on the Receive tab.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The 2 filters are back on the Receive tab.

### PR-S13-123 (steps 5 -> 6)

- step 5 (navigation path): `Open the "Receive" tab on "Tasks".` => The radiator is back on the Receive tab.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The radiator is back on the Receive tab.

### PR-S13-124 (steps 7 -> 8)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S13-125 (steps 5 -> 6)

- step 5 (navigation path): `Open the "Receive" tab on "Tasks".` => Neither the belts nor the hose are on the Receive tab, and the empty purchase orders are gone.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => Neither the belts nor the hose are on the Receive tab, and the empty purchase orders are gone.

### PR-S13-127 (steps 5 -> 6)

- step 4 (navigation path): `Open the "Receive" tab on "Tasks".` => The alternator and its core are back on the Receive tab.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The alternator and its core are back on the Receive tab.

### PR-S13-134 (steps 8 -> 9)

- step 1 (navigation path): `Open the "Receive" tab on "Tasks".` => The Receive tab of "Tasks" opens.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab of "Tasks" opens.

### PR-S14-01 (steps 12 -> 13)

- step 10 (navigation path): `Open "Parts" → "Catalog".` => The Catalog list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Catalog" in the Parts left navigation.` => The Catalog page opens.

### PR-S14-21 (steps 9 -> 10)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-22 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-23 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-24 (steps 9 -> 10)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-25 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-26 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-27 (steps 12 -> 14)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
- step 10 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-28 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-29 (steps 9 -> 10)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-30 (steps 13 -> 15)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
- step 11 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-31 [held] (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-32 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-33 (steps 13 -> 15)

- step 2 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
- step 11 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-34 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list for "PR-S14-34 North" opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-35 (steps 4 -> 6)

- step 1 (navigation path): `In your own company, open "Parts" → "Inventory".` => The Inventory list opens.
  - `In your own company, click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.
- step 3 (navigation path): `Open "Parts" → "Catalog".` => The Catalog list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Catalog" in the Parts left navigation.` => The Catalog page opens.

### PR-S14-36 (steps 10 -> 11)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-37 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-38 (steps 9 -> 10)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-39 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-40 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-41 (steps 5 -> 8)

- step 1 (navigation path): `Open Settings → "Imports" → "Inventory".` => The inventory import page opens.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Inventory" under "Imports" in the left navigation.` => The inventory import page opens.
- step 4 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-42 (steps 19 -> 20)

- step 18 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S14-47 (steps 10 -> 11)

- step 1 (navigation path): `Open "Parts" → "Inventory".` => The Inventory list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-S15-26 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens and lists the PO for "PR-S15-26 Vendor".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S16-02 (steps 5 -> 7)

- step 1 (navigation path): `Open the PO for "PR-S16-2 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows "Receive" as a button that can be clicked.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-2 Vendor" from the list.` => The PO page shows "Receive" as a button that can be clicked.

### PR-S16-03 (steps 7 -> 9)

- step 1 (navigation path): `Open the PO for "PR-S16-3 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-3 Air Filter" with quantity 1.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-3 Vendor" from the list.` => The PO page shows the line "PR-S16-3 Air Filter" with quantity 1.

### PR-S16-04 (steps 5 -> 7)

- step 1 (navigation path): `Open the placed PO for "PR-S16-4 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-4 Wiper Blade".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the placed PO for "PR-S16-4 Vendor" from the list.` => The PO page shows the line "PR-S16-4 Wiper Blade".

### PR-S16-05 (steps 2 -> 3)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => The list shows vendor invoice "PR-S16-5-INV".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S16-06 (steps 4 -> 5)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => The list shows vendor invoice "PR-S16-6-INV".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S16-07 (steps 1 -> 3)

- step 1 (navigation path): `Open the PO for "PR-S16-7 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-7 Fuel Filter" with quantity 3. | "Remove Item" is not offered for that line anywhere on the PO page.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-7 Vendor" from the list.` => The PO page shows the line "PR-S16-7 Fuel Filter" with quantity 3. | "Remove Item" is not offered for that line anywhere on the PO page.

### PR-S16-08 (steps 2 -> 4)

- step 1 (navigation path): `Open the PO for "PR-S16-8 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-8 Fuel Filter" with "Remove Item" offered for it.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-8 Vendor" from the list.` => The PO page shows the line "PR-S16-8 Fuel Filter" with "Remove Item" offered for it.

### PR-S16-10 (steps 3 -> 5)

- step 3 (navigation path): `Open the PO for "PR-S16-10 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-10 Oil Filter" with 1 received. | "Cancel" is not offered for the line.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-10 Vendor" from the list.` => The PO page shows the line "PR-S16-10 Oil Filter" with 1 received. | "Cancel" is not offered for the line.

### PR-S16-16 [held] (steps 2 -> 4)

- step 1 (navigation path): `Open the work order PO for "PR-S16-16 Customer" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-16 Alternator".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the work order PO for "PR-S16-16 Customer" from the list.` => The PO page shows the line "PR-S16-16 Alternator".

### PR-S16-20 (steps 2 -> 4)

- step 1 (navigation path): `Open the PO for "PR-S16-20 Vendor" from Supply Chain › Purchase Orders.` => The PO page shows the line "PR-S16-20 Belt" with quantity 2 and no cost.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-20 Vendor" from the list.` => The PO page shows the line "PR-S16-20 Belt" with quantity 2 and no cost.

### PR-S16-21 [held] (steps 1 -> 3)

- step 1 (navigation path): `Open vendor invoice "PR-S16-21-INV" from Supply Chain › Vendor Invoices.` => The outcome will be written in once the PO answers the open point on this (what "release" means and where it is done).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PR-S16-21-INV" from the list.` => The outcome will be written in once the PO answers the open point on this (what "release" means and where it is done).

### PR-S16-22 (steps 2 -> 4)

- step 1 (manual): `Paste the copied address into the browser address bar and open it.` => A normal ShopView page opens (not a blank or error page) showing vendor invoice "PR-S16-22-INV" and the line "PR-S16-22 Horn". | Nothing on the page can be changed and no save button can be used.
  - `Paste the copied address into the browser address bar.` => The copied address shows in the address bar.
  - `Press Enter.` => A normal ShopView page opens (not a blank or error page) showing vendor invoice "PR-S16-22-INV" and the line "PR-S16-22 Horn". | Nothing on the page can be changed and no save button can be used.
- step 2 (navigation path): `Open Supply Chain › Vendor Invoices.` => Vendor invoice "PR-S16-22-INV" still shows 1 "PR-S16-22 Horn" (nothing changed).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S16-29 (steps 10 -> 12)

- step 5 (navigation path): `In the admin browser, open Settings → Roles & Permissions.` => The Roles & Permissions list shows "PR-S16-29 Role".
  - `In the admin browser, click the profile button at the right end of the top bar.` => The profile menu opens.
  - `In the admin browser, click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `In the admin browser, click "Roles & Permissions" in the left navigation.` => The Roles & Permissions list shows "PR-S16-29 Role".

### PR-S16-30 (steps 7 -> 11)

- step 1 (navigation path): `As the test user, open the ⋮ menu on the row of "PR-S16-30-INV" in Supply Chain › Vendor Invoices.` => The menu shows "Delete Vendor Invoice".
  - `As the test user, click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open the ⋮ menu on the row of "PR-S16-30-INV".` => The menu shows "Delete Vendor Invoice".
- step 3 (navigation path): `In the admin browser, open Settings → Roles & Permissions.` => The Roles & Permissions list shows "PR-S16-30 Role".
  - `In the admin browser, click the profile button at the right end of the top bar.` => The profile menu opens.
  - `In the admin browser, click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `In the admin browser, click "Roles & Permissions" in the left navigation.` => The Roles & Permissions list shows "PR-S16-30 Role".

### PR-S16-31 (steps 3 -> 4)

- step 1 (navigation path): `Open Supply Chain › Purchase Orders.` => The list shows the PO for "PR-S16-31 Vendor".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-S16-32 (steps 3 -> 4)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => The list shows "PR-S16-32-INV".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S16-33 (steps 2 -> 4)

- step 1 (navigation path): `Open the ⋮ menu on the row of "PR-S16-33-INV" in Supply Chain › Vendor Invoices.` => The menu shows "History".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open the ⋮ menu on the row of "PR-S16-33-INV".` => The menu shows "History".

### PR-S16-34 [held] (steps 4 -> 5)

- step 4 (navigation path): `Open the "Receive" tab of Tasks under Supply Chain.` => The "PR-S16-34 Fan Belt" row shows "Awaiting Vendor Invoice" and no dollar amount.
  - `Open Tasks under Supply Chain.` => Tasks opens.
  - `Click the "Receive" tab.` => The "PR-S16-34 Fan Belt" row shows "Awaiting Vendor Invoice" and no dollar amount.

### PR-S16-36 [held] (steps 1 -> 2)

- step 1 (navigation path): `Open the "Receive" tab of Tasks under Supply Chain.` => Where Receive Later sits on Tasks, and what this user sees there, will be written in once the PO answers the open point on this.
  - `Open Tasks under Supply Chain.` => Tasks opens.
  - `Click the "Receive" tab.` => Where Receive Later sits on Tasks, and what this user sees there, will be written in once the PO answers the open point on this.

### PR-S16-37 (steps 1 -> 3)

- step 1 (navigation path): `Open vendor invoice "PR-S16-37-INV" from Supply Chain › Vendor Invoices.` => The vendor invoice page opens with breadcrumbs "Vendor Invoices › Delivery: PR-S16-37-INV" and the line "PR-S16-37 Radiator". | "Create Return" and "Create Credit" do not appear on the page.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PR-S16-37-INV" from the list.` => The vendor invoice page opens with breadcrumbs "Vendor Invoices › Delivery: PR-S16-37-INV" and the line "PR-S16-37 Radiator". | "Create Return" and "Create Credit" do not appear on the page.

### PR-S17-01 (steps 8 -> 9)

- step 8 (manual): `In QuickBooks, search for "PRS17-1-88501" and open the bill.` => Exactly one bill numbered "PRS17-1-88501" exists, for "PR-S17-1 Vendor". | It shows the part line $120.00 on the mapped parts account, tax $6.00 on the mapped tax account and a total of $126.00.
  - `In QuickBooks, search for "PRS17-1-88501".` => Exactly one bill numbered "PRS17-1-88501" is found, for "PR-S17-1 Vendor".
  - `Open the bill.` => The bill shows the part line $120.00 on the mapped parts account, tax $6.00 on the mapped tax account and a total of $126.00.

### PR-S17-02 (steps 6 -> 7)

- step 6 (manual): `In QuickBooks, search for "PRS17-2-88502" and open the bill.` => The bill shows a line of $8.64 and a line of $7.01, and its total is $15.65, the same as the vendor invoice.
  - `In QuickBooks, search for "PRS17-2-88502".` => The bill "PRS17-2-88502" is found.
  - `Open the bill.` => The bill shows a line of $8.64 and a line of $7.01, and its total is $15.65, the same as the vendor invoice.

### PR-S17-03 (steps 6 -> 9)

- step 5 (navigation path): `Open vendor invoice "PRS17-3-ABCDEFGHIJKLMNOPQ" from Supply Chain › Vendor Invoices.` => The vendor invoice page shows the full number "PRS17-3-ABCDEFGHIJKLMNOPQ". | It also shows "QuickBooks reference" with "7-3-ABCDEFGHIJKLMNOPQ" (its last 21 characters).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PRS17-3-ABCDEFGHIJKLMNOPQ" from the list.` => The vendor invoice page shows the full number "PRS17-3-ABCDEFGHIJKLMNOPQ". | It also shows "QuickBooks reference" with "7-3-ABCDEFGHIJKLMNOPQ" (its last 21 characters).
- step 6 (manual): `In QuickBooks, search for "7-3-ABCDEFGHIJKLMNOPQ" and open the bill.` => One bill exists with the number "7-3-ABCDEFGHIJKLMNOPQ" for "PR-S17-3 Vendor", total $14.00.
  - `In QuickBooks, search for "7-3-ABCDEFGHIJKLMNOPQ".` => One bill is found with the number "7-3-ABCDEFGHIJKLMNOPQ".
  - `Open the bill.` => The bill "7-3-ABCDEFGHIJKLMNOPQ" is for "PR-S17-3 Vendor", total $14.00.

### PR-S17-04 (steps 6 -> 7)

- step 5 (navigation path): `Open Supply Chain › Vendor Invoices.` => The row "BBBBPRS17-4-REF-000000001" shows a "QB Unexported" badge in its Status cell, with "QuickBooks reference already used by another vendor invoice" and a "Retry" button under it.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S17-05 [held] (steps 1 -> 3)

- step 1 (navigation path): `Choose "Retry" under the reason on the row in Supply Chain › Vendor Invoices.` => The new QuickBooks reference and where it shows will be written in once the PO answers the open point on this.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Choose "Retry" under the reason on the row.` => The new QuickBooks reference and where it shows will be written in once the PO answers the open point on this.

### PR-S17-06 (steps 8 -> 9)

- step 1 (navigation path): `Open the "Receive" tab of Tasks under Supply Chain.` => The row "PR-S17-6 Brake Pad" shows.
  - `Open Tasks under Supply Chain.` => Tasks opens.
  - `Click the "Receive" tab.` => The row "PR-S17-6 Brake Pad" shows.

### PR-S17-07 (steps 5 -> 6)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => The row "PRS17-7-88507" shows "QB Unexported", the reason "Freight Account Needed" and a "Retry" button in its Status cell.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S17-08 (steps 3 -> 5)

- step 1 (navigation path): `Choose "Retry" on the row "PRS17-8-88508" in Supply Chain › Vendor Invoices.` => The message "Vendor invoice PRS17-8-88508 was sent to QuickBooks." shows. | The "QB Unexported" badge and "Retry" leave the row.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Choose "Retry" on the row "PRS17-8-88508".` => The message "Vendor invoice PRS17-8-88508 was sent to QuickBooks." shows. | The "QB Unexported" badge and "Retry" leave the row.

### PR-S17-09 (steps 2 -> 4)

- step 1 (navigation path): `Double-click "Retry" on the row "PRS17-9-88509" in Supply Chain › Vendor Invoices.` => One "Vendor invoice PRS17-9-88509 was sent to QuickBooks." message shows and the badge leaves the row.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Double-click "Retry" on the row "PRS17-9-88509".` => One "Vendor invoice PRS17-9-88509 was sent to QuickBooks." message shows and the badge leaves the row.

### PR-S17-10 (steps 2 -> 3)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => The list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S17-11 (steps 2 -> 3)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => The list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S17-12 (steps 7 -> 9)

- step 5 (navigation path): `Open the held vendor invoice "PRS1712-123" from Supply Chain › Vendor Invoices.` => The page shows "Duplicate invoice number waiting for confirmation" with "Confirm Separate Documents".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open the held vendor invoice "PRS1712-123" from the list.` => The page shows "Duplicate invoice number waiting for confirmation" with "Confirm Separate Documents".

### PR-S17-13 (steps 1 -> 2)

- step 1 (manual): `Make QuickBooks lose its reply to an export, then retry it.` => QuickBooks still shows two bills numbered "PRS1713-123", $300.00 and $200.00.
  - `Make QuickBooks lose its reply to an export.` => The lost reply is set up.
  - `Retry the export.` => QuickBooks still shows two bills numbered "PRS1713-123", $300.00 and $200.00.

### PR-S17-14 (steps 5 -> 7)

- step 1 (navigation path): `Open vendor invoice "PRS17-14-88514" from Supply Chain › Vendor Invoices.` => The vendor invoice page opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PRS17-14-88514" from the list.` => The vendor invoice page opens.

### PR-S17-15 (steps 5 -> 7)

- step 1 (navigation path): `Open vendor invoice "PRS17-15-88515" from Supply Chain › Vendor Invoices.` => The vendor invoice page opens with Status "Paid".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PRS17-15-88515" from the list.` => The vendor invoice page opens with Status "Paid".

### PR-S17-16 (steps 11 -> 13)

- step 1 (navigation path): `Open the "Receive" tab of Tasks under Supply Chain.` => Both rows show.
  - `Open Tasks under Supply Chain.` => Tasks opens.
  - `Click the "Receive" tab.` => Both rows show.
- step 11 (manual): `In QuickBooks, search for "PRS17-16-88516" and open the bill.` => There is one bill "PRS17-16-88516", total $274.00. | Its note lists both PO numbers: the work order PO and the inventory PO.
  - `In QuickBooks, search for "PRS17-16-88516".` => There is one bill "PRS17-16-88516".
  - `Open the bill.` => The bill's total is $274.00. | Its note lists both PO numbers: the work order PO and the inventory PO.

### PR-S17-18 (steps 2 -> 4)

- step 1 (navigation path): `Open vendor invoice "PRS17-18-LEGACY" from Supply Chain › Vendor Invoices.` => The vendor invoice shows the same number, invoice date, line and total ($33.00) as the before screenshot. | It shows no "QB Unexported" badge.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PRS17-18-LEGACY" from the list.` => The vendor invoice shows the same number, invoice date, line and total ($33.00) as the before screenshot. | It shows no "QB Unexported" badge.

### PR-S17-19 (steps 5 -> 6)

- step 5 (manual): `In the QuickBooks sandbox, open the bills and vendor credits of "PR-S17-19 Vendor".` => Bill "PRS17-19-LEGACY" still totals $66.00. | A separate vendor credit of $33.00 exists with "PRS17-19-LEGACY" in its memo.
  - `In the QuickBooks sandbox, open the bills of "PR-S17-19 Vendor".` => Bill "PRS17-19-LEGACY" still totals $66.00.
  - `In the QuickBooks sandbox, open the vendor credits of "PR-S17-19 Vendor".` => A separate vendor credit of $33.00 exists with "PRS17-19-LEGACY" in its memo.

### PR-S17-21 (steps 6 -> 7)

- step 5 (navigation path): `Open Supply Chain › Vendor Invoices.` => "PRS17-21-88521" shows with no "QB Unexported" badge and no "Retry".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S17-24 (steps 4 -> 6)

- step 1 (navigation path): `Open the ⋮ menu on the row "PRS17-24-88524" in Supply Chain › Vendor Invoices.` => The menu shows "Delete Vendor Invoice".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open the ⋮ menu on the row "PRS17-24-88524".` => The menu shows "Delete Vendor Invoice".

### PR-S18-01 (steps 6 -> 9)

- step 3 (manual): `Type 3 and 1 in "Qty Received".` => Subtotal reads $145.00 (3 × $40.00 + 1 × $25.00).
  - `Type 3 in "Qty Received" for "PR-S18-1 Brake Pad".` => "Qty Received" for "PR-S18-1 Brake Pad" reads 3.
  - `Type 1 in "Qty Received" for "PR-S18-1 Caliper".` => Subtotal reads $145.00 (3 × $40.00 + 1 × $25.00).
- step 4 (manual): `Click "Tax" and type 7.25.` => Total reads $152.25 ($145.00 + $7.25).
  - `Click "Tax".` => The "Tax" box can be typed in.
  - `Type 7.25.` => Total reads $152.25 ($145.00 + $7.25).
- step 6 (manual): `In Accounting Hub, open the bills and find "PRS18-1-88601".` => Exactly one Accounting Hub bill exists with the full number "PRS18-1-88601", total $152.25, posted without anyone choosing to post it.
  - `In Accounting Hub, open the bills.` => The Accounting Hub bills list opens.
  - `Find "PRS18-1-88601" in the bills list.` => Exactly one Accounting Hub bill exists with the full number "PRS18-1-88601", total $152.25, posted without anyone choosing to post it.

### PR-S18-02 (steps 19 -> 20)

- step 1 (navigation path): `Open the "Receive" tab of Tasks under Supply Chain.` => Both rows show.
  - `Open Tasks under Supply Chain.` => Tasks opens.
  - `Click the "Receive" tab.` => Both rows show.

### PR-S18-03 [held] (steps 1 -> 4)

- step 1 (manual): `Receive the PO with "Vendor Invoice #" "PRS18-3-88603" and choose "Save".` => When "Receipt saved. Accounting completion still needs attention." shows will be written in once the PO answers the open point on this.
  - `Choose "Receive" on the PO for "PR-S18-3 Vendor".` => The receive screen opens.
  - `Type "PRS18-3-88603" in "Vendor Invoice #".` => "Vendor Invoice #" shows "PRS18-3-88603".
  - `Type 1 in "Qty Received".` => "Qty Received" reads 1.
  - `Choose "Save".` => When "Receipt saved. Accounting completion still needs attention." shows will be written in once the PO answers the open point on this.

### PR-S18-05 (steps 13 -> 15)

- step 1 (navigation path): `Open the "Receive" tab of Tasks under Supply Chain.` => The row "PR-S18-5 Brake Pad" shows.
  - `Open Tasks under Supply Chain.` => Tasks opens.
  - `Click the "Receive" tab.` => The row "PR-S18-5 Brake Pad" shows.
- step 9 (navigation path): `Open Supply Chain › Vendor Invoices.` => "PRS18-5-88605" shows Total Cost $95.00, Status "Pending/Held" and a "Needs Export Review" badge.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-S18-06 (steps 3 -> 5)

- step 1 (navigation path): `Open vendor invoice "PRS18-6-88606" from Supply Chain › Vendor Invoices.` => The page lists "Freight account needed" with the button "Open Accounting Hub settings".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PRS18-6-88606" from the list.` => The page lists "Freight account needed" with the button "Open Accounting Hub settings".

### PR-S18-08 (steps 1 -> 3)

- step 1 (navigation path): `Open vendor invoice "PRS18-8-88608" from Supply Chain › Vendor Invoices.` => The page lists "Freight account needed". | "Open Accounting Hub settings" does not appear; a line in its place says who can clear the hold (the PRD’s example is "An accountant clears this hold.").
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open vendor invoice "PRS18-8-88608" from the list.` => The page lists "Freight account needed". | "Open Accounting Hub settings" does not appear; a line in its place says who can clear the hold (the PRD’s example is "An accountant clears this hold.").

### PR-S18-09 (steps 3 -> 6)

- step 1 (navigation path): `Choose "Retry" on the row "PRS18-9-88609" in Supply Chain › Vendor Invoices.` => The message "Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry." shows. | The row still shows "QB Unexported" with "Freight Account Needed" and "Retry".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Choose "Retry" on the row "PRS18-9-88609".` => The message "Freight Account Needed. Set the freight account in Administration › Integrations › QuickBooks, then Retry." shows. | The row still shows "QB Unexported" with "Freight Account Needed" and "Retry".
- step 3 (manual): `Open Tasks and choose the "Drafts" button.` => The Drafts window lists the PO with "Freight Hold".
  - `Open "Tasks".` => Tasks opens.
  - `Choose the "Drafts" button.` => The Drafts window lists the PO with "Freight Hold".

### PR-S18-10 (steps 5 -> 9)

- step 1 (navigation path): `Open Administration › Integrations › QuickBooks.` => The Accounts section shows the Freight account as not mapped.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "QuickBooks" under "Integrations" in the left navigation.` => The Accounts section shows the Freight account as not mapped.
- step 4 (navigation path): `Choose "Retry" on the row "PRS18-10-88610" in Supply Chain › Vendor Invoices.` => The message "Vendor invoice PRS18-10-88610 was sent to QuickBooks." shows and the badge leaves the row; Status stays "Unpaid".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Choose "Retry" on the row "PRS18-10-88610".` => The message "Vendor invoice PRS18-10-88610 was sent to QuickBooks." shows and the badge leaves the row; Status stays "Unpaid".

### PR-S18-12 (steps 1 -> 3)

- step 1 (navigation path): `Open Administration › Integrations › QuickBooks.` => The Accounts section shows an "Other Vendor Charges" row directly after the Freight account row (not under Advanced mapping).
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "QuickBooks" under "Integrations" in the left navigation.` => The Accounts section shows an "Other Vendor Charges" row directly after the Freight account row (not under Advanced mapping).

### PR-S18-16 (steps 12 -> 17)

- step 7 (navigation path): `Open Supply Chain › Vendor Invoices.` => The row shows "QB Unexported" with "Vendor Charges Account Needed" and "Retry"; Status "Unpaid", no "Needs Export Review".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 8 (navigation path): `Open Administration › Integrations › QuickBooks.` => The Accounts section shows the Other Vendor Charges row not mapped.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "QuickBooks" under "Integrations" in the left navigation.` => The Accounts section shows the Other Vendor Charges row not mapped.
- step 11 (navigation path): `Choose "Retry" on the row "PRS18-16-88616" in Supply Chain › Vendor Invoices.` => "Vendor invoice PRS18-16-88616 was sent to QuickBooks." shows and the badge leaves the row.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Choose "Retry" on the row "PRS18-16-88616".` => "Vendor invoice PRS18-16-88616 was sent to QuickBooks." shows and the badge leaves the row.

### PR-S18-18 (steps 3 -> 6)

- step 2 (manual): `Delete vendor invoice "PRS18-18-88618" with "Delete Vendor Invoice" in its row ⋮ in Supply Chain › Vendor Invoices.` => The vendor invoice is deleted and no longer listed. | The Vendor Invoices list still shows its search box and other vendor invoices.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open the ⋮ menu on the row "PRS18-18-88618".` => The row menu opens and offers "Delete Vendor Invoice".
  - `Choose "Delete Vendor Invoice".` => The vendor invoice is deleted and no longer listed. | The Vendor Invoices list still shows its search box and other vendor invoices.

### PR-S18-21 (steps 1 -> 3)

- step 1 (navigation path): `Open the ⋮ menu on the row "PRS18-21-88621" in Supply Chain › Vendor Invoices.` => The menu shows "History". | "Delete Vendor Invoice" does not appear.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
  - `Open the ⋮ menu on the row "PRS18-21-88621".` => The menu shows "History". | "Delete Vendor Invoice" does not appear.

### PR-S18-22 (steps 5 -> 6)

- step 5 (manual): `In Accounting Hub, open the credit and the original bill.` => The credit shows −$60.00 on the same stock account as the original line. | The original bill still totals $120.00.
  - `In Accounting Hub, open the credit.` => The credit shows −$60.00 on the same stock account as the original line.
  - `In Accounting Hub, open the original bill.` => The original bill still totals $120.00.

### PR-S18-29 (steps 3 -> 6)

- step 1 (navigation path): `Open Supply Chain › Vendor Invoices.` => "PRS18-29-88629" shows "Needs Export Review" and no "QB Unexported" badge.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 3 (manual): `Open the "Receive" tab of Tasks and search "PR-S18-29".` => "No parts match your search." shows: "PR-S18-29 Hose" does not need receiving again.
  - `Open "Tasks".` => Tasks opens.
  - `Click the "Receive" tab.` => The Receive tab opens.
  - `Search "PR-S18-29".` => "No parts match your search." shows: "PR-S18-29 Hose" does not need receiving again.

### PR-S16-38 (steps 8 -> 12)

- step 1 (navigation path): `As the test user, open the PO for "PR-S16-38 Vendor" from Supply Chain › Purchase Orders.` => PO detail opens.
  - `As the test user, click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-38 Vendor" from the list.` => PO detail opens.
- step 4 (navigation path): `In the admin browser, open Settings → Roles & Permissions.` => The Roles & Permissions list shows "PR-S16-38 Role".
  - `In the admin browser, click the profile button at the right end of the top bar.` => The profile menu opens.
  - `In the admin browser, click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `In the admin browser, click "Roles & Permissions" in the left navigation.` => The Roles & Permissions list shows "PR-S16-38 Role".

### PR-S16-39 (steps 7 -> 11)

- step 1 (navigation path): `As the test user, open the PO for "PR-S16-39 Vendor" from Supply Chain › Purchase Orders.` => PO detail opens with both lines and "Remove Item" on each.
  - `As the test user, click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.` => The Purchase Orders list opens.
  - `Open the PO for "PR-S16-39 Vendor" from the list.` => PO detail opens with both lines and "Remove Item" on each.
- step 2 (navigation path): `In the admin browser, open Settings → Roles & Permissions.` => The Roles & Permissions list shows "PR-S16-39 Role".
  - `In the admin browser, click the profile button at the right end of the top bar.` => The profile menu opens.
  - `In the admin browser, click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `In the admin browser, click "Roles & Permissions" in the left navigation.` => The Roles & Permissions list shows "PR-S16-39 Role".

### PR-INV-004 (steps 4 -> 5)

- step 3 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-004-2 (steps 10 -> 12)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 9 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-004-3 (steps 10 -> 11)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-006 (steps 4 -> 5)

- step 3 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-006-2 (steps 4 -> 5)

- step 3 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-007 (steps 9 -> 11)

- step 4 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 8 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-008 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-008-2 (steps 4 -> 8)

- step 1 (navigation path): `Open Settings → Work Orders.` => Settings → Work Orders opens with the Parts switches.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Settings" in the left navigation.` => The Settings page opens.
  - `Click the "Work Orders" tab.` => Settings → Work Orders opens with the Parts switches.
- step 3 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-009 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-009-2 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-010 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-010-2 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-010-3 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-016 (steps 5 -> 7)

- step 1 (navigation path): `Open Settings → Roles & Permissions.` => Roles & Permissions opens.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Roles & Permissions" in the left navigation.` => Roles & Permissions opens.

### PR-INV-017 (steps 6 -> 7)

- step 5 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-019 (steps 5 -> 6)

- step 4 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-019-2 (steps 6 -> 7)

- step 4 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-019-3 (steps 5 -> 6)

- step 4 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-019-4 (steps 5 -> 6)

- step 4 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-020 (steps 2 -> 3)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-020-2 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-028 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-028-2 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-029 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-031 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-031-2 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-033 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-033-2 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-034 (steps 10 -> 11)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-035 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-035-2 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-036 (steps 14 -> 15)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-037 (steps 7 -> 8)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-038 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-041-2 (steps 7 -> 8)

- step 6 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-045 (steps 13 -> 14)

- step 1 (navigation path): `In the first tab, open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `In the first tab, click "Parts" in the top menu.` => The Parts page opens.
  - `In the first tab, click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-047 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-047-2 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-047-3 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-047-4 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-060 (steps 8 -> 11)

- step 6 (navigation path): `Open Returns › Credits.` => The Credits tab opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Returns" in the Parts left navigation.` => The Returns page opens.
  - `Open "Credits".` => The Credits tab opens.
- step 8 (manual): `In QuickBooks, open the bill and the credit for this vendor.` => In QuickBooks, both the bill and the credit are closed.
  - `In QuickBooks, open the bill for this vendor.` => In QuickBooks, the bill is closed.
  - `In QuickBooks, open the credit for this vendor.` => In QuickBooks, the credit is closed.

### PR-INV-065 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-065-2 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-066 (steps 9 -> 10)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-066-2 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-066-4 (steps 2 -> 3)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-066-5 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-068 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-069 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-070 (steps 11 -> 12)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-071 (steps 2 -> 3)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-072 (steps 2 -> 3)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-072-2 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-074 (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-074-2 (steps 5 -> 6)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-074-3 (steps 5 -> 6)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-076 (steps 6 -> 7)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-076-2 (steps 2 -> 3)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-078 (steps 7 -> 8)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-078-2 (steps 7 -> 8)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-081 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-083 (steps 6 -> 7)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-087 (steps 11 -> 12)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-088 (steps 5 -> 6)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-089 (steps 1 -> 4)

- step 1 (navigation path): `Open Settings → Work Orders.` => The Parts switches "Require Ordering Parts", "Require Receiving Parts Before Completion" and "Require Picking Inventory Parts" show. | "Alternate purchase order numbering" shows below them.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Settings" in the left navigation.` => The Settings page opens.
  - `Click the "Work Orders" tab.` => The Parts switches "Require Ordering Parts", "Require Receiving Parts Before Completion" and "Require Picking Inventory Parts" show. | "Alternate purchase order numbering" shows below them.

### PR-INV-089-2 (steps 2 -> 5)

- step 1 (navigation path): `Open Settings → Work Orders.` => The Work Orders settings open.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Settings" in the left navigation.` => The Settings page opens.
  - `Click the "Work Orders" tab.` => The Work Orders settings open.

### PR-INV-090 (steps 10 -> 11)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-043 [held] (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-043-2 [held] (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-080 [held] (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-077 (steps 4 -> 5)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-018 [held] (steps 5 -> 6)

- step 4 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-073 [held] (steps 3 -> 4)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-091 (steps 8 -> 9)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-INV-032 (steps 6 -> 7)

- step 1 (navigation path): `Open the Purchase Orders list (Parts → Purchase Orders).` => The Purchase Orders list opens.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-02 (steps 1 -> 2)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => Four tabs show, left to right: "Requested", "Auth To Order", "Inventory", "Receive", each followed by its count. | The "Requested" tab is the selected tab.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-03 (steps 1 -> 2)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => Three tabs show, left to right: "Requested", "Inventory", "Receive". | There is no "Auth To Order" tab between "Requested" and "Inventory". | The tab row has no gap where "Auth To Order" would be, as in the attached design picture "flow1-1-22-require-ordering-parts-is-off-no-auth-to-order-tab.png".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-04 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The toolbar sits under the tabs and above the table. | "Search" is at the left end of the toolbar. | At the right, left to right: "Group By", "Assignee", "Drafts" with a count in brackets, "Quick Receive", "Add Part", "⋮". | "Add Part" is a blue filled button with white text. | "Drafts" and "Quick Receive" are white buttons with a grey border and dark text, as in the attached design picture "main-tasks-requested-1440.png".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-05 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-06 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-07 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-08 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-09 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The header texts are grey, semi-bold and smaller than the row texts, on a white background. | The headers are written as "Work Order", "Part Number": first letters capital, the rest small, never all capitals.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-10 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-11 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-12 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-13 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-14 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-15 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-16 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-17 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => On "Requested" every column shows in full, from "Work Order" to "Margin", with the row buttons, and there is no sideways scroll bar on the page or the table.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-18 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-19 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Drafts" button shows a count of at least 2 in brackets.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-20 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The columns read "Work Order", "Purchase Order Number", "Vendor", "Order Status", "Created On", "Ordered By", "Total Cost", "Note", "Actions". | The long vendor name ends with "..." inside the "Vendor" column and does not push "Actions" off the page. | The special-character vendor name shows exactly as typed. | There is no sideways scroll bar, as in the attached design picture "main-purchase-orders-1440.png".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-21 (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Assignee" chip is white with grey text, to the right of "Group By".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-22 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The chip reads "Group By: Work Order" in grey text on white, left of "Assignee".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-23 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-24 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-25 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-26 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-27 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-28 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-29 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-30 (steps 8 -> 9)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-31 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-32 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => A white "Drafts" button with the count in brackets shows between "Assignee" and "Quick Receive".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-33 (steps 1 -> 2)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The toolbar shows "Group By", "Assignee", "Quick Receive", "Add Part" and "⋮". | There is no "Drafts" button between "Assignee" and "Quick Receive", and no empty gap where it would be.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-34 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-35 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The purchase order for "PR-D-35 Vendor" is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-36 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-37 (steps 9 -> 10)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-38 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-39 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-40 (steps 2 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => A white "Quick Receive" button with a grey border sits directly left of the blue "Add Part" button.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.
- step 2 (navigation path): `Open "Parts" → "Inventory" from the left menu.` => A "Quick Receive" button sits next to "Search", as in the attached design picture "flow20-20-10-inventory-a-quick-receive-button-next-to-search.png".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-D-41 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-42 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The Purchase Orders list shows a blue "New PO" button.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-43 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The purchase order is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-44 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The purchase order for "PR-D-44 Vendor" is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-45 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => A "⋮" button sits directly right of the blue "New PO" button. | There is no "Drafts" button on this page, even though a draft exists (the "Drafts" button shows on Tasks).
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-46 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The Purchase Orders list shows.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-47 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => The row for "PR-D-47-INV" shows a grey "Unpaid" pill in the "Status" column. | The column headers are in Title Case, as in the attached design picture "main-vendor-invoices-1440.png".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-D-48 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => The "Note" column of "PR-D-48-INV" shows only the word "Note" and the column stays narrow. | The row's "⋮" sits directly after the last column, not pushed to the far right edge of the page.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-D-49 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => The row "PR-D-49-INV" shows one "Needs Export Review" warning badge and its Status reads "Pending/Held".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-D-50 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => "PR-D-50-INV" is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-D-51 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Inventory" from the left menu.` => "PR-D-51 Oil filter" is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-D-52 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Inventory" from the left menu.` => The Inventory list shows.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-D-53 (steps 1 -> 4)

- step 1 (navigation path): `Open "Settings" → "Work Orders".` => The Parts switches show "Require Ordering Parts", "Require Receiving Parts Before Completion" and "Require Picking Inventory Parts". | The "Alternate purchase order numbering" switch sits directly below those three, as in the attached design picture "flow19-19-11-settings-alternate-purchase-order-numbering.png".
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Settings" in the left navigation.` => The Settings page opens.
  - `Click the "Work Orders" tab.` => The Parts switches show "Require Ordering Parts", "Require Receiving Parts Before Completion" and "Require Picking Inventory Parts". | The "Alternate purchase order numbering" switch sits directly below those three, as in the attached design picture "flow19-19-11-settings-alternate-purchase-order-numbering.png".

### PR-D-54 (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-55 (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The purchase order is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-56 (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-58 (steps 5 -> 8)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => Every column shows in full, from "Work Order" to "Actions", with no sideways scroll bar.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.
- step 2 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => Every column shows in full, from "Work Order" to the row "⋮", with no sideways scroll bar.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.
- step 3 (navigation path): `Open "Parts" → "Inventory" from the left menu.` => Every column shows in full with no sideways scroll bar.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Inventory" in the Parts left navigation.` => The Inventory page opens.

### PR-D-59 (steps 3 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The title "Tasks" is the largest text on the page, semi-bold and dark grey, the same size as in the attached design picture "main-tasks-requested-1440.png" at 100% zoom.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.
- step 2 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The title "Purchase Orders" has the same size and weight as "Tasks".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-79 (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The purchase order is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-60 [held] (steps 7 -> 8)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-61 [held] (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-62 [held] (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => "PR-D-62-INV" shows its status pill and the "Needs Export Review" badge.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-D-63 [held] (steps 1 -> 2)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => Parts are grouped by work order and the chip reads "Group By", in grey text on white, without the words ": Work Order".
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-64 [held] (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-67 [held] (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-68 [held] (steps 1 -> 4)

- step 1 (navigation path): `Open "Settings" → "Work Orders".` => The fourth parts switch is labelled "Use alternate PO numbering".
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Settings" in the left navigation.` => The Settings page opens.
  - `Click the "Work Orders" tab.` => The fourth parts switch is labelled "Use alternate PO numbering".

### PR-D-69 [held] (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Drafts" button shows.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-70 [held] (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-71 [held] (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-72 [held] (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-73 [held] (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The purchase order is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-74 [held] (steps 3 -> 4)

- step 1 (navigation path): `Open "Parts" → "Purchase Orders" from the left menu.` => The Purchase Orders list shows.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Purchase Orders" in the Parts left navigation.` => The Purchase Orders list opens.

### PR-D-75 [held] (steps 3 -> 6)

- step 1 (navigation path): `Open "Settings" → "Work Orders".` => "Require Ordering Parts" is on.
  - `Click the profile button at the right end of the top bar.` => The profile menu opens.
  - `Click "Settings" in the profile menu.` => The settings pages open with their left navigation.
  - `Click "Settings" in the left navigation.` => The Settings page opens.
  - `Click the "Work Orders" tab.` => "Require Ordering Parts" is on.

### PR-D-77 [held] (steps 4 -> 5)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-81 [held] (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-82 (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-85 [held] (steps 6 -> 7)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

### PR-D-86 [held] (steps 5 -> 6)

- step 1 (navigation path): `Open "Parts" → "Vendor Invoices" from the left menu.` => "PR-D-86-INV" is listed.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Vendor Invoices" in the Parts left navigation.` => The Vendor Invoices list opens.

### PR-D-87 [held] (steps 2 -> 3)

- step 1 (navigation path): `Open "Parts" → "Tasks" from the left menu.` => The "Requested" tab is selected.
  - `Click "Parts" in the top menu.` => The Parts page opens.
  - `Click "Tasks" under "Supply Chain" in the Parts left navigation.` => Tasks opens.

