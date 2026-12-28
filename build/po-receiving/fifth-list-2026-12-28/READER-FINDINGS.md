# PO and Receiving: independent read of the 202 new tests (28 Dec 2026)

- Read: 202 of 202, in full, from a copy taken at the start. Not finished: none.
- Open faults: 36 (16 wrong, 3 cannot-run, 7 weak, 10 wording).
- While I read, the list went from 202 to 193 new tests and 13 of them were edited. I read those edits as differences. Every corrected value below is built on the edited list, so applying it does not undo those edits.
- List used for the corrected values: sha256 ca5c4ac40626deaf. If a test below is edited again first, merge by hand.
- Every number was recalculated. No arithmetic fault was found.
- Full corrected values, in the list's own field formats: READER-FINDINGS.json.

## Faults I also found that the edited list already fixes

- PR-F5-1-28: second user had Order parts without See Financial Data.
- PR-F5-4-40: Add Part on PO detail is a window, not a row.
- PR-F5-2-17: nothing on the Receive tab to judge (partly fixed; the rest is below).
- Repeats, now removed: PR-F5-1-46, PR-F5-1-47, PR-F5-4-41, PR-F5-5-03, PR-F5-5-05, PR-F5-5-13, PR-F5-5-14, PR-F5-5-15.

## Patterns

- Unit cost with two decimals where the source says five (Receive tab, Receive Parts, vendor invoice page, Edit Vendor Invoice).
- Sell price read on Auth To Order, which has no Sell Price column.
- No Charge work orders without the "Internal Work Orders" setting.
- "Not offered" or "does not show" with nothing in the same test that does show it.
- The same rule written by two workers.
- The eight held report tests quote the Sales report's row.

## Not settled

- PR-F5-4-21 step 3: no source gives the decimals on the bulk receive page, so I left $0.00 there.
- PR-F5-3-32: "Read both parts with the Open API" names no call. I found no parts call in our files; it can be named once SV-14670 is ready. Not counted as a fault.
- PR-F5-5-31: "Redo parts cost" has no test. I give no steps because I found no source for making a redo part.
- Existing test PR-S1-88 reads Sell Price on Auth To Order, and PR-S13-58 and PR-S13-139 show costs with two decimals. They are outside the 202; please check them.

## Open faults

### wrong (16)

**PR-F5-1-10: Changing the rest on Auth To Order leaves the ordered part's PO alone**

- What is wrong: Steps 5 and 6 type Qty 4 on an Auth To Order row that needs only 1 and expect Save to work. Save is refused there, so the test fails on a correct build. The rule being tested (question 69) is about changing the quantity on the work order.
- Source: PRD comment item 58 with S2-R18: a Qty above what the job still needs disables Order and the row's Save, with "Only [N] still needed." R2: the rest is "its own row"; R69: "If the rest of the part is on its own Auth To Order row, changing one row doesn't change the other."
- New title: Changing the part still to order leaves the ordered part's PO alone
- New preconditions:
  - Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
  - Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
  - Work at one location for the whole test.
  - Have a vendor named "PR-F5-1-10 Vendor".
  - Have a work order for customer "PR-F5-1-10 Customer" with one approved line holding part "PR-F5-1-10-HOSE" (description "PR-F5-1-10 Hose", quantity 3, vendor "PR-F5-1-10 Vendor", cost $25.00, sell price $40.00), of which 2 were ordered on Auth To Order (Qty changed to 2, then "Order") and none received. Note the PO number.
- New steps:
  1. Open the work order for "PR-F5-1-10 Customer" from "Work Orders" in the top menu.
  2. Click the "Parts" tab.
  3. Change the quantity of the row that is Auth to order to 4.
  4. Save the part.
  5. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
  6. Type the noted PO number in the list's search.
  7. Open the PO.
- New results:
  - Step 1: The work order opens.
  - Step 2: "PR-F5-1-10-HOSE" shows on two rows: quantity 2, Awaiting, and quantity 1, Auth to order.
  - Step 3: The quantity field shows 4.
  - Step 4: That row shows quantity 4, Auth to order. / The other row still shows quantity 2, Awaiting.
  - Step 5: The Purchase Orders list opens.
  - Step 6: The PO is listed.
  - Step 7: "PR-F5-1-10-HOSE" still shows Ordered 2 and Outstanding 2.

**PR-F5-1-15: A price typed before the first cost becomes the tier's price at receipt**

- What is wrong: Steps 4 and 6 read a sell price on Auth To Order, which has no Sell Price column (Cost only). Steps 10 and 11 show the cost with two decimals where Receive and Receive Parts show five. The price check stays in step 10, on Receive, which does show Sell Price.
- Source: Design columns: Auth To Order has Cost and no Sell Price; Receive has Cost and Sell Price (design-2026-12-21/DESIGN-VISUAL-INVENTORY.md). Question page Q4 / S1-R19: "Tasks shows five decimals when the part has a PO line, and two when it doesn't." PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000."
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Auth To Order tab opens.
  - Step 3: The work order group is listed.
  - Step 4: "PR-F5-1-15-HOSE" shows "No cost yet".
  - Step 5: The cell shows 40.00.
  - Step 6: "Unsaved" goes away and the Cost shows $40.00.
  - Step 7: A message says 1 part was ordered and names the PO.
  - Step 8: The Receive tab opens.
  - Step 9: The work order group is listed.
  - Step 10: "PR-F5-1-15-HOSE" is listed with cost $40.00000 and sell price $100.00: ordering did not change the price.
  - Step 11: Receive Parts opens with cost $40.00000.
  - Step 12: "Vendor Invoice #" shows "PR-F5-1-15-INV".
  - Step 13: Receive Parts closes with no error message.
  - Step 14: The work order opens.
  - Step 15: "PR-F5-1-15-HOSE" shows cost $40.00 and sell price $60.00 ($40.00 + 50%), not $100.00.

**PR-F5-6-03: Add Part on Tasks accepts a negative sell price**

- What is wrong: Step 11 reads the sell price on Auth To Order, which has no Sell Price column, so the one result this test is for cannot be seen.
- Source: Design columns: Auth To Order has Cost and no Sell Price (design-2026-12-21/DESIGN-VISUAL-INVENTORY.md).
- New steps:
  1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
  2. Click the blue "Add Part" button in the toolbar.
  3. Choose the noted work order in "Destination".
  4. Type "PR-F5-6-03 Clip" in "Description".
  5. Type 1 in "Qty".
  6. Type 10.00 in "Cost".
  7. Type -3.00 in "Sell price".
  8. Click "Save".
  9. Open the work order for "PR-F5-6-03 Customer" from "Work Orders" in the top menu.
  10. Click the "Parts" tab.
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Add Part row opens and "Sell price" is empty.
  - Step 3: The work order shows.
  - Step 4: The description shows.
  - Step 5: The quantity shows.
  - Step 6: The cost shows.
  - Step 7: "Sell price" shows the negative amount and no message shows.
  - Step 8: The part is added and a message says it was added to the noted work order.
  - Step 9: The work order opens.
  - Step 10: "PR-F5-6-03 Clip" shows with cost $10.00 and a sell price of minus $3.00.

**PR-F5-1-14: A cost changed on the Receive tab moves the sell price too**

- What is wrong: The unit cost is written with two decimals in step 4, step 6, where the screen shows five. A tester would fail a correct build.
- Source: Question page Q4 / S1-R19: "Tasks shows five decimals when the part has a PO line, and two when it doesn't."
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Receive tab opens.
  - Step 3: The work order group is listed.
  - Step 4: "PR-F5-1-14-PAD" shows cost $60.00000 and sell price $90.00.
  - Step 5: The cell shows 66.00 and "Unsaved" shows.
  - Step 6: The row shows cost $66.00000 and sell price $99.00 ($66.00 × $90.00 ÷ $60.00).
  - Step 7: The work order opens.
  - Step 8: "PR-F5-1-14-PAD" shows cost $66.00 and sell price $99.00.

**PR-F5-1-04: A PO line's Cost and Total Cost follow the received cost and a Cancel**

- What is wrong: The unit cost is written with two decimals in step 5, where the screen shows five. A tester would fail a correct build.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000." (PO detail keeps $5.00 and $6.00, as in item 17 of the PRD comment.)
- New results:
  - Step 1: It shows Ordered 10, Cost $5.00 and Total Cost $50.00 (10 × $5.00).
  - Step 2: Receive Parts opens.
  - Step 3: "Vendor Invoice #" shows "PR-F5-1-04-INV".
  - Step 4: The quantity shows 6.
  - Step 5: The cost shows $6.00000.
  - Step 6: Receive Parts closes with no error message.
  - Step 7: It shows Received 6, Outstanding 4, Cost $6.00 and Total Cost $60.00 (10 × $6.00).
  - Step 8: A confirmation titled "Cancel the 4 PR-F5-1-04 Filter not yet received?" opens.
  - Step 9: The line shows Ordered 10, Received 6, Cancelled 4, Outstanding 0, Cost $6.00 and Total Cost $36.00 ($6.00 × (10 − 4)).

**PR-F5-5-01: Entering a missing stock cost leaves used units at the cost they were used at**

- What is wrong: The unit cost is written with two decimals in step 6, where the screen shows five. A tester would fail a correct build.
- Source: Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: The Parts page opens.
  - Step 2: The Vendor Invoices list opens.
  - Step 3: It shows "PR-F5-5-01 Belt" × 4 with an empty cost.
  - Step 4: The page turns into the form.
  - Step 5: The line Total reads $40.00 (4 × $10.00).
  - Step 6: The vendor invoice shows cost $10.00000 for the line.
  - Step 7: The Parts page opens.
  - Step 8: The Inventory page opens.
  - Step 9: The quantity in stock reads 5. / Avg Cost reads $9.60 ((1 × $8.00 + 4 × $10.00) ÷ 5): the 5 used units came off the oldest receipt.
  - Step 10: The work order opens.
  - Step 11: The 5 "PR-F5-5-01 Belt" still show cost $4.80 each, not $0.00 and not $9.60.

**PR-F5-5-02: On a Fixed Line Total line with two parts a new cost moves their shares**

- What is wrong: The unit cost is written with two decimals in step 6 (action and result), where Receive Parts shows five.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000."
- New steps:
  1. Open the work order for "PR-F5-5-02 Customer".
  2. Click "Parts" in the top menu.
  3. Click "Purchase Orders" in the Parts left navigation.
  4. Click "Receive" on the row of the PO that holds "PR-F5-5-02 Pad".
  5. In "Vendor Invoice #", type "F5502-INV".
  6. In the Cost box of "PR-F5-5-02 Pad", replace $60.00000 with 90.00.
  7. Click "Receive Parts (2)".
  8. Open the work order for "PR-F5-5-02 Customer".
- New results:
  - Step 1: The job line total reads $250.00. / Both parts show a sell price: each one's share of the fixed amount. Note both, and add them up.
  - Step 2: The Parts page opens.
  - Step 3: The Purchase Orders list opens.
  - Step 4: Receive Parts opens with both parts.
  - Step 5: "Vendor Invoice #" shows F5502-INV.
  - Step 6: The Cost box shows $90.00000.
  - Step 7: Receive Parts closes with no error message.
  - Step 8: "PR-F5-5-02 Pad" shows cost $90.00 and a higher sell price than noted. "PR-F5-5-02 Rotor" shows cost $40.00 and a lower sell price than noted. / The two sell prices add up to the total noted in step 1. / The job line total still reads $250.00.

**PR-F5-4-18: A 0.00 cost typed on Tasks does not hold the vendor invoice**

- What is wrong: The unit cost is written with two decimals in step 12, step 16, where the screen shows five. A tester would fail a correct build.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000." Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Auth To Order tab opens.
  - Step 3: The work order group is listed.
  - Step 4: "PR-F5-4-18 Clip" shows "No cost yet" and no amber "Cost missing".
  - Step 5: The cell can be typed in.
  - Step 6: The cell shows 0.00 and "Unsaved" shows on the row.
  - Step 7: "Unsaved" goes away and the Cost shows $0.00.
  - Step 8: A message names the PO number and "PR-F5-4-18 Vendor".
  - Step 9: The Receive tab opens with its groups closed.
  - Step 10: "PR-F5-4-18 Clip" shows.
  - Step 11: The row is ticked.
  - Step 12: Receive Parts opens. The Cost box of "PR-F5-4-18 Clip" reads $0.00000 with no amber outline and no "Cost missing".
  - Step 13: The field shows "PR-F5-4-18-INV".
  - Step 14: The receipt saves.
  - Step 15: The Vendor Invoices list opens.
  - Step 16: The vendor invoice reads Unpaid with no "Needs Export Review" badge and no "Line cost missing". / The line cost reads $0.00000.

**PR-F5-4-19: A 0.00 cost typed on the work order does not hold the vendor invoice**

- What is wrong: The unit cost is written with two decimals in step 14, step 18, where the screen shows five. A tester would fail a correct build.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000." Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: A new part row opens.
  - Step 2: The part number shows.
  - Step 3: The description shows.
  - Step 4: The quantity shows 1.
  - Step 5: The vendor shows.
  - Step 6: The cost shows 0.00 with no amber "Cost missing".
  - Step 7: The sell price shows.
  - Step 8: "PR-F5-4-19 Clip" is listed on the line.
  - Step 9: The part shows Awaiting.
  - Step 10: Tasks opens on the "Requested" tab.
  - Step 11: The Receive tab opens with its groups closed.
  - Step 12: "PR-F5-4-19 Clip" shows.
  - Step 13: The row is ticked.
  - Step 14: Receive Parts opens. The Cost box of "PR-F5-4-19 Clip" reads $0.00000 with no amber outline and no "Cost missing".
  - Step 15: The field shows "PR-F5-4-19-INV".
  - Step 16: The receipt saves.
  - Step 17: The Vendor Invoices list opens.
  - Step 18: The vendor invoice reads Unpaid with no "Needs Export Review" badge and no "Line cost missing". / The line cost reads $0.00000.

**PR-F5-4-20: Quick Receive takes a typed 0.00 cost and never shows Cost missing**

- What is wrong: The unit cost is written with two decimals in step 10, where the screen shows five. A tester would fail a correct build.
- Source: Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Quick Receive window opens with one part row, "Cost" blank.
  - Step 3: "Vendor" reads "PR-F5-4-20 Vendor".
  - Step 4: The field shows "PR-F5-4-20-INV".
  - Step 5: "Part Number" reads "PR-F5-4-20 Clip".
  - Step 6: "Description" reads "PR-F5-4-20 Free Clip". / The blank "Cost" box has no amber outline and no "Cost missing".
  - Step 7: "Cost" reads 0.00 with no amber outline.
  - Step 8: The receipt saves.
  - Step 9: The Vendor Invoices list opens.
  - Step 10: The vendor invoice reads Unpaid with no "Needs Export Review" badge and no "Line cost missing". / The line cost reads $0.00000.

**PR-F5-4-21: The bulk receive page shows Cost missing on $0.00 until 0.00 is typed**

- What is wrong: The unit cost is written with two decimals in step 8, where the screen shows five. A tester would fail a correct build.
- Source: Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: The Purchase Orders list opens.
  - Step 2: The bar reads "1 selected".
  - Step 3: The bulk receive page opens. The Cost box of "PR-F5-4-21 Filter" reads $0.00 with an amber outline and "Cost missing".
  - Step 4: The amber outline and "Cost missing" go away.
  - Step 5: The field shows "PR-F5-4-21-INV".
  - Step 6: The PO is saved as received.
  - Step 7: The Vendor Invoices list opens.
  - Step 8: The vendor invoice reads Unpaid with no "Needs Export Review" badge and no "Line cost missing". / The line cost reads $0.00000.

**PR-F5-4-22: Typing 0.00 in Edit Vendor Invoice clears the Line cost missing hold**

- What is wrong: The unit cost is written with two decimals in step 3, where the screen shows five. A tester would fail a correct build.
- Source: Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: The Vendor Invoices list opens.
  - Step 2: The "Needs Export Review" badge shows with "Line cost missing".
  - Step 3: The page turns into the form. The Cost box of "PR-F5-4-22 Filter" reads $0.00000 with an amber outline and "Cost missing".
  - Step 4: The amber outline and "Cost missing" go away.
  - Step 5: "Vendor Invoice PR-F5-4-22-INV saved." shows. / The badge and "Line cost missing" are gone. The status reads Unpaid.

**PR-F5-5-06: US QuickBooks: the bill leaves out the tax and keeps freight and charges**

- What is wrong: The unit cost is written with two decimals in step 2, where the screen shows five. A tester would fail a correct build.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000."
- New results:
  - Step 1: The Purchase Orders list opens.
  - Step 2: Receive Parts opens with 3 "PR-F5-5-06 Brake Pad" at $40.00000.
  - Step 3: "Vendor Invoice #" shows F5506-INV.
  - Step 4: The freight box opens.
  - Step 5: The amount shows 15.00.
  - Step 6: A Freight row of $15.00 shows.
  - Step 7: A new vendor charge row shows.
  - Step 8: The row reads "Shop fee".
  - Step 9: The row shows $5.00.
  - Step 10: The tax box opens.
  - Step 11: Total reads $150.00 (3 × $40.00 + $15.00 + $5.00 + $10.00).
  - Step 12: "Receipt saved" shows.
  - Step 13: It shows Tax $10.00 and Total $150.00, with no "QB Unexported" badge.
  - Step 14: One bill "F5506-INV" is found.
  - Step 15: It shows parts $120.00, freight $15.00 and "Shop fee" $5.00, and no tax. / Its total is $140.00: $10.00 lower than in ShopView ($150.00 − $10.00 tax).

**PR-F5-5-34: Canada QuickBooks: a bill carries the parts, freight, charge and tax of ShopView**

- What is wrong: The unit cost is written with two decimals in step 2, where the screen shows five. A tester would fail a correct build.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000."
- New results:
  - Step 1: The Purchase Orders list opens.
  - Step 2: Receive Parts opens with 3 "PR-F5-5-34 Brake Pad" at $40.00000.
  - Step 3: "Vendor Invoice #" shows F5534-INV.
  - Step 4: The freight box opens.
  - Step 5: The amount shows 15.00.
  - Step 6: A Freight row of $15.00 shows.
  - Step 7: A new vendor charge row shows.
  - Step 8: The row reads "Shop fee".
  - Step 9: The row shows $5.00.
  - Step 10: The tax box opens.
  - Step 11: Total reads $150.00 (3 × $40.00 + $15.00 + $5.00 + $10.00).
  - Step 12: "Receipt saved" shows.
  - Step 13: It shows Tax $10.00 and Total $150.00, with no "QB Unexported" badge.
  - Step 14: One bill "F5534-INV" is found.
  - Step 15: It shows parts $120.00, freight $15.00, "Shop fee" $5.00 and tax $10.00. / Its total is $150.00, the same as in ShopView.

**PR-F5-5-35: Canada QuickBooks: a vendor invoice with no tax still makes its bill**

- What is wrong: The unit cost is written with two decimals in step 2, where the screen shows five. A tester would fail a correct build.
- Source: PRD S6-R22: "In Receive Parts, accept unit costs to five decimal places and display all five ... a unit cost of $2 displays as $2.00000."
- New results:
  - Step 1: The Purchase Orders list opens.
  - Step 2: Receive Parts opens with 1 "PR-F5-5-35 Strut" at $100.00000.
  - Step 3: "Vendor Invoice #" shows F5535-INV.
  - Step 4: Tax is $0.00 and Total reads $100.00.
  - Step 5: "Receipt saved" shows.
  - Step 6: It shows Total $100.00, with no "QB Unexported" badge.
  - Step 7: One bill "F5535-INV" is found.
  - Step 8: It shows the part at $100.00, no tax amount and a total of $100.00.

**PR-F5-3-30: A receipt from before the release leaves the part with other periods**

- What is wrong: The unit cost is written with two decimals in step 7, where the screen shows five. A tester would fail a correct build.
- Source: Question page Q34: "The vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals (S6-R22)."
- New results:
  - Step 1: The Part Library page opens.
  - Step 2: "PR-F5-3-30-332.34" is listed.
  - Step 3: The part's page opens with its "Parts" table.
  - Step 4: Invoice number "PR-F5-3-30-INV" is no longer listed, although the "before" picture shows it.
  - Step 5: The Vendor Invoices list opens.
  - Step 6: Vendor invoice "PR-F5-3-30-INV" is listed.
  - Step 7: It still holds "PR-F5-3-30-33234", quantity 1, at $5.00000.

### cannot-run (3)

**PR-F5-4-44: No + Add Part under a Complete, invoiced, paid or closed work order**

- What is wrong: The closed No Charge work order cannot be made unless "Internal Work Orders" is on, and the test does not ask for it.
- Source: The live No Charge tests and PR-F5-1-12 and PR-F5-5-31 all ask for this setting.
- New preconditions:
  - Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View', 'Work order lines → Create & Edit' and 'See Financial Data'.
  - Work at one location for the whole test.
  - Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off.
  - Make sure Settings → Work Orders → "Internal Work Orders" is on.
  - Have a vendor created for this test, "PR-F5-4-44 Vendor".
  - Have five work orders, each with one part from "PR-F5-4-44 Vendor" ordered and not received: one for "PR-F5-4-44 Open" that is not Complete, one for "PR-F5-4-44 Complete" that is Complete, one for "PR-F5-4-44 Invoiced" that is invoiced, one for "PR-F5-4-44 Paid" that is paid, and one No Charge work order for "PR-F5-4-44 Closed" that is closed.

**PR-F5-2-12: A part on an invoiced, paid or closed job cannot be deleted**

- What is wrong: The closed No Charge work order cannot be made unless "Internal Work Orders" is on, and the test does not ask for it. Also, "no delete icon" has nothing to compare with: the test would pass if the icon were missing everywhere.
- Source: R18: "a part on an invoiced, paid or closed job can't be deleted", while a partly received part on an open job can be deleted (PRD comment item 12).
- New preconditions:
  - Sign in as a user whose role has 'Work orders → Create & Edit' and 'Work order lines → Create & Edit'.
  - Work at one location for the whole test.
  - Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is off.
  - Make sure Settings → Work Orders → "Internal Work Orders" is on.
  - Have a vendor created for this test, "PR-F5-2-12 Vendor".
  - Have three work orders created for this test, each with one approved line holding "PR-F5-2-12 Hose" (quantity 5, vendor "PR-F5-2-12 Vendor") with 3 of the 5 received: one for customer "PR-F5-2-12 Invoiced" that is invoiced and not paid, one for customer "PR-F5-2-12 Paid" that is invoiced and paid in full, and a No Charge work order for customer "PR-F5-2-12 Closed" that is closed.
  - Have a fourth work order created for this test, for customer "PR-F5-2-12 Open", that is open and not invoiced, with the same part: "PR-F5-2-12 Hose" (quantity 5, vendor "PR-F5-2-12 Vendor") with 3 of the 5 received.
- New steps:
  1. Open the work order for "PR-F5-2-12 Open".
  2. Open the work order for "PR-F5-2-12 Invoiced".
  3. Open the work order for "PR-F5-2-12 Paid".
  4. Open the work order for "PR-F5-2-12 Closed".
- New results:
  - Step 1: "PR-F5-2-12 Hose" is on its line. / Its row has a delete icon that can be clicked. Do not click it.
  - Step 2: "PR-F5-2-12 Hose" is on its line. / Its row has no delete icon that can be clicked.
  - Step 3: "PR-F5-2-12 Hose" is on its line. / Its row has no delete icon that can be clicked.
  - Step 4: "PR-F5-2-12 Hose" is on its line. / Its row has no delete icon that can be clicked.

**PR-F5-5-09: A Draft PO shows the vendors of its lines in the Vendor column**

- What is wrong: The test does not say how two approved parts come to be on a Draft PO with nothing ordered, and does not ask for "Require Ordering Parts" on. With it off those parts are no longer Draft and the PO leaves Drafts.
- Source: PRD comment item 16: "When Require Ordering Parts is turned off, an approved job part on a Draft PO moves to Receive as Awaiting and its line is no longer Draft." S5-R16: Undo Placement "returns those lines to Draft on their PO".
- New preconditions:
  - Sign in as a user whose role has 'Vendor and order management → View'.
  - Work at a location you can access.
  - Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
  - Have two vendors created for this test, "PR-F5-5-09 Napa" and "PR-F5-5-09 Parts Co".
  - Have a work order created for this test, by a user with full rights, with one approved line holding "PR-F5-5-09-A" (quantity 1, vendor "PR-F5-5-09 Napa") and "PR-F5-5-09-B" (quantity 1, vendor "PR-F5-5-09 Parts Co"). Both were ordered and then put back with "Undo Placement", so both are Draft lines on the work order's PO and nothing is on order. Note the PO number.

### weak (7)

**PR-F5-1-36: A teammate's stock order from another page blocks mine until a reload**

- What is wrong: After the reload the test searches at once. No source says a reload stays on the Inventory tab, and Tasks otherwise opens on Requested, where the vendor group is not listed.
- Source: S1: Tasks opens on the Requested tab. No source line covers a reload.
- New steps:
  1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
  2. Click the "Inventory" tab.
  3. Type "PR-F5-1-36" in Search.
  4. Expand the vendor group.
  5. Tick "PR-F5-1-36-FILTER".
  6. In the second browser, click "Save & Close" in the New PO window.
  7. In the first browser, without reloading the page, click "Order" on the bar.
  8. Reload the page.
  9. Click the "Inventory" tab.
  10. Type "PR-F5-1-36" in Search.
  11. Expand the vendor group.
  12. Click "Order" on the row.
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Inventory tab opens.
  - Step 3: The "PR-F5-1-36 Vendor" group is listed.
  - Step 4: "PR-F5-1-36-FILTER" shows with Order Qty 8 (10 − 2).
  - Step 5: The bar shows.
  - Step 6: The PO is saved as ordered with "PR-F5-1-36 Vendor".
  - Step 7: Nothing is ordered. The row shows "PR-F5-1-36-FILTER was ordered by PR-F5-1-36 Teammate at" and the time, then "Untick it to continue."
  - Step 8: Tasks loads again.
  - Step 9: The Inventory tab opens.
  - Step 10: The "PR-F5-1-36 Vendor" group is listed: 2 in stock + 1 on order = 3, still at or below Min 4.
  - Step 11: "PR-F5-1-36-FILTER" shows with Order Qty 7 (10 − 2 − 1).
  - Step 12: A message says the part was ordered and names the PO.

**PR-F5-1-08: After a partial receipt only the quantity still to come can be changed**

- What is wrong: Step 3 says 0 "cannot be saved" but nothing is saved in that step, so the tester has nothing to judge.
- Source: R69: "After a partial receipt, staff can still change the quantity still to come. It must be more than 0."
- New steps:
  1. Open the work order for "PR-F5-1-08 Customer" from "Work Orders" in the top menu.
  2. Click the "Parts" tab.
  3. Type 0 as the quantity still to come.
  4. Save the part.
  5. Change the quantity still to come to 5.
  6. Save the part.
  7. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
  8. Type the noted PO number in the list's search.
  9. Open the PO.
- New results:
  - Step 1: The work order opens.
  - Step 2: "PR-F5-1-08-HOSE" shows 1 received and 3 still to come.
  - Step 3: 0 is typed in the field.
  - Step 4: 0 is not saved: it must be more than 0. The hose still shows 1 received and 3 still to come.
  - Step 5: The field shows 5.
  - Step 6: The hose shows 1 received and 5 still to come.
  - Step 7: The Purchase Orders list opens.
  - Step 8: The PO is listed.
  - Step 9: "PR-F5-1-08-HOSE" shows Ordered 6 (1 + 5), Received 1, Outstanding 5.

**PR-F5-2-17: Part Library Create & Edit alone still gives read-only Tasks**

- What is wrong: The answer the test quotes says Receive shows only stock parts, and item 34 says the PO number is not a link. Neither is checked, and no job part exists that could wrongly show.
- Source: R57: "Receive shows only inventory (stock) parts on order. Work-order and part-sale parts don't show." PRD comment item 34: "The PO number shows but isn't a link".
- New preconditions:
  - Sign in as a user whose role has 'Part Library and Inventory → Create & Edit' and does not have any 'Vendor and order management' permission, 'Work orders → Order parts', 'Part sales → Create & Edit' or 'See Financial Data'.
  - Work at one location for the whole test.
  - Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
  - Have a vendor created for this test, "PR-F5-2-17 Vendor".
  - Have an inventory part created for this test, "PR-F5-2-17 Filter", with Min 4, Total Qty 0, vendor "PR-F5-2-17 Vendor" and cost $8.00, not on order.
  - Have a placed inventory PO for "PR-F5-2-17 Vendor" with 1 "PR-F5-2-17 Belt" at $5.00, nothing received.
  - Have a work order created for this test, by a user with full rights, for customer "PR-F5-2-17 Customer" with one approved line holding "PR-F5-2-17 Hose" (quantity 1, cost $5.00, vendor "PR-F5-2-17 Vendor"), ordered and not received.
- New results:
  - Step 1: The Parts menu shows "Part Library" and "Supply Chain".
  - Step 2: Tasks opens on the "Inventory" tab. / Only two tabs show: "Inventory" and "Receive". There is no "Requested" and no "Auth To Order" tab.
  - Step 3: The "PR-F5-2-17 Vendor" group is listed.
  - Step 4: "PR-F5-2-17 Filter" is listed. Its fields cannot be changed and it has no "Order" button. / No dollar amount shows on the page.
  - Step 5: The Receive tab opens.
  - Step 6: The group of the inventory PO is listed.
  - Step 7: "PR-F5-2-17 Belt" is listed as still to be received. / It has no "Receive" and no "Cancel" that can be clicked, and none of its fields can be changed. / No dollar amount shows on the page. / Its PO number shows as plain text, not a link. / "PR-F5-2-17 Hose" is not listed: only stock parts show.

**PR-F5-3-25: Receive Later is not offered to staff without See Financial Data**

- What is wrong: "No Receive Later" would also pass if the choice were missing for everyone or the record were set up wrongly. The test needs a user who does see it on the same part.
- Source: Q116: "Receive Later sits with Receive on the work order, which needs Order parts".
- New preconditions:
  - Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View' and 'Work orders → Receive later', and does not have 'See Financial Data' or 'Work orders → Order parts'.
  - Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
  - Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on.
  - Have a vendor created for this test, "PR-F5-3-25 Napa".
  - Have a work order created for this test, by a user with full rights, for customer "PR-F5-3-25 Customer" with one approved line holding only part "PR-F5-3-25 Filter" (quantity 1, cost $10.00, vendor "PR-F5-3-25 Napa"), ordered and not received.
  - Have a second browser (or a private window) signed in as a second user whose role has 'Work orders → View', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Work orders → Receive later', 'Vendor and order management → View', 'Part Library and Inventory → View' and 'See Financial Data'.
- New steps:
  1. Open the work order for "PR-F5-3-25 Customer".
  2. Open "Tasks".
  3. Click the "Receive" tab.
  4. Open the group of the work order, with the group's arrow.
  5. In the second browser, open the same work order.
  6. In the second browser, click the arrow beside "Receive" on "PR-F5-3-25 Filter".
- New results:
  - Step 1: "PR-F5-3-25 Filter" is listed with no "Receive Later".
  - Step 2: Tasks opens.
  - Step 3: The Receive tab opens with its groups closed.
  - Step 4: "PR-F5-3-25 Filter" is listed with "Receive", and with no "Receive Later".
  - Step 5: "PR-F5-3-25 Filter" is listed with "Receive".
  - Step 6: A menu opens with "Receive Later".

**PR-F5-4-47: Add Part on Tasks leaves out jobs the user cannot add parts to**

- What is wrong: "Not offered" would also pass if the two records could never be chosen, or the search did not find numbers. The test needs a user who is offered both.
- Source: Q8: "a work order needs Work order lines › Create & Edit and a part sale needs Part sales › Create & Edit".
- New preconditions:
  - Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Part sales → View' and 'See Financial Data', and does not have 'Work order lines → Create & Edit' or 'Part sales → Create & Edit'.
  - Work at one location for the whole test.
  - Have a work order for customer "PR-F5-4-47 Customer" with one approved line. Note its number.
  - Have a part sale for customer "PR-F5-4-47 Customer" that is authorized and not invoiced. Note its number.
  - Have a second browser (or a private window) signed in as a second user with the same permissions plus 'Work order lines → Create & Edit' and 'Part sales → Create & Edit'.
- New steps:
  1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
  2. Click the blue "Add Part" button in the toolbar.
  3. Type the noted work order number in Destination.
  4. Replace it with the noted part sale number.
  5. In the second browser, click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
  6. In the second browser, click the blue "Add Part" button in the toolbar.
  7. In the second browser, type the noted work order number in Destination.
  8. In the second browser, replace it with the noted part sale number.
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The add-part row opens with "Inventory" at the top of the Destination list.
  - Step 3: The work order is not offered. "Inventory" is still offered.
  - Step 4: The part sale is not offered. "Inventory" is still offered.
  - Step 5: Tasks opens on the "Requested" tab.
  - Step 6: The add-part row opens.
  - Step 7: The work order is offered.
  - Step 8: The part sale is offered.

**PR-F5-1-33: The PO column header on Tasks explains what the dash means**

- What is wrong: The test creates no parts. On a tab with nothing listed there may be no column header to hover over.
- Source: PRD comment item 58 (S1-R47) gives the tooltip for the column header on Tasks.
- New preconditions:
  - Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data'.
  - Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
  - Work at one location for the whole test.
  - Have a vendor named "PR-F5-1-33 Vendor".
  - Have a work order for customer "PR-F5-1-33 Customer" with one line that is not approved holding "PR-F5-1-33 Lamp" (quantity 1, no sell price), and one approved line holding "PR-F5-1-33 Hose" (quantity 1, vendor "PR-F5-1-33 Vendor", cost $5.00, sell price $9.00), not ordered, and "PR-F5-1-33 Belt" (same details), ordered and not received.
  - Have an inventory part "PR-F5-1-33 Filter" at this location with Min 4, Max 10, Total Qty 0, vendor "PR-F5-1-33 Vendor" and cost $8.00, not on order.
  - Start on the Parts page (top menu "Parts").

**PR-F5-6-06: Quick Receive with a cost of 0.00 saves without a hold**

- What is wrong: Repeats PR-F5-4-20, which does the same Quick Receive with 0.00 typed and also checks that no amber "Cost missing" shows, that the status is Unpaid and that there is no "Needs Export Review" badge. Nothing in this test is checked only here.
- Source: Both rest on the same rule: a 0.00 typed by staff with See Financial Data counts as confirmed (PRD comment item 44, Q111).
- Fix: remove (covered by PR-F5-4-20; add S6-R43 to that test's refs)

### wording (10)

**PR-F5-4-31: Delete is refused with an alert when someone else has just made a credit**

- What is wrong: Step 6 bundles several actions: quantity, price and save.
- Source: Test format: one action per step.
- New steps:
  1. In browser 1, go to "Vendor Invoices".
  2. In browser 1, click the "⋮" on the "PR-F5-4-31-INV" row.
  3. In browser 1, click "Delete Vendor Invoice".
  4. In browser 2, open vendor invoice "PR-F5-4-31-INV".
  5. In browser 2, click "Create Credit".
  6. In browser 2, type 1 as the quantity on the "PR-F5-4-31 Filter" row.
  7. In browser 2, change the price on that row to 5.00.
  8. In browser 2, save the credit.
  9. In browser 1, click "Delete Vendor Invoice" in the question.
  10. In browser 1, click "Refresh" in the alert.
  11. In browser 1, click the "⋮" on the "PR-F5-4-31-INV" row.
  12. In browser 1, open the "PR-F5-4-31 Filter" part.
- New results:
  - Step 1: The Vendor Invoices list opens.
  - Step 2: "Delete Vendor Invoice" is offered.
  - Step 3: The "Delete vendor invoice PR-F5-4-31-INV?" question opens.
  - Step 4: "Create Credit" shows at the top right.
  - Step 5: The Create Credit page opens with "PR-F5-4-31 Vendor".
  - Step 6: The row shows quantity 1.
  - Step 7: The row shows the price 5.00.
  - Step 8: The credit is recorded.
  - Step 9: The question closes and a yellow alert under the Vendor Invoices title reads "This invoice changed. Refresh to see the latest details. Your entries will be kept." with "Refresh". / The vendor invoice is not deleted.
  - Step 10: The list shows "PR-F5-4-31-INV" with its latest details.
  - Step 11: The menu opens. "Delete Vendor Invoice" is not listed.
  - Step 12: In Stock still reads 2.

**PR-F5-6-02: Add Part on Tasks drops letters and refuses a negative cost**

- What is wrong: Step 8 gives two possible results ("shows the negative amount, or a message…"), so any behaviour passes. Step 9 is the real check.
- Source: Q104: "A negative cost isn't accepted and shows today's own message."
- New results:
  - Step 1: Tasks opens on the "Requested" tab.
  - Step 2: The Add Part row opens with the cursor in "Destination".
  - Step 3: The work order shows.
  - Step 4: The description shows.
  - Step 5: The quantity shows.
  - Step 6: "Cost" stays empty: the letters are not kept.
  - Step 7: "Sell price" stays empty: the letters are not kept. / "Save" can still be clicked.
  - Step 8: The amount is typed in "Cost".
  - Step 9: The part is not added and a message about the cost shows. / The Add Part row stays open with the description still in it.
  - Step 10: "Cost" shows 10.00.
  - Step 11: The part is added and a message says it was added to the noted work order.

**PR-F5-5-24: Service Advisor Analysis shows Cost Pending for a missing part cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Service Advisor Analysis: Parts Cost, Parts Profit, Parts Margin, Total Profit, Total Margin"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Service Advisor Analysis: Parts Cost, Parts Profit, Parts Margin, Total Profit, Total Margin". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-25: Sales By Customer shows Cost Pending for a missing part cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Sales By Customer and Sales By Representative: Parts Margin, Margin, Margin %"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Sales By Customer and Sales By Representative: Parts Margin, Margin, Margin %". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-26: Sales By Representative shows Cost Pending for a missing part cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Sales By Customer and Sales By Representative: Parts Margin, Margin, Margin %"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Sales By Customer and Sales By Representative: Parts Margin, Margin, Margin %". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-27: Sales By Tier shows Cost Pending for a missing part cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Sales By Tier and Sales By Category: Parts Cost, Parts Margin, Parts Margin %"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Sales By Tier and Sales By Category: Parts Cost, Parts Margin, Parts Margin %". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-28: Sales By Category shows Cost Pending for a missing part cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Sales By Tier and Sales By Category: Parts Cost, Parts Margin, Parts Margin %"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Sales By Tier and Sales By Category: Parts Cost, Parts Margin, Parts Margin %". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-29: Parts Velocity shows Cost Pending for stock received without a cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Parts Velocity: Avg Cost, Margin, Margin %"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Parts Velocity: Avg Cost, Margin, Margin %". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-30: Inventory Value shows Cost Pending for stock received without a cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens.
- Source: Q53: "Inventory Value: Unit Cost, Margin, Margin %, Total Cost"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Inventory Value: Unit Cost, Margin, Margin %, Total Cost". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."

**PR-F5-5-31: Internal Work Orders report shows Cost Pending for a missing part cost**

- What is wrong: The quoted source is the row for the Sales report, not for the report this test opens. It also reads only "Parts cost" and leaves out "Redo parts cost", the second column named for this report, so that column has no test.
- Source: Q53: "Internal Work Orders: Parts cost, Redo parts cost"
- New source: PO and Receiving question page, question 53 (saved 27 Dec 2026 19:07 UTC): "Cost Pending shows in these columns. Engineering still has to confirm this list. [...] - Internal Work Orders: Parts cost, Redo parts cost". PRD comment 1105199142 of Ammar Mughamis, 27 Dec 2026 21:59 UTC, item 59: "Please confirm this list of reports and columns, because QA needs it to finish those tests."
