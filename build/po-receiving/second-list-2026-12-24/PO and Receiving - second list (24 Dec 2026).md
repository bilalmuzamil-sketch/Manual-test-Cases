# PO and Receiving: second list (24 Dec 2026)

Tests affected by Ammar's answers of 23 and 24 December. Nothing here is in TMS yet.

## Change C10006771 · Saving a draft PO again as a Draft does not place it

Why: Question 18: Save as Draft never places the order; Save & Close places it when the PO has a vendor, a part and a destination for every part.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Part Library and Inventory → View'.
- Work at one location for the whole test.
- Have an inventory part created for this test, "PR-S2-59 Filter" (part number PR-S2-59-FILTER).
- Have a PO created for this test with "New PO" and "Save as Draft": no vendor, one part line, 4 of "PR-S2-59 Filter". Write down its PO number.
- Start on the "Tasks" page.

**Steps and expected results**

1. Click the "Drafts" button.
   - The Drafts window lists the PO number you wrote down.
2. Click "Open PO" on the row of the PO number you wrote down.
   - The New Purchase Order window opens with the same PO number and 4 of "PR-S2-59 Filter".
3. Click "Save & Close".
   - The confirmation "Save now and add the details later?" opens, because the PO has no vendor.
4. Click "Save as Draft".
   - The confirmation closes and a message says the PO is saved as a Draft.
5. Click the "Drafts" button.
   - The PO is still listed as a Draft, so no order was placed.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006792 · A failed number reservation shows Try Again and makes one Draft

Why: Question 21: the number is reserved when staff choose Save as Draft; before that it is only a preview.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit'.
- Work at one location for the whole test.
- Use a computer where you can turn the network connection off and on (Wi-Fi switch or network cable).

**Steps and expected results**

1. Open "Tasks".
   - The Tasks page opens.
2. Write down the number on the "Drafts" button (0 if there is no button).
   - You have the number of drafts before the test.
3. Open "Purchase Orders".
   - The Purchase Orders list opens.
4. Click "New PO".
   - The "New Purchase Order" window opens.
5. Click "Save & Close".
   - The confirmation "Save now and add the details later?" opens.
6. Turn off the computer's network connection.
   - The computer shows it is offline.
7. Click "Save as Draft".
   - The message "The PO number could not be reserved." shows with a "Try Again" button.
   - No PO number is shown as assigned.
8. Turn the network connection back on.
   - The computer is back online.
9. Click "Try Again".
   - The message "Saved PO [number] as a Draft." shows with a real PO number.
10. Open "Tasks".
   - The "Drafts" button shows a number exactly one higher than the number you wrote down, so only one Draft was made.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006794 · The next-number preview refreshes each time New PO opens

Why: Question 21: until Save as Draft, the number shown is only a preview.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit'. Have a second user, "PR-S3-22 User B", with the same permissions.
- Work at one location for the whole test.
- Use two browsers, one signed in as each user.

**Steps and expected results**

1. In the first browser, open "Purchase Orders".
   - The Purchase Orders list opens.
2. In the first browser, click "New PO".
   - The "New Purchase Order" window shows a next-number preview.
3. In the first browser, write down the number shown as a preview.
   - You have the first preview number.
4. In the first browser, close the window without saving.
   - The window closes.
5. In the second browser, open "Purchase Orders".
   - The Purchase Orders list opens.
6. In the second browser, click "New PO".
   - The "New Purchase Order" window opens.
7. In the second browser, click "Save & Close".
   - The confirmation "Save now and add the details later?" opens.
8. In the second browser, click "Save as Draft".
   - The message "Saved PO [number] as a Draft." shows.
9. In the first browser, click "New PO" again.
   - The preview shows a number different from the one the second browser just saved.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006916 · With ordering off, a removed part is on no PO until it is received

Why: Question 22 (and PRD Validation question 16): the part shows on the Receive tab but is on no PO until it is received; then it goes on the job's PO.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is off.
- Have a vendor created for this test, "PR-S5-63 Vendor".
- Have a work order created for this test for customer "PR-S5-63 Customer" with one approved line holding "PR-S5-63 Hose" (quantity 1, cost $20.00, vendor "PR-S5-63 Vendor"), ordered, nothing received.
- Start on the work order's PO detail page.

**Steps and expected results**

1. Click "Remove Item" on the "PR-S5-63 Hose" line.
   - The confirmation "Remove this item from the PO?" opens.
2. Click "Remove Item" in the confirmation.
   - The message "Removed PR-S5-63 Hose from this PO. It is back in Receive." shows.
3. Click "Parts" in the top menu.
   - The Parts page opens.
4. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
5. Click the "Receive" tab.
   - The Receive tab opens.
6. Type "PR-S5-63" in Search.
   - The group for "PR-S5-63 Customer" is listed.
7. Expand the group for "PR-S5-63 Customer".
   - "PR-S5-63 Hose" is listed with no PO number: it is on no PO.
8. Tick "PR-S5-63 Hose".
   - "PR-S5-63 Hose" is ticked.
9. Click "Receive".
   - Receive Parts opens with "PR-S5-63 Hose".
10. Type "PR-S5-63-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-S5-63-INV.
11. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
12. Open the work order for "PR-S5-63 Customer".
   - "PR-S5-63 Hose" shows as received.
13. Open the work order's PO.
   - The PO lists "PR-S5-63 Hose" as received.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · With ordering off, a deleted PO leaves its part on Receive and on no PO

Why: Question 22, for Delete PO: no test covered a deleted PO while ordering is off.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is off.
- Have a vendor created for this test, "PR-A2-09 Vendor".
- Have a work order created for this test for customer "PR-A2-09 Customer" with one approved line holding "PR-A2-09 Hose" (quantity 1, cost $20.00, vendor "PR-A2-09 Vendor"), ordered, nothing received.
- Start on the work order's PO detail page.

**Steps and expected results**

1. Open the PO's "⋮" menu.
   - The menu lists "Delete PO".
2. Click "Delete PO".
   - The confirmation opens.
3. Click "Delete PO" in the confirmation.
   - The PO is deleted.
4. Click "Parts" in the top menu.
   - The Parts page opens.
5. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens, with no "Auth To Order" tab.
6. Click the "Receive" tab.
   - The Receive tab opens.
7. Type "PR-A2-09" in Search.
   - The group for "PR-A2-09 Customer" is listed.
8. Expand the group for "PR-A2-09 Customer".
   - "PR-A2-09 Hose" is listed with no PO number: it was not ordered again by itself.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007029 · Cost notice on a work-order line after a cost edit on Receive

Why: Question 44: Tiered Pricing is live, so its shorter notice shows.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-S9-2 Vendor", with no default tax.
- Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50 in its Default column.
- Have a work order created for this test for customer "PR-S9-2 Customer", with a part line "PR-S9-2 Brake Pad" (quantity 1, cost $60.00, price $90.00).
- Order "PR-S9-2 Brake Pad" from "PR-S9-2 Vendor" so it sits on a placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S9-2 Brake Pad".

**Steps and expected results**

1. In the Cost box of "PR-S9-2 Brake Pad", replace $60.00 with 66.00.
   - The Cost box shows $66.00.
   - The notice "Updating the cost also updates the sell price." appears under the line.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007656 · Receiving at a new cost keeps the line's margin

Why: Question 44: a line priced by Default still keeps its margin ($99.00); the notice is the shorter one.

**Preconditions**

- Sign in as a user whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts', 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a work order created for this test for the customer "PR-INV-43 Customer", not invoiced, with the vendor part "PR-INV-43 Rotor" (part number PRINV43-RTR, vendor "PR-INV-43 Vendor", quantity 1, cost $60.00, sell price $90.00) ordered on its PO and not received.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Type the work order's number in the list's search.
   - The work order's PO is listed.
4. On the PO's row, click "Receive".
   - Receive Parts opens with "PR-INV-43 Rotor": Cost $60.00, Sell $90.00.
5. Tick "PR-INV-43 Rotor".
   - "PR-INV-43 Rotor" is ticked.
6. Change the Cost of "PR-INV-43 Rotor" to $66.00.
   - Sell changes to $99.00 ($66.00 × 1.5, keeping the 1.5 markup of $90.00 ÷ $60.00).
   - The notice reads "Updating the cost also updates the sell price."
7. Type "PR-INV-43-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-INV-43-1.
8. Type the current date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows the date.
9. Click "Receive Parts (1)".
   - The receipt saves and "PR-INV-43 Rotor" shows cost $66.00 and sell price $99.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007037 · A price typed before the part had a cost is replaced at its first cost

Why: Question 44: from Tiered Pricing, the first cost prices the part, also over a price typed before.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50 in its Default column.
- Have a vendor created for this test, "PR-S9-10 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-S9-10 Customer", with a part line "PR-S9-10 Alternator" (quantity 1, no cost, price $85.00 typed by hand).
- Order "PR-S9-10 Alternator" from "PR-S9-10 Vendor" so it sits on a placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S9-10 Alternator".

**Steps and expected results**

1. In "Vendor Invoice #", type 91001.
   - "Vendor Invoice #" shows 91001.
2. In the Cost box of "PR-S9-10 Alternator", type 50.00.
   - The Cost box shows $50.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-S9-10 Customer".
   - "PR-S9-10 Alternator" shows cost $50.00.
   - Its price reads $75.00 ($50.00 + 50%), not the $85.00 typed before.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007657 · Typing the first cost on Receive Parts replaces a sell price typed before

Why: Question 44: the first cost replaces a sell price typed before it. The test moves out of "What must not change" because this did change on 23 December.

**Preconditions**

- Sign in as a user whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts', 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50 in its Default column.
- Have a work order created for this test for the customer "PR-INV-43b Customer", not invoiced, with the vendor part "PR-INV-43b Rotor" (part number PRINV43B-RTR, vendor "PR-INV-43b Vendor", quantity 1) that had no cost when its sell price was typed as $85.00, ordered on its PO and not received.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Type the work order's number in the list's search.
   - The work order's PO is listed.
4. On the PO's row, click "Receive".
   - Receive Parts opens with "PR-INV-43b Rotor": no cost, Sell $85.00.
5. Tick "PR-INV-43b Rotor".
   - "PR-INV-43b Rotor" is ticked.
6. Type $50.00 in the Cost of "PR-INV-43b Rotor".
   - Sell changes to $75.00 ($50.00 + 50%).
7. Type "PR-INV-43b-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-INV-43b-1.
8. Type the current date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows the date.
9. Click "Receive Parts (1)".
   - The receipt saves and "PR-INV-43b Rotor" shows cost $50.00 and sell price $75.00, not the $85.00 typed before.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A $0.00-cost part that has a price is priced again when a cost is entered

Why: Question 44: left out of today's write because it expected the $30.00 to stay.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up every cost from $0.00 to $1,000.00 by Markup % 50 in its Default column.
- Have a vendor created for this test, "PR-TP-C-04 Vendor", with no default tax.
- The customer created below stays on the Default tier (a new customer starts there).
- Have a work order created for this test, not invoiced, for customer "PR-TP-C-04 Customer", with a part line "PR-TP-C-04 Cap" (quantity 1, cost $0.00, price $30.00).
- Order "PR-TP-C-04 Cap" from "PR-TP-C-04 Vendor" so it sits on a placed PO that is not yet received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-TP-C-04 Cap".

**Steps and expected results**

1. In "Vendor Invoice #", type 990004.
   - "Vendor Invoice #" shows 990004.
2. In the Cost box of "PR-TP-C-04 Cap", replace $0.00 with 40.00.
   - The Cost box shows $40.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-TP-C-04 Customer".
   - "PR-TP-C-04 Cap" shows cost $40.00.
   - Its price reads $60.00 ($40.00 + 50%), not the $30.00 it had before.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A part on a tier customer's work order is priced by its tier at a new cost

Why: Question 44: a line priced by another tier than Default takes that tier's price at a new cost.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'See Financial Data', 'Work orders → Create & Edit', 'Work order lines → Create & Edit' and 'Work orders → Order parts'.
- Work at one location where your role has these permissions.
- Have a pricing tier created for this test, "PR-A2-01 Fleet". In the "General Matrix" (Settings → PARTS → Pricing → "Matrices"), the Default column marks up every cost from $0.00 to $1,000.00 by Markup % 50, and the "PR-A2-01 Fleet" column by Markup % 20.
- Have a vendor created for this test, "PR-A2-01 Vendor", with no default tax.
- Have a customer created for this test, "PR-A2-01 Customer", with its work order tier set to "PR-A2-01 Fleet".
- Have a work order created for this test for "PR-A2-01 Customer" with part "PR-A2-01 Pad" (quantity 1, cost $60.00, price $72.00, which the tier gave it).
- Order "PR-A2-01 Pad" from "PR-A2-01 Vendor", nothing received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-A2-01 Pad".

**Steps and expected results**

1. In "Vendor Invoice #", type 240001.
   - "Vendor Invoice #" shows 240001.
2. In the Cost box of "PR-A2-01 Pad", replace $60.00 with 50.00.
   - The Cost box shows $50.00.
   - The notice "Updating the cost also updates the sell price." appears.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-A2-01 Customer".
   - "PR-A2-01 Pad" shows cost $50.00 and price $60.00 ($50.00 + 20%), not $75.00 from the Default column.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A part on a tier customer's part sale is priced by its tier at a new cost

Why: Question 44: the same rule on a part sale, which has its own tier.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Part sales → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a pricing tier created for this test, "PR-A2-02 Fleet". In the "General Matrix" (Settings → PARTS → Pricing → "Matrices"), the Default column marks up every cost from $0.00 to $1,000.00 by Markup % 50, and the "PR-A2-02 Fleet" column by Markup % 20.
- Have a vendor created for this test, "PR-A2-02 Vendor", with no default tax.
- Have a customer created for this test, "PR-A2-02 Customer", with its Part Sales tier set to "PR-A2-02 Fleet" and its work order tier left on Default.
- Have a part sale created for this test for "PR-A2-02 Customer" with part "PR-A2-02 Pad" (quantity 1, cost $60.00, price $72.00, which the tier gave it), authorized.
- Order "PR-A2-02 Pad" from "PR-A2-02 Vendor", nothing received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-A2-02 Pad".

**Steps and expected results**

1. In "Vendor Invoice #", type 240002.
   - "Vendor Invoice #" shows 240002.
2. In the Cost box of "PR-A2-02 Pad", replace $60.00 with 50.00.
   - The Cost box shows $50.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the part sale for "PR-A2-02 Customer".
   - "PR-A2-02 Pad" shows cost $50.00 and price $60.00 ($50.00 + 20%), not $75.00 from the Default column.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A part's first cost is priced by the customer's tier, not Default

Why: Question 44: a first cost on a tier customer's part.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'See Financial Data', 'Work orders → Create & Edit', 'Work order lines → Create & Edit' and 'Work orders → Order parts'.
- Work at one location where your role has these permissions.
- Have a pricing tier created for this test, "PR-A2-03 Fleet". In the "General Matrix" (Settings → PARTS → Pricing → "Matrices"), the Default column marks up every cost from $0.00 to $1,000.00 by Markup % 50, and the "PR-A2-03 Fleet" column by Markup % 20.
- Have a vendor created for this test, "PR-A2-03 Vendor", with no default tax.
- Have a customer created for this test, "PR-A2-03 Customer", with its work order tier set to "PR-A2-03 Fleet".
- Have a work order created for this test for "PR-A2-03 Customer" with part "PR-A2-03 Hose" (quantity 1, no cost, no price).
- Order "PR-A2-03 Hose" from "PR-A2-03 Vendor", nothing received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-A2-03 Hose".

**Steps and expected results**

1. In "Vendor Invoice #", type 240003.
   - "Vendor Invoice #" shows 240003.
2. In the Cost box of "PR-A2-03 Hose", type 40.00.
   - The Cost box shows $40.00.
3. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
4. Open the work order for "PR-A2-03 Customer".
   - "PR-A2-03 Hose" shows cost $40.00 and price $48.00 ($40.00 + 20%), not $60.00 from the Default column.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007353 · A number typed on the Requested tab is received on the part with that number

Why: Question 71: the sign is the Part Library page. The receipt is listed under the part with exactly the same number, periods included.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Part Library and Inventory → View' and 'See Financial Data'.
- Work at a location you can access.
- Have a vendor created for this test, "PR-S14-44 Vendor".
- Have an inventory part created for this test at this location, part number "PR-S14-44-332.34", description "PR-S14-44 Seal A", quantity on hand 2.
- Have an inventory part created for this test at this location, part number "PR-S14-44-33234", description "PR-S14-44 Seal B", quantity on hand 2.
- Have a work order created for this test for customer "PR-S14-44 Customer" with one line awaiting approval. The line holds a vendor part "PR-S14-44 Seal" (quantity 1, cost $10.00, no sell price, no part number, vendor "PR-S14-44 Vendor").
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.

**Steps and expected results**

1. Open "Tasks".
   - Tasks opens on the "Requested" tab.
2. Expand the group for "PR-S14-44 Customer".
   - The row "PR-S14-44 Seal" is listed with an empty part number.
3. Type "PR-S14-44-332.34" in the row's part number.
   - The field shows "PR-S14-44-332.34".
4. Type 25.00 in the row's Sell Price.
   - Sell Price shows $25.00.
5. Click the row's "Save".
   - The row saves and leaves the Requested tab.
6. Open the work order for "PR-S14-44 Customer".
   - The work order opens.
7. Approve the line.
   - The line shows as approved.
8. Order "PR-S14-44 Seal" from the work order.
   - The part shows as ordered.
9. Click "Receive" for "PR-S14-44 Seal".
   - Receive Parts opens with "PR-S14-44 Seal".
10. Type "PR-S14-44-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-S14-44-INV.
11. Click "Receive Parts (1)".
   - Receive Parts closes with no error message.
12. Open the Part Library page of "PR-S14-44-332.34".
   - The receipt on vendor invoice PR-S14-44-INV is listed.
13. Open the Part Library page of "PR-S14-44-33234".
   - The receipt on vendor invoice PR-S14-44-INV is not listed.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · QB Unexported shows QuickBooks' own message when there is no named reason

Why: Question 86: a failure without its own reason in the PRD shows QuickBooks' own message.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location.
- Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected). You can also sign in to that QuickBooks company.
- Have a vendor created for this test, "PR-A2-04 Vendor", already in QuickBooks from an earlier vendor invoice. In QuickBooks, make that vendor inactive.
- Have a placed inventory PO for "PR-A2-04 Vendor" with 1 of "PR-A2-04 Filter" at cost $20.00, nothing received.

**Steps and expected results**

1. Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-A2-04 Filter".
   - Receive Parts opens with "PR-A2-04 Filter".
2. Type "PR-A2-04-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-A2-04-INV.
3. Click "Receive Parts (1)".
   - "Receipt saved. The vendor invoice could not be sent to QuickBooks. See QB Unexported." shows.
4. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation.
   - The Vendor Invoices list opens.
5. Type "PR-A2-04-INV" in the search box.
   - The row shows the "QB Unexported" badge with a "Retry" button.
   - The reason under the badge is the message QuickBooks itself gave, about the inactive vendor. It is not empty and not a general text such as "Something went wrong".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006695 · Assignee menu lists Unassigned, staff who can order and current assignees

Why: PRD Validation question 14: the filter also lists anyone who is currently the assignee of a part on Tasks at that location.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.
- Have a user "PR-S1-127 Buyer" at this location whose role has 'Vendor and order management → Create & Edit'.
- Have a user "PR-S1-127 Viewer" at this location whose role has 'Vendor and order management → View' only and who has never worked on a part here.
- Have a work order created for this test for customer "PR-S1-127 Customer" with one line that is not approved, holding part "PR-S1-127 Hose" (quantity 1, no sell price), added by a user "PR-S1-127 Former". Then change that user's role to 'Vendor and order management → View' only.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
   - The Assignee chip sits right of Group By.
2. Click the "Assignee" chip.
   - "Unassigned" is first.
   - "PR-S1-127 Buyer" is listed, because that role can order.
   - "PR-S1-127 Former" is listed, because that user is the assignee of "PR-S1-127 Hose".
   - "PR-S1-127 Viewer" is not listed.
3. Tick "PR-S1-127 Former".
   - The group for "PR-S1-127 Customer" is listed.
4. Untick "PR-S1-127 Former".
   - The filter clears.
5. Tick "Unassigned".
   - "Unassigned" is ticked and the menu stays open.
6. Tick "PR-S1-127 Buyer".
   - Both are ticked and the menu stays open.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Without See Financial Data, a Requested row saves with no sell price

Why: PRD Validation question 15: staff without See Financial Data can save a Requested row with no sell price; the part stays Requested.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'Work order lines → Create & Edit'. The role does not have 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-A2-05 Vendor".
- Have a work order for customer "PR-A2-05 Customer" with one line that is not approved, holding part "PR-A2-05-ROTOR" (description "PR-A2-05 Rotor", quantity 1, vendor "PR-A2-05 Vendor", cost $50.00, no sell price). Set this up with another user who has 'See Financial Data'.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Type "PR-A2-05" in Search.
   - The group is listed.
3. Expand the work order group.
   - The rotor shows with no sell price amount.
4. Type 2 in the Qty of "PR-A2-05-ROTOR".
   - The cell shows 2 and "Unsaved" shows.
   - "Save" can be clicked; it does not ask for a Sell Price.
5. Click the row's "Save".
   - The row saves and "Unsaved" goes away.
6. Reload the page.
   - Tasks opens again on the "Requested" tab.
7. Type "PR-A2-05" in Search.
   - The group is still listed: the part stays Requested until someone enters a sell price.
8. Expand the work order group.
   - The rotor shows quantity 2.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Without See Financial Data, the bar's Save works with no sell price

Why: PRD Validation question 15, for the bar's Save.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'Work order lines → Create & Edit'. The role does not have 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-A2-06 Vendor".
- Have a work order for customer "PR-A2-06 Customer" with one line that is not approved, holding two parts from "PR-A2-06 Vendor": "PR-A2-06-ROTOR" and "PR-A2-06-PAD" (each quantity 1, cost $50.00, no sell price). Set this up with another user who has 'See Financial Data'.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Type "PR-A2-06" in Search.
   - The group is listed.
3. Expand the work order group.
   - Both parts show with no sell price amount.
4. Type 2 in the Qty of "PR-A2-06-ROTOR".
   - The cell shows 2 and "Unsaved" shows.
5. Type 3 in the Qty of "PR-A2-06-PAD".
   - The cell shows 3 and "Unsaved" shows.
6. Tick "PR-A2-06-ROTOR".
   - The row is ticked.
7. Tick "PR-A2-06-PAD".
   - Both rows are ticked, and "Save" in the bar can be clicked.
8. Click "Save" in the bar.
   - Both rows save: quantities 2 and 3 show and "Unsaved" goes away.
   - Both parts stay on the "Requested" tab.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · API: cancelled units show 0 still to come and keep the ordered quantity

Why: PRD Validation question 17: after a Cancel, the Open API shows 0 still to come for the cancelled units.

**Preconditions**

- Have your own Open API key for the test company: open "Settings" from the profile menu, click "Open API" in the left navigation and, on the "API Keys" tab, click "Create API Key".
- Have a placed inventory PO for "PR-A2-07 Vendor" with 4 of "PR-A2-07 Filter": 1 received, and the other 3 cancelled with "Cancel" on PO detail.

**Steps and expected results**

1. Read the PO with the Open API.
   - The filter line shows ordered 4 and received 1.
   - It shows 0 still to come, the same as PO detail.

AUTOMATION: HOLD - waiting for the Open API work (SV-14670), which comes after the feature is built

## New · A wrong carrier invoice amount is fixed with Edit Vendor Invoice

Why: PRD Validation question 37: a carrier invoice entered wrongly is fixed with Edit Vendor Invoice.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.
- Work at one location for the whole test.
- Have two vendors created for this test, "PR-A2-08 Vendor" and "PR-A2-08 Carrier".
- Have an inventory part created for this test, "PR-A2-08 Radiator", on a placed inventory purchase order to "PR-A2-08 Vendor" for quantity 2 at cost $200.00.
- Have a receipt of 1 radiator on vendor invoice "PR-A2-08-INV" with a carrier invoice "PR-A2-08-FRT" from "PR-A2-08 Carrier" for $30.00 recorded with "+ Record Carrier Invoice".
- The carrier invoice is unpaid and its month is open.

**Steps and expected results**

1. Open "Vendor Invoices".
   - The Vendor Invoices list opens.
2. Type "PR-A2-08-FRT" in the search box.
   - The carrier invoice "PR-A2-08-FRT" is listed for $30.00.
3. Click the "PR-A2-08-FRT" row's "⋮".
   - The menu lists "Edit Vendor Invoice" and does not list "Delete Vendor Invoice".
4. Click "Edit Vendor Invoice".
   - The carrier invoice opens as a form.
5. Change the freight amount from $30.00 to 35.00.
   - The amount shows $35.00.
6. Click "Save Vendor Invoice".
   - "Vendor Invoice PR-A2-08-FRT saved." shows.
   - The carrier invoice totals $35.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006817 · A reserved Draft left with no parts is removed

Why: Question 20: a reserved Draft left with no parts is removed; only the history or the Audit Log keeps it.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-S3-45 Vendor".
- Have a work order created for this test for customer "PR-S3-45 Customer", with one approved line and an existing PO (its part "PR-S3-45 Filter" ordered from "PR-S3-45 Vendor").
- Have a Draft PO saved for this test with no vendor and no lines (write down its number).

**Steps and expected results**

1. Open the Draft PO from "Purchase Orders".
   - The Draft PO opens
2. Click "Add Part".
   - The add-part row opens
3. In the Destination box, choose the work order created for this test.
   - The Destination box shows the work order
4. Type "PR-S3-45 Radiator" in the part number box.
   - The row shows "PR-S3-45 Radiator"
5. Type 1 in "Quantity".
   - Quantity reads 1
6. Save the new part.
   - "PR-S3-45 Radiator" is saved on the work order's PO
7. Open "Purchase Orders".
   - The Purchase Orders list opens.
8. Search for the Draft PO number you wrote down.
   - No PO with that number is listed.
9. Replace it with the work order's number.
   - The work order's one PO is listed.
10. Open that PO.
   - It lists "PR-S3-45 Filter" and "PR-S3-45 Radiator".
11. Open "Tasks".
   - The Tasks page opens.
12. Click the "Drafts" button, if it shows.
   - The Drafts window does not list the Draft PO number you wrote down. If there is no "Drafts" button, there are no drafts left, which is also right.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007651 · Receiving more than ordered keeps the ordered quantity on the PO

Why: Question 40: the ordered quantity stays at the original figure and the extra shows as received. The test said the opposite (the PO quantity goes up, as it does today), so it is no longer a before-and-after comparison.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-INV-87 Vendor".
- Have an inventory PO created for this test for "PR-INV-87 Vendor", with one placed line: "PR-INV-87 Filter" (part number PRINV87-FLT, quantity 2, cost $5.00), nothing received. Write down its PO number.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. On the PO's row, click "Receive".
   - Receive Parts opens.
4. Tick "PR-INV-87 Filter".
   - "PR-INV-87 Filter" is ticked.
5. Type "PR-INV-87-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-INV-87-1.
6. Type the current date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows the date.
7. Set "Qty Received" to 3.
   - The line shows "More than ordered: 2 ordered originally, 0 already received."
8. Click "Receive Parts (1)".
   - A question asks "Receive more than is on the order?"
9. Confirm receiving more than is on the order.
   - The receipt saves.
10. Type the PO number in the search box at the top of the page.
   - The PO shows in the results.
11. Click the PO in the search results.
   - PO detail shows "PR-INV-87 Filter" with Ordered 2, Received 3 and Outstanding 0.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007541 · With picking off an approved inventory part shows Received without Pick

Why: Question 108: with picking off, an approved stock part shows "Received", as today.

**Preconditions**

- Sign in as a user whose role has 'Work orders → Create & Edit' and 'Work order lines → Create & Edit'.
- Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is off.
- Have an inventory part created for this test, "PR-INV-5 Wiper" (part number PRINV5-WP), with Total Qty 5.
- Have a work order created for this test for the customer "PR-INV-5 Customer", with one estimate line, not yet approved, holding "PR-INV-5 Wiper" from inventory, quantity 1.

**Steps and expected results**

1. Open the work order.
   - The work order opens and the line shows as not approved.
2. Approve the line.
   - The line shows as approved.
   - "PR-INV-5 Wiper" shows "Received", has no "Pick" button and does not show "In Stock".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · New PO adds a part to a job for staff who cannot edit work order lines

Why: PRD Validation page, New PO question (card 29): Work orders › Order parts and Vendor and order management › Create & Edit are enough to put a part on a work order from New PO; editing work order lines is not needed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View' and 'Work orders → Order parts'. The role does not have 'Work order lines → Create & Edit'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-A2-12 Vendor".
- Have a work order created for this test for customer "PR-A2-12 Customer", with one approved line "PR-A2-12 Line A" and no PO yet.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens
2. Click "New PO".
   - The "New Purchase Order" window opens
3. Choose "PR-A2-12 Vendor" in the Vendor box.
   - The Vendor box shows "PR-A2-12 Vendor"
4. In the first part line, type "PR-A2-12 Hose" in the part number box.
   - The part line shows "PR-A2-12 Hose"
5. Type 1 in "Quantity".
   - The part line shows "PR-A2-12 Hose" with Quantity 1
6. In the Destination box, choose the work order created for this test.
   - The Destination box shows the work order
7. Click "Add".
   - The "PR-A2-12 Hose" line, quantity 1, moves into the parts table with the work order as its Destination.
8. Click "Save & Close".
   - No "Which line is this part for?" dialog opens
   - The message "Saved PO [number] as ordered with PR-A2-12 Vendor." shows straight away
9. Open the work order.
   - The work order opens.
10. Click the "Parts" tab.
   - "PR-A2-12 Hose" is listed under "PR-A2-12 Line A" with the status "Awaiting"

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · On a Fixed Line Total line, a Requested part needs no typed sell price

Why: PRD Validation page, Fixed Line Total question (card 72): the part's share of the fixed amount is its sell price, the box is read-only, and the part is Quoted once it has a description and a quantity.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-A2-10 Vendor".
- Have a work order for customer "PR-A2-10 Customer" with one line that is not approved, set to Fixed Line Total $150.00, with no labor and one part, "PR-A2-10-ROTOR" (no description, quantity 1, vendor "PR-A2-10 Vendor", cost $50.00).
- Open the work order and note the sell price it shows for "PR-A2-10-ROTOR".
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Type "PR-A2-10" in Search.
   - The group is listed.
3. Expand the work order group.
   - "PR-A2-10-ROTOR" shows the sell price you noted on the work order.
4. Click the Sell Price of "PR-A2-10-ROTOR".
   - Nothing opens to type in: the sell price is read-only.
5. Click the Description cell.
   - The cell opens for typing.
6. Type "PR-A2-10 Rotor".
   - The Description shows the text.
7. Click the row's "Save".
   - The row saves without asking for a sell price and leaves the Requested tab.
8. Open the work order.
   - "PR-A2-10-ROTOR" shows "Quoted", and the line still totals $150.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007282 · A held closed-month correction is dated in the first open month

Why: PRD Validation page, closed-month question (card 78): a held correction to a vendor invoice in a closed month is dated in the first open month, not on the day of the edit.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.
- Run this test around midday in the location's time zone, so no date rolls over during the test; every date in this test is in the location's time zone.
- Work at one location for the whole test.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-S13-109 Vendor".
- Have vendor invoice "PR-S13-109-INV" from "PR-S13-109 Vendor" for 1 part at $100.00, posted, paid in full and dated two months ago.
- Make sure that in Accounting Hub the month two months ago is closed, and last month and this month are open (for example, on December 3: October closed, November and December open).

**Steps and expected results**

1. Open vendor invoice "PR-S13-109-INV".
   - The vendor invoice page for "PR-S13-109-INV" opens.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change the cost to 90.00.
   - "PR-S13-109-INV-C1" is suggested.
4. Click "Save Correction".
   - "Correction PR-S13-109-INV-C1 saved." shows.
5. Open credit "PR-S13-109-INV-C1" from the original invoice page.
   - The credit's date is in last month, the first open month. It is not today's date and not in the invoice's own month.
6. Start a new vendor payment for "PR-S13-109 Vendor".
   - Credit "PR-S13-109-INV-C1" cannot be applied while held, and "PR-S13-109-INV" still reads Paid.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A correction held for another reason is dated on the day of the edit

Why: PRD Validation page, closed-month question (card 78): the day of the edit stays for every other hold. This keeps the check the changed test above used to make.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at both locations.
- Run this test around midday in the first location's time zone, so no date rolls over during the test.
- Use two locations that share the same company books, called the first location and the second location below.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-A2-11 Vendor" with no tax rate.
- At the first location, have vendor invoice "PR-A2-11-123" from "PR-A2-11 Vendor" for a radiator at $300.00 plus freight $40.00, total $340.00, dated 5 days ago, paid in full with a vendor payment of $340.00.
- At the second location, have vendor invoice "PR-A2-11-123" from "PR-A2-11 Vendor" for $160.00, confirmed as a location share with printed total $500.00.

**Steps and expected results**

1. Open vendor invoice "PR-A2-11-123" at the first location.
   - The vendor invoice page for "PR-A2-11-123" opens.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change the radiator cost to 350.00.
   - An "Additional Invoice Number" field appears with "PR-A2-11-123-A1".
4. Click "Save Correction".
   - "Correction PR-A2-11-123-A1 saved." shows.
5. Go to "Vendor Invoices" at the first location.
   - The Vendor Invoices list opens.
6. Search "PR-A2-11-123".
   - The original "PR-A2-11-123" row still reads Paid, $340.00.
   - A row "PR-A2-11-123-A1" for $50.00 ($350.00 − $300.00) shows the "Needs Export Review" badge with "Over the printed total" ($340.00 + $50.00 + $160.00 = $550.00).
7. Open "PR-A2-11-123-A1".
   - Its invoice date is today's date in the first location's time zone, not the original's date of 5 days ago.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006584 · An ordered part stays on Receive when its line needs approval again

Why: Question 1: the line menu's "Authorization required" takes the approval back; the ordered part stays on Receive and shows Awaiting with Receive on the work order.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit', 'Full View' (under Work order lines) and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-S1-16 Vendor".
- Have a work order for customer "PR-S1-16 Customer" with one approved line holding part "PR-S1-16-HOSE" (quantity 2, vendor "PR-S1-16 Vendor", cost $25.00, sell price $40.00), ordered with its "Order" button and not received.
- Open that work order.

**Steps and expected results**

1. Click the "⋮" on the approved line.
   - The line's menu opens and lists "Authorization required".
2. Click "Authorization required".
   - The line shows that it needs approval again. No message blocks the change, because nothing has been received.
3. Click the "Parts" tab.
   - "PR-S1-16-HOSE" still shows "Awaiting" with "Receive".
4. Click "Parts" in the top menu.
   - The Parts page opens.
5. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
6. Click the "Receive" tab.
   - The Receive tab opens.
7. Type "PR-S1-16" in Search.
   - The work order group for "PR-S1-16 Customer" is listed.
8. Expand the work order group.
   - "PR-S1-16-HOSE" is listed with quantity 2.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006663 · A Tasks row is locked while its save is still running

Why: Question 5: the row is locked until the save finishes.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-S1-95 Vendor".
- Have a work order for customer "PR-S1-95 Customer" with one approved line holding part "PR-S1-95-HOSE" (description "PR-S1-95 Hose", quantity 2, vendor "PR-S1-95 Vendor", cost $25.00, sell price $40.00), not ordered.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The tab opens.
3. Type "PR-S1-95" in Search.
   - The group is listed.
4. Expand the work order group.
   - The hose shows.
5. Type 26.00 in the Cost cell of "PR-S1-95-HOSE".
   - "Unsaved" shows.
6. Click "Save" on the row.
   - The save starts.
7. Before the save finishes, click in the Qty cell of "PR-S1-95-HOSE" and type 3.
   - The row is locked: nothing can be typed and Qty stays 2.
8. Wait until the save finishes.
   - The row shows the saved cost $26.00 and Qty 2, and "Unsaved" is gone.
9. Type 3 in the Qty cell of "PR-S1-95-HOSE".
   - Qty shows 3 and "Unsaved" shows: the row can be edited again.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006723 · The Tasks table is locked while Order is still saving

Why: Question 5: the table is locked until the order finishes.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-S2-11 Vendor".
- Have a work order for customer "PR-S2-11 Customer" with two approved lines holding parts "PR-S2-11-HOSE" and "PR-S2-11-BELT" (vendor "PR-S2-11 Vendor", quantity 1, cost $10.00, sell price $20.00), not ordered.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens.
3. Type "PR-S2-11" in Search.
   - The work order group is listed.
4. Expand the work order group.
   - The group's parts show.
5. Tick "PR-S2-11-HOSE".
   - The bar shows.
6. Click "Order" on the bar.
   - The order starts.
7. Before the order finishes, tick "PR-S2-11-BELT".
   - The table is locked: "PR-S2-11-BELT" does not get ticked.
8. Wait until the order finishes.
   - "PR-S2-11-HOSE" is no longer on the Auth To Order tab. "PR-S2-11-BELT" is still listed: only the hose was ordered.
9. Tick "PR-S2-11-BELT".
   - "PR-S2-11-BELT" is ticked: the table works again.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006673 · Reloading warns first, and leaving drops the unsaved edit

Why: Question 6: the browser's own leave warning shows; leaving drops the unsaved edit.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-S1-105 Vendor".
- Have a work order for customer "PR-S1-105 Customer" with one approved line holding part "PR-S1-105-HOSE" (description "PR-S1-105 Hose", quantity 2, vendor "PR-S1-105 Vendor", cost $25.00, sell price $40.00), not ordered.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
2. Click the "Auth To Order" tab.
   - The tab opens.
3. Type "PR-S1-105" in Search.
   - The group is listed.
4. Expand the work order group.
   - The hose shows $25.00.
5. Type 26.00 in the Cost cell of "PR-S1-105-HOSE".
   - "Unsaved" shows.
6. Reload the browser page.
   - The browser's own warning asks whether to leave or reload the page.
7. Choose to stay on the page (the button that cancels the reload).
   - The page stays open with $26.00 and "Unsaved" still showing.
8. Reload the browser page again.
   - The browser's own warning shows again.
9. Choose to leave or reload.
   - The page reloads.
10. Click the "Auth To Order" tab.
   - The tab opens.
11. Type "PR-S1-105" in Search.
   - The group is listed.
12. Expand the work order group.
   - The hose shows the saved $25.00. The unsaved $26.00 is gone.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006699 · A part only a technician requested shows under Unassigned

Why: Question 9: a technician is someone whose role has Tech View; both ways of asking for a part on the work order count as a technician's request.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'Work orders → View'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-S1-131 Vendor".
- Have a work order for customer "PR-S1-131 Customer" with one line that is not approved, that a technician can open.
- Have a technician user, "PR-S1-131 Tech", whose role has 'Tech View' (under Work order lines), signed in through a private browser window. As this technician, open the work order, click the line's "⋮", click "Request part" and send a New Part Request for part "PR-S1-131-LAMP", quantity 1. Then use "+ Add Part" under the line's parts to add part "PR-S1-131-BULB", quantity 1. Nobody else has changed these two parts.

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Assignee" chip.
   - The menu opens and lists "Unassigned".
3. Tick "Unassigned".
   - The chip reads "Assignee: Unassigned".
4. Type "PR-S1-131" in Search.
   - The work order group for "PR-S1-131 Customer" is listed.
5. Expand the work order group.
   - Both "PR-S1-131-LAMP" and "PR-S1-131-BULB" are listed: a technician's request does not make an assignee.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Staff who add a part on the work order become its assignee

Why: Question 9: when staff with Full View add a part, they become its assignee. No test covered this.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work order lines → Create & Edit' and 'Full View'. Full View sits under Work order lines. Note your own name.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order created for this test for customer "PR-A2-13 Customer" with one line that is not approved and no parts. Open it.

**Steps and expected results**

1. Click "+ Add Part" under the line.
   - A new part row opens.
2. Type "PR-A2-13-LAMP" as the part number.
   - The part number shows.
3. Type 1 as the quantity.
   - The quantity shows 1.
4. Save the part.
   - "PR-A2-13-LAMP" is listed on the line.
5. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
6. Click the "Assignee" chip.
   - The menu opens.
7. Tick your own name.
   - The chip shows your name.
8. Type "PR-A2-13" in Search.
   - The work order group is listed: you are the assignee.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006769 · A part already ordered is not offered again in Add Part on a PO

Why: Question 17: a part already placed or received isn't offered; staff can still add a new part line if the job needs more.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a vendor named "PR-S2-57 Vendor".
- Have a work order for customer "PR-S2-57 Customer" with one approved line, "PR-S2-57 Line", holding two parts from "PR-S2-57 Vendor": "PR-S2-57-HOSE" (quantity 1), ordered on its placed PO and not received, and "PR-S2-57-CAP" (quantity 1), ordered and already received.
- Start on the detail page of the work order's PO.

**Steps and expected results**

1. Click "Add Part".
   - The add-part row opens.
2. In "Destination", choose the work order of "PR-S2-57 Customer".
   - "Destination" shows the work order.
3. Click in the part number box and look through the parts it offers.
   - The job's "PR-S2-57-HOSE" and "PR-S2-57-CAP" are not offered as parts still to order, so they can't be bought twice.
4. Type "PR-S2-57-CLAMP" as a new part number.
   - The row shows "PR-S2-57-CLAMP".
5. Type 1 in "Quantity".
   - Quantity shows 1.
6. Save the new part.
   - "PR-S2-57-CLAMP" is added to the PO.
   - "PR-S2-57-HOSE" is still on the PO once, quantity 1.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006915 · A part already credited to the customer is not offered for credit again

Why: Question 23: the credit isn't offered for a part the customer was already credited for.

**Preconditions**

- Sign in as a user whose role has 'Work orders → View', 'Work orders → Order parts', 'Vendor and order management → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-S5-62 Vendor".
- Have a paid work order created for this test for customer "PR-S5-62 Customer" with two received parts from "PR-S5-62 Vendor": "PR-S5-62 Filter" (quantity 1) and "PR-S5-62 Belt" (quantity 1). The filter was credited to the customer with "Issue Credit", then ordered again and received. The belt was never credited.
- Open the work order.

**Steps and expected results**

1. Click the "Finance" tab.
   - The Finance tab opens with the paid invoice.
2. Click the "⋮" on the invoice.
   - The menu opens and lists "Issue Credit".
3. Click "Issue Credit".
   - The list of parts to return opens.
   - "PR-S5-62 Belt" is offered.
   - "PR-S5-62 Filter" is not offered, although it was received again.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006835 · A user who cannot order sees a Draft line read-only in Receive Parts

Why: Question 24: a Draft line is read-only and isn't saved for a user who can receive but not order.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', and does not have 'Work orders → Order parts'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-S4-11 Vendor".
- Have a work order created for this test for customer "PR-S4-11 Customer" whose PO has two lines from "PR-S4-11 Vendor": "PR-S4-11 Belt" (quantity 1), ordered and not received, and "PR-S4-11 Hose" (quantity 2), a Draft line that is not ordered yet.
- Start on the work order's PO detail page.

**Steps and expected results**

1. Click "Receive".
   - Receive Parts opens with "PR-S4-11 Belt" and "PR-S4-11 Hose".
2. Try to change "Qty Received" on the "PR-S4-11 Hose" line.
   - The "PR-S4-11 Hose" line is read-only: nothing can be typed.
3. Type "PR-S4-11-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-S4-11-INV".
4. Type 1 in "Qty Received" of "PR-S4-11 Belt".
   - "Qty Received" shows 1.
5. Click "Receive Parts (1)".
   - The receipt saves and PO detail shows "PR-S4-11 Belt" as received.
   - "PR-S4-11 Hose" is still a Draft line with nothing received.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006824 · Closing New PO during the save still saves the PO

Why: Question 29 (i): the save completes and its message shows on the page underneath.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-S3-52 Vendor".

**Steps and expected results**

1. Open "Purchase Orders".
   - The Purchase Orders list opens
2. Click "New PO".
   - The "New Purchase Order" window opens
3. Choose "PR-S3-52 Vendor" in the Vendor box.
   - The Vendor box shows "PR-S3-52 Vendor"
4. In the first part line, type "PR-S3-52 Hose" in the part number box.
   - The line shows "PR-S3-52 Hose"
5. Type 1 in "Quantity".
   - Quantity reads 1
6. Click "Add".
   - The "PR-S3-52 Hose" line, quantity 1, moves into the parts table below the line fields.
7. Click "Save & Close".
   - The save starts
8. At once, close the window.
   - The window closes. The message "Saved PO [number] as ordered with PR-S3-52 Vendor." then shows on the Purchase Orders page.
9. Search the Purchase Orders list for "PR-S3-52 Vendor".
   - Exactly one PO is listed for "PR-S3-52 Vendor".
10. Open that PO.
   - It holds "PR-S3-52 Hose", quantity 1, and shows as ordered.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006853 · Order Details Complete waits for the part to save, then clears the flag

Why: Question 29 (ii): the action waits for the save, then clears the flag.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-S4-29 Vendor".
- Have a reserved PO created for this test with vendor "PR-S4-29 Vendor" and no lines, marked ordered with "Order" after a phone order phoned in at 09:00, so it shows "Parts Missing".
- Start on "Tasks".

**Steps and expected results**

1. Click the "Drafts" button.
   - The Drafts window lists the PO
2. Click "Open PO" on the PO's row.
   - The Add Part window opens
3. Type "PR-S4-29 Radiator" in the part number box of a new row.
   - The row shows "PR-S4-29 Radiator"
4. Type 1 in "Quantity".
   - The new row shows "PR-S4-29 Radiator"
5. Save the part.
   - The save starts
6. While it is still saving, click "Order Details Complete".
   - The action waits until the part is saved. No error shows.
   - Then the "Parts Missing" flag is gone.
7. Open the PO from "Purchase Orders".
   - The PO holds "PR-S4-29 Radiator", quantity 1.
   - "Parts Missing" does not show on it.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006871 · Cancelling more than is still to come is refused after a teammate receives

Why: Question 29 (iii): the refused cancel also shows the new balance in the dialog.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-S5-18 Vendor".
- Have an inventory PO created for this test with vendor "PR-S5-18 Vendor" and one line "PR-S5-18 Filter" (quantity 10, cost $5.00), with 6 received on vendor invoice "PR-S5-18 INV" and 4 still to come.
- Have a second user "PR-S5-18 Teammate" with the same permissions, signed in in a second browser, with "Receive Parts" open on this PO, "PR-S5-18 INV2" typed as the vendor invoice number and 2 typed in "Qty Received", not saved yet.
- In the first browser, start on the PO's detail page.

**Steps and expected results**

1. In the first browser, click "Cancel" on the "PR-S5-18 Filter" line.
   - A confirmation titled "Cancel the 4 PR-S5-18 Filter not yet received?" opens.
2. In the second browser, click "Receive Parts (1)".
   - The receipt saves: 8 received (6 + 2), 2 still to come.
3. In the first browser, click "Cancel" in the confirmation.
   - "The change could not be saved. Your entries are kept." shows with a "Try Again" button.
   - The dialog now shows the new balance: 2 still to come. Nothing says the parts were cancelled.
4. In the first browser, reload the page.
   - The line shows 8 received and 2 still to come (10 − 8); none is cancelled.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006965 · A five decimal cost shows in full on the saved vendor invoice

Why: Question 34: the vendor invoice page and Edit Vendor Invoice both show the unit cost to five decimals; a sixth can't be typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Part Library and Inventory → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-S6-49 Napa".
- Have an inventory PO for "PR-S6-49 Napa" holding "PR-S6-49 Washer" (quantity 7, cost $1.00), placed and not received.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Open the PO.
   - PO detail opens.
4. Click "Receive".
   - The receive window opens.
5. Change the cost of "PR-S6-49 Washer" to 1.23456.
   - The cost reads $1.23456.
6. Type a 7 after the 6 in the cost box.
   - The cost still reads $1.23456: a sixth decimal can't be typed.
7. Type "PR-S6-49-22" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-S6-49-22".
8. Click "Receive Parts (1)".
   - The receipt is saved.
9. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
10. Open vendor invoice "PR-S6-49-22".
   - The line shows unit cost $1.23456 and line total $8.64 (7 × $1.23456, rounded to the cent).
11. Click "Edit Vendor Invoice".
   - The cost box of "PR-S6-49 Washer" shows 1.23456.
12. Type a 7 after the 6 in the cost box.
   - The cost box still shows 1.23456.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006975 · Switching location in another tab stops the receipt from saving

Why: Question 37: switching location in another tab triggers the message; staff close the window and start again.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Part Library and Inventory → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work with access to two locations, "PR-S6-59 Location A" and "PR-S6-59 Location B".
- Have a vendor created for this test, "PR-S6-59 Napa".
- Have a work order at "PR-S6-59 Location A" with part "PR-S6-59 Filter" (quantity 1, cost $10.00, vendor "PR-S6-59 Napa"), ordered and not received.

**Steps and expected results**

1. Open "Tasks" at "PR-S6-59 Location A" in a browser tab.
   - Tasks opens.
2. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
3. Open the group that holds this test's part, with the group's arrow.
   - "PR-S6-59 Filter" is listed.
4. Tick "PR-S6-59 Filter".
   - "PR-S6-59 Filter" is ticked.
5. Click "Receive".
   - The "Receive Parts" window opens.
6. In a second browser tab, switch the location to "PR-S6-59 Location B".
   - The second tab works at "PR-S6-59 Location B".
7. Back in the first tab, type "PR-S6-59-02" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-S6-59-02".
8. Click "Receive Parts (1)".
   - The window reads "This receipt no longer matches the vendor or location you started from."
   - Nothing is saved.
9. Click "Cancel".
   - A question asks "Discard entered details?".
10. Confirm that you want to discard.
   - The window closes.
11. Switch the location back to "PR-S6-59 Location A".
   - The app works at "PR-S6-59 Location A".
12. Open "Tasks".
   - Tasks opens.
13. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
14. Open the group that holds this test's part, with the group's arrow.
   - "PR-S6-59 Filter" is still listed with 1 to receive.
15. Click "Receive" on the "PR-S6-59 Filter" row.
   - Receive Parts opens with "Vendor Invoice #" empty.
16. Type "PR-S6-59-02" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-S6-59-02".
17. Click "Receive Parts (1)".
   - The receipt saves at "PR-S6-59 Location A" and the filter leaves the "Receive" tab.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A vendor changed by another user stops an open receipt from saving

Why: Question 37: the second thing that triggers this message. No test covered it.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have two vendors created for this test, "PR-A2-14 Napa" and "PR-A2-14 Valley".
- Have a work order for customer "PR-A2-14 Customer" with part "PR-A2-14 Filter" (quantity 1, cost $10.00, vendor "PR-A2-14 Napa"), ordered and not received.
- Have a second user with the same role signed in through a private browser window, on the detail page of that work order's PO.
- As the first user, open Receive Parts from Parts → Purchase Orders → "Receive" on the row of that PO.

**Steps and expected results**

1. As the second user, change the vendor of "PR-A2-14 Filter" to "PR-A2-14 Valley" on PO detail and save the row.
   - PO detail shows "PR-A2-14 Filter" under "PR-A2-14 Valley".
2. As the first user, type "PR-A2-14-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-A2-14-INV".
3. As the first user, click "Receive Parts (1)".
   - The window reads "This receipt no longer matches the vendor or location you started from."
   - Nothing is saved.
4. Click "Cancel".
   - A question asks "Discard entered details?".
5. Confirm that you want to discard.
   - The window closes.
6. Click "Receive" on the PO again.
   - Receive Parts opens with Vendor "PR-A2-14 Valley" and "PR-A2-14 Filter" still to receive.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006978 · X and Cancel are off while Receive Parts is saving

Why: Question 38: X and Cancel are off until the save finishes.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Part Library and Inventory → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-S6-62 Napa".
- Have a work order created for this test with part "PR-S6-62 Filter" (quantity 1, cost $10.00, vendor "PR-S6-62 Napa"), ordered and not received.

**Steps and expected results**

1. Open "Tasks".
   - Tasks opens.
2. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
3. Open the group that holds this test's part, with the group's arrow.
   - "PR-S6-62 Filter" is listed.
4. Tick "PR-S6-62 Filter".
   - "PR-S6-62 Filter" is ticked.
5. Click "Receive".
   - The "Receive Parts" window opens.
6. Type "PR-S6-62-16" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-S6-62-16".
7. Click "Receive Parts (1)".
   - The save starts.
8. Before the save finishes, click "X".
   - "X" and "Cancel" are off, so nothing happens and the window stays until the save finishes.
9. Wait until the window closes by itself.
   - The receipt is saved and "PR-S6-62 Filter" leaves the "Receive" tab.
10. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
11. Type "PR-S6-62-16" in the search box.
   - Exactly one vendor invoice is listed, holding 1 "PR-S6-62 Filter".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Try Again is off while a retry is running

Why: Question 38: Try Again is off while a retry runs, so the same units can't be received twice. No test clicked it twice.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-A2-15 Napa", with tax rate 0%.
- Have an inventory PO for "PR-A2-15 Napa" holding "PR-A2-15 Filter" (quantity 3, cost $10.00), placed and not received.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of that PO.

**Steps and expected results**

1. Type "PR-A2-15-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-A2-15-INV".
2. Change "Qty Received" to 2.
   - "Qty Received" shows 2.
3. Turn off the computer's Wi-Fi or unplug its network cable.
   - The computer has no network connection.
4. Click "Receive Parts (1)".
   - "The receipt could not be saved. Your entries are kept." shows with a "Try Again" button.
5. Turn the Wi-Fi back on or plug the network cable back in.
   - The computer is connected again.
6. Double-click "Try Again".
   - The first click starts the retry and "Try Again" is off while it runs. The receipt is saved.
7. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
8. Type "PR-A2-15-INV" in the search box.
   - Exactly one vendor invoice is listed, holding 2 "PR-A2-15 Filter", total $20.00 (2 × $10.00).

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007191 · Changing a saved vendor invoice number to an existing one is refused

Why: Question 60: the words of the message.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-S13-18 Vendor".
- Have two unpaid vendor invoices saved from "PR-S13-18 Vendor": "PR-S13-18-A" for $100.00 and "PR-S13-18-B" for $50.00.

**Steps and expected results**

1. Open vendor invoice "PR-S13-18-B" from "Vendor Invoices".
   - The vendor invoice page opens.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change the invoice number to "PR-S13-18-A".
   - The number field shows "PR-S13-18-A".
4. Click "Save Vendor Invoice".
   - The message "Invoice number PR-S13-18-A is already recorded for PR-S13-18 Vendor. Enter a different number." shows and nothing is saved.
5. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
6. Search "PR-S13-18-".
   - Two rows show: "PR-S13-18-A" at $100.00 and "PR-S13-18-B" at $50.00. They were not merged.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Changing the vendor to one that already has the number is refused

Why: Question 60: changing the vendor is blocked in the same way. No test covered the vendor.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.
- Work at one location for the whole test.
- Have two vendors created for this test, "PR-A2-16 Napa" and "PR-A2-16 Valley", with no tax rate.
- Have two unpaid vendor invoices with the same number "PR-A2-16-INV": one from "PR-A2-16 Napa" for $100.00 and one from "PR-A2-16 Valley" for $50.00.

**Steps and expected results**

1. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
2. Type "PR-A2-16-INV" in the search box.
   - Two rows show, one for each vendor.
3. Open the vendor invoice from "PR-A2-16 Valley".
   - The vendor invoice page opens.
4. Click "Edit Vendor Invoice".
   - The page turns into the form.
5. Change the vendor to "PR-A2-16 Napa".
   - The vendor shows "PR-A2-16 Napa".
6. Click "Save Vendor Invoice".
   - The message "Invoice number PR-A2-16-INV is already recorded for PR-A2-16 Napa. Enter a different number." shows and nothing is saved.
7. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
8. Type "PR-A2-16-INV" in the search box.
   - Two rows still show: "PR-A2-16 Napa" at $100.00 and "PR-A2-16 Valley" at $50.00. They were not merged.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007312 · Edit a work-order part number on PO detail before receiving

Why: Question 68: staff edit in place on the row and save with the row's Save button.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at a location you can access.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-S14-03 Vendor".
- Have a work order created for this test with one approved line holding vendor part "PR-S14-03-OLD" (description "PR-S14-03 Brake Pad"), quantity 2, cost $40.00, ordered from "PR-S14-03 Vendor" with the part's "Order" button on the work order, nothing received.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The PO for "PR-S14-03 Vendor" is listed.
2. Open that PO.
   - PO detail shows the line with part number "PR-S14-03-OLD".
3. Click the line's part number.
   - The part number becomes an editable field with its text selected.
4. Type "PR-S14-03-NEW".
   - The field shows "PR-S14-03-NEW".
5. Click "Save" on the line's row.
   - The line shows part number "PR-S14-03-NEW".
6. Open the work order from the line's work-order number.
   - The work order's part line shows part number "PR-S14-03-NEW".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007321 · Pick a different part for an inventory line on PO detail

Why: Question 68: staff edit in place on the row and save with the row's Save button.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at a location you can access.
- Have a vendor created for this test, "PR-S14-12 Vendor".
- Have an inventory part created for this test at this location, part number "PR-S14-12-A", description "PR-S14-12 Air Filter", quantity on hand 0.
- Have an inventory part created for this test at this location, part number "PR-S14-12-B", description "PR-S14-12 Cabin Filter", quantity on hand 0.
- Have an inventory PO created for this test for "PR-S14-12 Vendor" with one line for "PR-S14-12-A", quantity 2, cost $12.00, ordered on PO detail, nothing received.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The inventory PO for "PR-S14-12 Vendor" is listed.
2. Open that PO.
   - PO detail shows the line "PR-S14-12-A".
3. Click the line's Part Number cell.
   - A way to pick a different inventory part opens in the cell.
4. Pick "PR-S14-12-B".
   - The cell shows "PR-S14-12-B".
5. Click "Save" on the line's row.
   - The line shows "PR-S14-12-B", "PR-S14-12 Cabin Filter", quantity 2.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007364 · PO history shows who changed a quantity, with old and new values

Why: Question 68: staff edit in place on the row and save with the row's Save button.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at a location you can access.
- Have a vendor created for this test, "PR-S15-08 Vendor".
- Have an inventory PO created for this test for "PR-S15-08 Vendor" with one line "PR-S15-08-A", quantity 2, cost $10.00, ordered on PO detail, nothing received.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The PO is listed.
2. Open the PO.
   - PO detail shows "PR-S15-08-A", quantity 2.
3. Change the line's quantity to 3.
   - The quantity field shows 3.
4. Click "Save" on the line's row.
   - The line shows quantity 3.
5. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The list opens.
6. Click "⋮" on that PO's row.
   - The row menu opens with "History".
7. Click "History".
   - The history page opens with "Purchase Orders › History" at the top.
   - It names you with date and time, old quantity 2 and new quantity 3.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007340 · A number used by a part you cannot see is refused without naming the part

Why: Question 69: the message still shows, with no tooltip naming the part.

**Preconditions**

- Sign in as a user whose role has 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' and 'See Financial Data', and who has access to one location only.
- Have an inventory part created for this test at that location, part number "PR-S14-31-OF51", description "PR-S14-31 Oil Filter", quantity on hand 5.
- Have another user create an inventory part at a second location that you have no access to: part number "PR-S14-31-BP300", description "PR-S14-31 Brake Pads". Check that searching "PR-S14-31-BP300" in your own Inventory and Part Library lists nothing.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
3. Search "PR-S14-31-OF51".
   - The part is listed.
4. Click the blue part number on the row.
   - The "Part Numbers" dialog opens.
5. Type "PR-S14-31-BP300" in "Alternate or superseded part number".
   - The field shows "PR-S14-31-BP300".
6. Click "Add Number".
   - "This part number already exists." shows. The link is not saved.
7. Hover over the message.
   - No tooltip shows, and nothing names "PR-S14-31 Brake Pads" or its location.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007362 · Receipts and vendor invoices are reached from the PO, not from the list

Why: Question 72: the list keeps today's columns; the receipt and vendor invoice are reached from the PO.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at a location you can access.
- Have a vendor created for this test, "PR-S15-06 Vendor".
- Have an inventory PO created for this test for "PR-S15-06 Vendor" with one line "PR-S15-06-A", quantity 3, cost $4.00, ordered, and 1 of the 3 received on vendor invoice "PR-S15-06-INV".

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The PO's row is listed. The list has no column for receipts or vendor invoices.
2. Open the PO of "PR-S15-06 Vendor".
   - PO detail opens and shows 1 of 3 "PR-S15-06-A" received, with vendor invoice "PR-S15-06-INV".
3. Go back to the Purchase Orders list.
   - The Purchase Orders list opens.
4. Click "⋮" on that PO's row.
   - The menu opens with "History".
5. Click "History".
   - The history page opens and lists the receipt of 1 "PR-S15-06-A" with vendor invoice "PR-S15-06-INV".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007386 · Work order Audit Log records a PO number being assigned

Why: Question 76: PO number assignment is recorded when the part is first put on a PO.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at a location you can access.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-S15-30 Vendor".
- Have a work order created for this test with one approved line holding vendor part "PR-S15-30-BP" (description "PR-S15-30 Brake Pad"), quantity 1, cost $40.00, vendor "PR-S15-30 Vendor", not ordered.

**Steps and expected results**

1. Open the work order.
   - "PR-S15-30-BP" shows its "Order" button.
2. Click "Order" on "PR-S15-30-BP".
   - The part shows Awaiting with its PO number.
3. Click "⋮" on the work order.
   - The menu opens with "Audit Log".
4. Click "Audit Log".
   - The work order's Audit Log opens.
   - An entry for the PO number assignment shows for "PR-S15-30-BP", with your name, the date and time, no PO number before and the PO number after.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007495 · A receipt whose vendor invoice is held says accounting needs attention

Why: Question 82: the message shows after every receipt whose vendor invoice is held.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location.
- Work at a location whose books are in Accounting Hub (not QuickBooks).
- Have a placed inventory PO for vendor "PR-S18-3 Vendor" with 1 "PR-S18-3 Hose" with no cost, nothing received.

**Steps and expected results**

1. Choose "Receive" on the PO for "PR-S18-3 Vendor".
   - The receive screen opens.
2. Type "PRS18-3-88603" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PRS18-3-88603".
3. Type 1 in "Qty Received".
   - "Qty Received" reads 1.
4. Leave the cost blank and click "Receive Parts (1)".
   - "Receipt saved. Accounting completion still needs attention." shows.
5. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
6. Type "PRS18-3-88603" in the search box.
   - The vendor invoice is listed as held, with the reason "Line cost missing".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007660 · A failed send to Accounting Hub keeps the receipt and can be sent again

Why: Question 87: the receipt stays saved, the vendor invoice shows that the send failed, and it can be sent again from there. Question 82 adds the message after the receipt.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Make sure this location is connected to Accounting Hub, and that Accounting Hub cannot be reached for this test: its connection has been made to fail on the Accounting Hub side (a developer can do this on staging).
- Have an inventory PO created for this test for "PR-INV-80 Vendor", with one placed line: "PR-INV-80 Filter" (part number PRINV80-FLT, quantity 1, cost $8.00).

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. On the PO's row, click "Receive".
   - Receive Parts opens.
4. Tick "PR-INV-80 Filter".
   - "PR-INV-80 Filter" is ticked.
5. Type "PR-INV-80-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-INV-80-1.
6. Type the current date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows the date.
7. Click "Receive Parts (1)".
   - "Receipt saved. Accounting completion still needs attention." shows.
8. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
9. Type "PR-INV-80-1" in the list's search.
   - PR-INV-80-1 is listed: the receipt stayed saved. The vendor invoice shows that sending it to Accounting Hub failed.
10. Have the connection to Accounting Hub restored.
   - Accounting Hub can be reached again.
11. Send PR-INV-80-1 again from that vendor invoice.
   - The vendor invoice no longer shows that sending failed.
12. Open the vendor's bills in Accounting Hub.
   - Exactly one bill PR-INV-80-1 is there, total $8.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007662 · Deleting a job whose received parts were returned keeps its PO

Why: Question 88: the PO stays, so its vendor invoice and return still have a PO to point to.

**Preconditions**

- Sign in as a user whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts', 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → Delete' and 'See Financial Data'.
- Have a work order created for this test for the customer "PR-INV-18 Customer", not invoiced, with the vendor part "PR-INV-18 Pump" (part number PRINV18-PMP, vendor "PR-INV-18 Vendor", quantity 1) received as vendor invoice PR-INV-18-1 and then fully returned to the vendor.

**Steps and expected results**

1. Open the work order.
   - The work order opens.
2. Click "Delete" on the work order.
   - A confirmation asks whether to delete the work order.
3. Confirm the deletion.
   - The work order is deleted.
4. Click "Parts" in the top menu.
   - The Parts page opens.
5. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
6. Type the work order's number in the list's search.
   - The PO is still listed.
7. Open the PO.
   - PO detail opens and shows vendor invoice PR-INV-18-1.
8. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
9. Type "PR-INV-18-1" in the list's search.
   - PR-INV-18-1 is still listed.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007592 · With Require Receiving on, Finance waits for the receipt

Why: Question 112: blocked, as the PRD says, also if ShopView allows it today. So this is no longer a before-and-after comparison and moves out of the staging folder.

**Preconditions**

- Sign in as a user whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Order parts', 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data', but not 'Work orders → Receive later'.
- Make sure Settings → Work Orders → 'Require Receiving Parts Before Completion' is on.
- Work at one location for the whole test.
- Have a work order created for this test for the customer "PR-INV-41d Customer" (the customer and its contact set on the work order, and the unit has a VIN), with one approved line, its work done, holding the vendor part "PR-INV-41d Pump" (part number PRINV41D-PMP, vendor "PR-INV-41d Vendor", quantity 1, cost $10.00, sell price $20.00) ordered on its PO and not received.

**Steps and expected results**

1. Open the work order.
   - The work order opens with "PR-INV-41d Pump" not received.
2. Click the "Finance" tab.
   - The Finance tab opens.
3. Try to create the invoice with "Create Invoice".
   - No invoice is created: the part must be received first.
4. Click the "Parts" tab.
   - "PR-INV-41d Pump" shows "Awaiting" with "Receive".
5. Click "Receive" on the "PR-INV-41d Pump" row.
   - Receive Parts opens with "PR-INV-41d Pump".
6. Type "PR-INV-41d-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-INV-41d-1".
7. Click "Receive Parts (1)".
   - The receipt saves and "PR-INV-41d Pump" shows "Received".
8. Complete the work order.
   - The work order completes.
9. Click the "Finance" tab.
   - The Finance tab opens.
10. Click "Create Invoice".
   - The invoice is created and shows "PR-INV-41d Pump" at $20.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007668 · Pick does not change the line total or Total Price, as before

Why: Question 113: Pick changes neither the line total nor Total Price, as on the "before" pictures (staging, 21 Dec: Total $432.34 before and after Pick).

**Preconditions**

- Sign in as the user "PR-INV-94 Tester" whose role has 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Work orders → Pick parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Picking Inventory Parts' is on.
- Use the staging site for both sides, at the same location and signed in as the same user ("PR-INV-94 Tester") as when the "before" screenshots were taken, with the same app time-zone setting and the same browser and computer time zone.
- Have the "before" screenshots attached to this test: they were taken on staging before this feature was deployed there, with the same records and values named below.
- Keep both screenshots (the attached "before" one and one you take of the same screen now) with the test result.
- Have an inventory part created for this test, "PR-INV-94 Wiper" (part number PRINV94-WP, sell price $25.00), with Total Qty 5.
- Have a work order created for this test for the customer "PR-INV-94 Customer", with one approved line holding "PR-INV-94 Wiper" from inventory, quantity 1, not yet picked. The two "before" screenshots show the line's total before and after Pick with the same set-up.

**Steps and expected results**

1. Open the work order.
   - The work order opens and "PR-INV-94 Wiper" shows "In Stock" and a "Pick" button.
2. Put the attached "before" screenshot side by side with the screen.
   - The line's total and the work order's Total Price match the first "before" screenshot.
3. Write down the line's total and the work order's Total Price.
   - You have both amounts.
4. On the "PR-INV-94 Wiper" row, click "Pick".
   - "PR-INV-94 Wiper" is picked.
5. Look at the line's total and the work order's Total Price again.
   - Both amounts are the same as the ones you wrote down.
   - They match the second "before" screenshot.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007602 · Staff without See Financial Data can receive and see no money values

Why: Question 116: these staff have no Order parts and receive from Tasks, PO detail or the Purchase Orders list, not from the work order.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', but not 'Work orders → Order parts' or 'See Financial Data'.
- Work at one location for the whole test.
- Have a work order created for this test for the customer "PR-INV-51 Customer", with the vendor part "PR-INV-51 Pad" (part number PRINV51-PAD, vendor "PR-INV-51 Vendor", quantity 2, cost $40.00, sell price $90.00) ordered on its PO and not received.

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Type "PR-INV-51 Pad" in Search.
   - The work order group is listed.
4. Expand the work order group.
   - "PR-INV-51 Pad" is listed with no money amount.
5. Click "Receive" on the "PR-INV-51 Pad" row.
   - Receive Parts opens with "PR-INV-51 Pad" ticked.
   - No cost, sell price, tax, subtotal or total shows anywhere in it.
   - Qty Ordered 2 and Qty Received show for "PR-INV-51 Pad".
6. Type "PR-INV-51-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-INV-51-1.
7. Type the current date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows the date.
8. Click "Receive Parts (1)".
   - The receipt saves and "PR-INV-51 Pad" leaves the Receive tab.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007603 · A receipt by staff without money rights keeps the PO cost and price

Why: Question 116: the receiver has no Order parts and receives from Tasks.

**Preconditions**

- Have two users for this test: "PR-INV-51b Receiver", whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit', but not 'Work orders → Order parts' or 'See Financial Data'; and "PR-INV-51b Checker", whose role has 'Work orders → View', 'Vendor and order management → View' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a work order created for this test for the customer "PR-INV-51b Customer", with the vendor part "PR-INV-51b Pad" (part number PRINV51B-PAD, vendor "PR-INV-51b Vendor", quantity 2, cost $40.00, sell price $90.00) ordered on its PO and not received.

**Steps and expected results**

1. Sign in as "PR-INV-51b Receiver".
   - ShopView opens.
2. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
3. Click the "Receive" tab.
   - The Receive tab opens.
4. Type "PR-INV-51b Pad" in Search.
   - The work order group is listed.
5. Expand the work order group.
   - "PR-INV-51b Pad" is listed with no money amount.
6. Click "Receive" on the "PR-INV-51b Pad" row.
   - Receive Parts opens with "PR-INV-51b Pad" ticked and no money amounts.
7. Type "PR-INV-51b-1" in "Vendor Invoice #".
   - "Vendor Invoice #" shows PR-INV-51b-1.
8. Type the current date in "Invoice Date" as MM/DD/YYYY.
   - "Invoice Date" shows the date.
9. Click "Receive Parts (1)".
   - The receipt saves.
10. In a private browser window, sign in as "PR-INV-51b Checker".
   - ShopView opens for the checker.
11. Open the work order.
   - "PR-INV-51b Pad" shows cost $40.00 and sell price $90.00, unchanged.
12. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
13. Click vendor invoice PR-INV-51b-1.
   - The line shows cost $40.00 and the total reads $80.00 (2 × $40.00).

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007465 · Receive Later works without purchasing Create & Edit

Why: Question 116: a role with Order parts always has See Financial Data, so this test no longer looks for hidden amounts.

**Preconditions**

- Sign in as a user whose role has 'Work orders → View', 'Work orders → Order parts', 'Work orders → Receive later', 'Vendor and order management → View' and 'See Financial Data', and does not have 'Vendor and order management → Create & Edit'.
- Make sure Settings → Work Orders 'Require Receiving Parts Before Completion' is on.
- Work at the location where the records below were created.
- Have a work order for customer "PR-S16-34 Customer" with an approved line holding 1 "PR-S16-34 Fan Belt" from vendor "PR-S16-34 Vendor" at cost $18.00, placed on its PO, nothing received.

**Steps and expected results**

1. Open the work order for "PR-S16-34 Customer".
   - The work order shows the part "PR-S16-34 Fan Belt" with a "Receive" button that has an arrow beside it.
2. Open the arrow on the "Receive" button of "PR-S16-34 Fan Belt".
   - The menu shows "Receive Later".
3. Choose "Receive Later".
   - The part is marked to be received later.
4. Open Tasks under Supply Chain.
   - Tasks opens.
5. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
6. Open the group that holds this test's part, with the group's arrow.
   - The "PR-S16-34 Fan Belt" row shows "Awaiting Vendor Invoice".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006994 · A Quick Receive job line without See Financial Data is priced at its first cost

Why: Question 116 is answered. The test now waits only on question 125 (whether staff without See Financial Data can use Quick Receive for a job at all; if not, the test is removed).

**Preconditions**

- Sign in as "PR-S6-78 Receiver", a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'Part Library and Inventory → Create & Edit', and no 'See Financial Data'.
- Have a second user, "PR-S6-78 Buyer", whose role has 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-S6-78 Napa", and a customer, "PR-S6-78 Customer".
- Have an inventory part "PR-S6-78 Pad" with a saved sell price of $18.00.
- Have an open work order created for this test for "PR-S6-78 Customer" with one line.
- Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") gives, in its Default column, a sell price of $15.00 for a cost of $10.00.

**Steps and expected results**

1. Open "Tasks".
   - Tasks opens.
2. Click "Quick Receive".
   - The Quick Receive window opens.
3. Choose "PR-S6-78 Napa" in "Vendor".
   - "Vendor" reads "PR-S6-78 Napa".
4. Type "PR-S6-78-51" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-S6-78-51".
5. Click "+ Add Part".
   - A part line shows with no "Cost" or "Sell Price".
6. Type "PR-S6-78 Pad" in "Part Number".
   - The suggestions list "PR-S6-78 Pad".
7. Choose "PR-S6-78 Pad" from the suggestions.
   - The line shows "PR-S6-78 Pad".
8. Choose the open work order in "Destination".
   - "Destination" shows the work order.
9. Type 1 in "Qty".
   - "Receive Parts" is enabled.
10. Click "Receive Parts".
   - The receipt is saved.
11. Sign in as "PR-S6-78 Buyer" in a private browser window.
   - You are signed in as "PR-S6-78 Buyer".
12. Open the work order.
   - "PR-S6-78 Pad" shows received with sell price $18.00, the part's saved sell price, and no cost.
13. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
14. Open vendor invoice "PR-S6-78-51".
   - It is held with the reason "Line cost missing".
15. Click "Edit Vendor Invoice".
   - The vendor invoice opens for editing.
16. Type 10.00 as the cost of "PR-S6-78 Pad".
   - The cost reads $10.00.
17. Click "Save Vendor Invoice".
   - The hold is gone: the vendor invoice page shows no hold badge, and "PR-S6-78 Pad" shows cost $10.00.
18. Open the work order.
   - "PR-S6-78 Pad" shows cost $10.00 and sell price $15.00 from the pricing matrix.

AUTOMATION: HOLD - waiting on the PO (question 125)

## Change C10007055 · A cost change is refused when the work order was invoiced meanwhile

Why: PRD Validation question 70: Cancel and X ask first when something was typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data', 'Work order lines → Create & Edit' and 'Invoicing & payments → Create & Edit'.
- Work at one location where your role has these permissions.
- Make sure Settings → Work Orders → "Require Receiving Parts Before Completion" is off.
- Have a vendor created for this test, "PR-S9-28 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-S9-28 Customer", with a part line "PR-S9-28 Brake Pad" (quantity 1, cost $60.00, price $90.00), part number "PR-S9-28-BP", with its job line complete so it can be invoiced.
- Order "PR-S9-28 Brake Pad" from "PR-S9-28 Vendor" so it sits on a placed PO that is not yet received.
- Open the work order in a second browser tab.
- In the first tab, open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S9-28 Brake Pad".

**Steps and expected results**

1. In the second tab, click "Create Invoice" on the work order.
   - The work order is invoiced for $90.00.
2. Switch to the first tab.
   - Receive Parts is still open.
3. In "Vendor Invoice #", type 92801.
   - "Vendor Invoice #" shows 92801.
4. In the Cost box of "PR-S9-28 Brake Pad", replace $60.00 with 66.00.
   - The Cost box shows $66.00.
5. Click "Receive Parts (1)".
   - The message "The cost of part PR-S9-28-BP can't be changed because its work order is invoiced or paid. Reload the page and try again." shows.
   - Receive Parts stays open.
6. Click "Cancel".
   - A question asks "Discard entered details?".
7. Confirm that you want to discard.
   - Receive Parts closes.
8. Click "Parts" in the top menu.
   - The Parts page opens.
9. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
10. Type 92801 in the search.
   - No vendor invoice 92801 is listed; the search box shows 92801.
11. Open the work order for "PR-S9-28 Customer".
   - "PR-S9-28 Brake Pad" still shows "Awaiting" with cost $60.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007081 · A matching receipt is blocked when no pre-release invoice can take it

Why: PRD Validation question 70: Cancel and X ask first when something was typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work on staging, at one location where your role has these permissions.
- Have a vendor created for this test, "PR-S9-54 Vendor", with no default tax.
- Before the feature was deployed to staging, have two work orders for customers "PR-S9-54 Customer A" and "PR-S9-54 Customer B", each with a part ordered from "PR-S9-54 Vendor" on its own PO, and each PO received separately under the same vendor invoice number 95401, so there are two vendor invoices 95401, both paid in full.
- Have a third work order for "PR-S9-54 Customer C" with "PR-S9-54 Hose" (quantity 1, cost $15.00) ordered from "PR-S9-54 Vendor" after the deployment, on a placed PO.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S9-54 Hose".

**Steps and expected results**

1. In "Vendor Invoice #", type 95401.
   - Under "Vendor Invoice #", "Vendor invoice already exists" shows with "Vendor invoice 95401 from PR-S9-54 Vendor can’t take more parts. Correct the number."
   - "Receive Parts (1)" is disabled.
2. Point at the disabled "Receive Parts (1)" button.
   - A tooltip reads "Vendor invoice 95401 from PR-S9-54 Vendor can’t take more parts. Correct the number."
3. Click "Cancel".
   - A question asks "Discard entered details?".
4. Confirm that you want to discard.
   - Receive Parts closes.
5. Click "Parts" in the top menu.
   - The Parts page opens.
6. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
7. Type 95401 in the search.
   - Still only the two paid vendor invoices 95401 are listed.
   - Neither of them includes "PR-S9-54 Hose".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007114 · Cancel in the carrier box keeps the receipt and saves nothing

Why: PRD Validation question 70: Cancel and X ask first when something was typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-S10-26 Vendor", with no default tax.
- Have a second vendor created for this test as the carrier, "PR-S10-26 Carrier", with a default tax of 5%.
- Have a work order created for this test for customer "PR-S10-26 Customer", with a part line "PR-S10-26 Bolt" (quantity 2, cost $20.00, price $30.00).
- Order "PR-S10-26 Bolt" from "PR-S10-26 Vendor" so it sits on a placed PO that is not yet received.
- Have another vendor invoice 102600 from "PR-S10-26 Vendor" already saved for any part.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S10-26 Bolt".

**Steps and expected results**

1. In "Vendor Invoice #", type 102601.
   - "Vendor Invoice #" shows 102601.
2. Click "+ Record Carrier Invoice".
   - The carrier box opens.
3. In "Carrier", choose "PR-S10-26 Carrier".
   - "Carrier" shows "PR-S10-26 Carrier".
4. In "Invoice number", type P102601.
   - The invoice number shows.
5. In "Subtotal", type 30.00.
   - The subtotal shows $30.00.
6. Click "Cancel".
   - The carrier box closes and the same receipt shows.
   - "Vendor Invoice #" still shows 102601.
7. Click "Cancel" on Receive Parts.
   - A question asks "Discard entered details?".
8. Confirm that you want to discard.
   - Receive Parts closes.
9. Click "Parts" in the top menu.
   - The Parts page opens.
10. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
   - Vendor invoice 102600 is listed. No vendor invoice from "PR-S10-26 Carrier" is listed.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007127 · A saved carrier invoice stays when the parts receipt is cancelled

Why: PRD Validation question 70: Cancel and X ask first when something was typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'See Financial Data' and 'Work order lines → Create & Edit'.
- Work at one location where your role has these permissions.
- Have a vendor created for this test, "PR-S10-39 Vendor", with no default tax.
- Have a second vendor created for this test as the carrier, "PR-S10-39 Carrier", with a default tax of 5%.
- Have a work order created for this test for customer "PR-S10-39 Customer", with a part line "PR-S10-39 Bolt" (quantity 2, cost $20.00, price $30.00).
- Order "PR-S10-39 Bolt" from "PR-S10-39 Vendor" so it sits on a placed PO that is not yet received.
- Have another vendor invoice 103900 from "PR-S10-39 Vendor" already saved for any part.
- Open Receive Parts from Parts → Purchase Orders → "Receive" on the row of the PO that holds "PR-S10-39 Bolt".

**Steps and expected results**

1. In "Vendor Invoice #", type 103901.
   - "Vendor Invoice #" shows 103901.
2. Click "+ Record Carrier Invoice".
   - The carrier box opens.
3. In "Carrier", choose "PR-S10-39 Carrier".
   - "Carrier" shows "PR-S10-39 Carrier".
4. In "Invoice number", type P103901.
   - The invoice number shows.
5. In "Subtotal", type 30.00.
   - The subtotal shows $30.00.
6. Click "Save Carrier Invoice".
   - The same receipt shows again.
7. Click "Cancel" on Receive Parts.
   - A question asks "Discard entered details?".
8. Confirm that you want to discard.
   - Receive Parts closes.
9. Click "Parts" in the top menu.
   - The Parts page opens.
10. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
   - Vendor invoice P103901 from "PR-S10-39 Carrier" is listed with a total of $31.50 ($30.00 + 5% tax $1.50).
   - Vendor invoice 103900 is listed and 103901 is not: the parts receipt was not saved.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007950 · Cancel on the more-than-ordered question keeps Receive Parts open

Why: PRD Validation question 70: Cancel and X ask first when something was typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-03 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-03 Napa" holding part "PR-TP-B-03 Filter" (quantity 3, cost $10.00), placed and not received.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-03 Filter".
   - PO detail shows "PR-TP-B-03 Filter" with 3 remaining and 0 received.
3. Click "Receive".
   - The receive window opens with "Qty Received" 3.
4. Change "Qty Received" to 4.
   - The line shows "More than ordered: 3 ordered originally, 0 already received."
5. Type "PR-TP-B-03-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-03-INV".
6. Click "Receive Parts (1)".
   - A question asks "Receive more than is on the order?"
7. Click "Cancel" in the question.
   - The question closes and the receive window still shows "Qty Received" 4 and "PR-TP-B-03-INV".
8. Close the receive window with its "Cancel".
   - A question asks "Discard entered details?".
9. Confirm that you want to discard.
   - PO detail shows "PR-TP-B-03 Filter" with 0 received and 3 remaining: nothing was saved.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007955 · Receive Parts refuses a discount that takes the vendor invoice below $0.00

Why: PRD Validation question 70: Cancel and X ask first when something was typed.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-TP-B-08 Napa", with tax rate 0%.
- Have an inventory PO for "PR-TP-B-08 Napa" holding part "PR-TP-B-08 Filter" (quantity 1, cost $10.00), placed and not received.
- Start on the Parts page (top menu "Parts").

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation.
   - The Purchase Orders list opens.
2. Open the PO that holds "PR-TP-B-08 Filter".
   - PO detail opens.
3. Click "Receive".
   - The receive window opens with "Subtotal" $10.00.
4. Type "PR-TP-B-08-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-TP-B-08-INV".
5. Click "+ Vendor charge".
   - A charge row appears.
6. Type "PR-TP-B-08 Discount" as the charge's name.
   - The name reads "PR-TP-B-08 Discount".
7. Type -10.01 as the charge's amount.
   - The amount reads -$10.01.
8. Click "Receive Parts (1)".
   - "A discount can't take the vendor invoice below $0.00. Record the rest with Create Credit once the vendor invoice is saved." shows under the discount.
   - The receive window stays open with "PR-TP-B-08-INV" and the discount still entered.
9. Click "Cancel" in the receive window.
   - A question asks "Discard entered details?".
10. Confirm that you want to discard.
   - PO detail shows "PR-TP-B-08 Filter" with 0 received and 1 remaining: nothing was saved.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007027 · Parts Waiting opens every waiting part, whichever PO it is on

Why: PRD Validation question 24: the link opens every part this work order is waiting for, whichever PO each one is on.

**Preconditions**

- Sign in as a user whose role has 'Work orders → Create & Edit', 'Work orders → Order parts', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-S12-5 Napa".
- Have work order "PR-S12-5 WO Moved" whose own PO holds "PR-S12-5 Filter" (ordered, not received), and which also lists another work order's PO after a part was moved to it, holding "PR-S12-5 Belt" (ordered, not received).

**Steps and expected results**

1. Open "Work Orders".
   - The Work Orders list opens.
2. Click "2 Parts Waiting" on "PR-S12-5 WO Moved".
   - Receive Parts opens with both parts: "PR-S12-5 Filter" from the work order's own PO and "PR-S12-5 Belt" from the other PO.
   - The window lists no other parts.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007281 · A correction in a closed period waits for confirmation

Why: PRD Validation question 48: Edit Vendor Invoice isn't offered while a correction waits.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.
- Work at one location for the whole test.
- Make sure the location uses Accounting Hub with Fiscal Period Closure turned on.
- Have a vendor created for this test, "PR-S13-108 Vendor" with no tax rate.
- Have vendor invoice "PR-S13-108-INV" from "PR-S13-108 Vendor" for 1 part at $100.00, unpaid, dated in a month closed in Accounting Hub.

**Steps and expected results**

1. Open vendor invoice "PR-S13-108-INV".
   - The vendor invoice page for "PR-S13-108-INV" opens.
2. Click "Edit Vendor Invoice".
   - The page turns into the form.
3. Change the cost to 90.00.
   - A "Credit memo number" field shows "PR-S13-108-INV-C1".
4. Click "Save Correction".
   - "Correction PR-S13-108-INV-C1 saved." shows.
5. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
6. Search "PR-S13-108-INV".
   - The list shows the "PR-S13-108-INV" row.
7. Hover over the status.
   - The status tooltip lists "Closed period correction waiting for confirmation".
   - The original still reads its status Unpaid.
8. Click the row's "⋮".
   - The menu lists "Confirm Correction" and "Discard Correction". "Edit Vendor Invoice" is not listed.
9. Close the menu.
   - The menu closes.
10. Open vendor invoice "PR-S13-108-INV".
   - The vendor invoice page opens. "Edit Vendor Invoice" is not offered on it.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007224 · Not A Separate Vendor Invoice takes the stock off and restores Avg Cost

Why: PRD Validation question 51: the invoice stays with its own status.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at both locations.
- Use two locations that share the same company books, called the first location and the second location below.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-S13-51 Vendor".
- At the first location, have vendor invoice "PR-S13-51-88" from "PR-S13-51 Vendor" saved for any part.
- At the second location, have an inventory part "PR-S13-51 Filter" with In Stock 2 at Avg Cost $20.00, on a placed inventory purchase order to "PR-S13-51 Vendor" for quantity 2 at $30.00.
- At the second location, have the 2 filters received on vendor invoice "PR-S13-51-88", held as "Duplicate invoice number waiting for confirmation" (In Stock now 4, Avg Cost $25.00).

**Steps and expected results**

1. Open the "PR-S13-51 Filter" part at the second location.
   - In Stock reads 4 and Avg Cost $25.00 ((2 × $20.00 + 2 × $30.00) ÷ 4).
2. Open vendor invoice "PR-S13-51-88" at the second location.
   - The duplicate reason shows.
3. Click "Not A Separate Vendor Invoice".
   - The vendor invoice shows the status "Cancelled: Not A Separate Vendor Invoice".
4. Open the "PR-S13-51 Filter" part again.
   - In Stock reads 2 (4 − 2) and Avg Cost reads $20.00 again.
5. Open "Tasks".
   - Tasks opens.
6. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
7. Open the group that holds this test's part, with the group's arrow.
   - The 2 filters are back on the Receive tab.
8. Open the purchase order's history.
   - The vendor invoice history records "Not A Separate Vendor Invoice" with who chose it and when.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007235 · Status and Export filters show only matching vendor invoices

Why: PRD Validation question 51: the Status filter gets the new status.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at the location.
- Work at one location for the whole test.
- Make sure the location is connected to QuickBooks (Administration → Integrations → QuickBooks) and you can sign in to that QuickBooks company.
- Have a vendor created for this test, "PR-S13-62 Vendor".
- Have these vendor invoices from "PR-S13-62 Vendor": "PR-S13-62-H" held as "Line cost missing", "PR-S13-62-U" unpaid, "PR-S13-62-P" paid with a $50.00 payment on $120.00 (Partial), "PR-S13-62-F" paid in full, and "PR-S13-62-Q" that failed to reach QuickBooks.

**Steps and expected results**

1. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
2. Type "PR-S13-62" in the search box.
   - All five invoices are listed.
   - The "Status" filter offers All, Pending/Held, Unpaid, Partial, Paid and "Cancelled: Not A Separate Vendor Invoice".
   - The "Export" filter offers All, Needs Export Review and QB Unexported.
3. Choose "Pending/Held" in the "Status" filter.
   - Only "PR-S13-62-H" is listed.
4. Choose "Partial" in the "Status" filter.
   - Only "PR-S13-62-P" is listed.
5. Choose "All" in "Status".
   - "Status" shows "All".
6. Choose "Needs Export Review" in the "Export" filter.
   - Only "PR-S13-62-H" is listed, with the "Needs Export Review" badge.
7. Choose "QB Unexported" in the "Export" filter.
   - Only "PR-S13-62-Q" is listed.
   - "PR-S13-62-Q" keeps its own status (Unpaid) with its "QB Unexported" badge.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10007717 · Design: Vendor Invoices shows Status pills and its two filters

Why: PRD Validation question 51: the Status filter gets the new status.

**Preconditions**

- Sign in as a user whose role has "Vendor and order management › Create & Edit" and "See Financial Data" at the location.
- Work at one location for every step of this test.
- Use a desktop browser window 1440 pixels wide, at 100% browser zoom.
- Have a vendor created for this test, "PR-D-47 Vendor".
- Have a purchase order created for this test for "PR-D-47 Vendor" with one part "PR-D-47 Hose" (quantity 1, cost $10.00), ordered and received today on vendor invoice "PR-D-47-INV", not paid.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
   - The row for "PR-D-47-INV" shows a grey "Unpaid" pill in the "Status" column.
   - The column headers are in Title Case, as in the attached design picture "main-vendor-invoices-1440.png".
3. Click the Status filter.
   - The Status filter lists "All", "Pending/Held", "Unpaid", "Partial", "Paid" and "Cancelled: Not A Separate Vendor Invoice". The last one is not on the design picture: the PO added it on 24 December.
4. Click the Export filter.
   - The Export filter lists "All" and "Needs Export Review" (and "QB Unexported" for a QuickBooks account).

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A cancelled duplicate vendor invoice stays listed and can be filtered

Why: PRD Validation question 51: no test checked that the cancelled invoice stays on the list and can be filtered.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit" and "See Financial Data" at both locations.
- Use two locations that share the same company books, called the first location and the second location below.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-A2-17 Vendor".
- At the first location, have vendor invoice "PR-A2-17-88" from "PR-A2-17 Vendor" saved for any part.
- At the second location, have vendor invoice "PR-A2-17-88" from "PR-A2-17 Vendor" received for 1 "PR-A2-17 Filter" at $30.00, held as "Duplicate invoice number waiting for confirmation".
- Work at the second location.

**Steps and expected results**

1. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
2. Open vendor invoice "PR-A2-17-88".
   - The vendor invoice page opens with the duplicate reason.
3. Click "Not A Separate Vendor Invoice".
   - The status reads "Cancelled: Not A Separate Vendor Invoice".
4. Go to "Vendor Invoices".
   - The Vendor Invoices list opens.
5. Type "PR-A2-17-88" in the search box.
   - The vendor invoice is still listed, with the status "Cancelled: Not A Separate Vendor Invoice".
6. Choose "Cancelled: Not A Separate Vendor Invoice" in the "Status" filter.
   - "PR-A2-17-88" is listed.
7. Choose "Unpaid" in the "Status" filter.
   - "PR-A2-17-88" is not listed.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006654 · Margin stays blank until there is a cost and sell price, as on the work order

Why: PRD Validation question 73: Margin also needs See Labor Details.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View', 'See Financial Data' and 'See Labor Details'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Every record below is at your active location.
- Have a vendor named "PR-S1-86 Vendor".
- Have a work order for customer "PR-S1-86 Customer" with two lines that are not approved: part "PR-S1-86-ROTOR" (no description, quantity 1, vendor "PR-S1-86 Vendor", cost $60.00, sell price $100.00) and part "PR-S1-86-PAD" (no description, quantity 1, vendor "PR-S1-86 Vendor", cost $20.00, no sell price).
- Open the work order and note the margin it shows for the rotor.

**Steps and expected results**

1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens on the "Requested" tab.
3. Type "PR-S1-86" in Search.
   - The group is listed.
4. Expand the work order group.
   - The rotor's Margin shows the same margin the work order shows for it; it is read-only.
   - The pad's Margin is blank (no sell price).

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Margin on Requested is blank without See Labor Details

Why: PRD Validation question 73: no test covered a user without See Labor Details.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Work orders → View' and 'See Financial Data', and does not have 'See Labor Details'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-18 Customer" with one line that is not approved, holding part "PR-A2-18-ROTOR" (no description, quantity 1, vendor "PR-A2-18 Vendor", cost $60.00, sell price $100.00).

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Type "PR-A2-18" in Search.
   - The group is listed.
3. Expand the work order group.
   - "PR-A2-18-ROTOR" shows Cost $60.00 and Sell Price $100.00.
   - Its Margin is blank.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Change C10006988 · Quick Receive destination lists open jobs and asks which line

Why: PRD Validation question 19: the lines offered are the approved ones, so the setup says they are approved.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Order parts', 'Part sales → Create & Edit', 'Part Library and Inventory → Create & Edit' and 'See Financial Data'.
- Have a vendor created for this test, "PR-S6-72 Napa", with tax rate 0%, and a customer, "PR-S6-72 Customer".
- Have an open work order created for this test for "PR-S6-72 Customer" with two approved lines, "PR-S6-72 Line 1 Brakes" and "PR-S6-72 Line 2 Oil".
- Have a work order created for this test for "PR-S6-72 Customer" whose status is Complete.
- Have an open part sale created for this test for "PR-S6-72 Customer".

**Steps and expected results**

1. Open "Tasks".
   - Tasks opens.
2. Click "Quick Receive".
   - The Quick Receive window opens.
3. Choose "PR-S6-72 Napa" in "Vendor".
   - "Vendor" reads "PR-S6-72 Napa".
4. Type "PR-S6-72-45" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-S6-72-45".
5. Click "+ Add Part".
   - A part line shows with "Destination" reading "Inventory".
6. Open "Destination".
   - The open work order with two lines and the open part sale are offered.
   - The Complete work order is not offered, while the open work order is.
7. Choose the open work order with two lines.
   - "Destination" shows that work order.
8. Type "PR-S6-72 Pad" in "Part Number".
   - "Part Number" reads "PR-S6-72 Pad".
9. Type "Brake pad" in "Description".
   - "Description" reads "Brake pad".
10. Type 30.00 in "Cost".
   - "Cost" reads 30.00.
11. Type 50.00 in "Sell Price".
   - "Sell Price" reads 50.00.
12. Type 1 in "Qty".
   - "Total" reads $30.00 (1 × $30.00).
13. Click "Receive Parts".
   - A box titled "Which line is this part for?" says the work order has 2 lines and asks to choose the line this part goes on, with "Cancel" and "Add Part".
14. Click "Cancel".
   - The box closes and nothing is saved; the Quick Receive window is still filled in.
15. Click "Receive Parts".
   - The same box opens.
16. Choose "PR-S6-72 Line 1 Brakes".
   - "PR-S6-72 Line 1 Brakes" is chosen.
17. Click "Add Part".
   - The receipt is saved.
18. Open the work order.
   - "PR-S6-72 Pad" shows received on "PR-S6-72 Line 1 Brakes" with sell price $50.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Quick Receive offers only approved and Complete lines

Why: PRD Validation question 19: no test covered lines that aren't approved, or a Complete line.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-A2-19 Napa", with tax rate 0%.
- Have an open work order for customer "PR-A2-19 Customer" with four lines: "PR-A2-19 Line A" approved, "PR-A2-19 Line B" Complete, "PR-A2-19 Line C" waiting for approval and "PR-A2-19 Line D" declined.

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click "Quick Receive".
   - The Quick Receive window opens.
3. Choose "PR-A2-19 Napa" in "Vendor".
   - "Vendor" reads "PR-A2-19 Napa".
4. Type "PR-A2-19-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" reads "PR-A2-19-INV".
5. Click "+ Add Part".
   - A part line shows.
6. Choose the work order in "Destination".
   - "Destination" shows the work order.
7. Type "PR-A2-19 Pad" in "Part Number".
   - "Part Number" reads "PR-A2-19 Pad".
8. Type "Brake pad" in "Description".
   - "Description" reads "Brake pad".
9. Type 30.00 in "Cost".
   - "Cost" reads 30.00.
10. Type 50.00 in "Sell Price".
   - "Sell Price" reads 50.00.
11. Type 1 in "Qty".
   - "Total" reads $30.00 (1 × $30.00).
12. Click "Receive Parts".
   - "Which line is this part for?" opens.
   - It offers "PR-A2-19 Line A" and "PR-A2-19 Line B".
   - It does not offer "PR-A2-19 Line C" or "PR-A2-19 Line D".
13. Choose "PR-A2-19 Line B".
   - "PR-A2-19 Line B" is chosen.
14. Click "Add Part".
   - The receipt is saved.
15. Open the work order.
   - "PR-A2-19 Pad" shows received on "PR-A2-19 Line B".
   - "PR-A2-19 Line B" is still Complete.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Deleting a partly received part keeps what was received

Why: PRD Validation question 18: no test covered deleting a part that was partly received.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-20 Customer" with one approved line holding "PR-A2-20 Hose" (quantity 5, cost $20.00, vendor "PR-A2-20 Vendor"), ordered, with 3 of the 5 received on vendor invoice "PR-A2-20-INV".
- Start on the work order's Parts tab.

**Steps and expected results**

1. Delete the "PR-A2-20 Hose" part.
   - A warning shows first.
2. Confirm the deletion.
   - "PR-A2-20 Hose" stays on the work order with quantity 3, received.
3. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
4. Type the work order's number in the list's search.
   - The PO is listed.
5. Click "⋮" on that PO's row.
   - The menu opens with "History".
6. Click "History".
   - The history shows for "PR-A2-20 Hose": 5 ordered, 3 received and 2 cancelled, with your name, date and time.
7. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
8. Click the "Auth To Order" tab.
   - The tab opens.
9. Type "PR-A2-20" in Search.
   - "No parts match your search." shows: nothing of this part is waiting to be ordered.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Delete PO keeps a PO whose vendor invoice lines are all 0

Why: PRD Validation question 20: no test covered a vendor invoice whose lines are all 0.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-A2-21 Vendor", with no tax rate.
- Have a work order for customer "PR-A2-21 Customer" whose PO holds one part, "PR-A2-21 Hose" (quantity 1, cost $20.00, vendor "PR-A2-21 Vendor"). It was received on vendor invoice "PR-A2-21-INV", and then its "Qty Received" was changed to 0 with "Edit Vendor Invoice" and saved. Note the PO number.
- Start on that PO's detail page.

**Steps and expected results**

1. Open the PO's "⋮" menu.
   - The menu shows "Delete PO".
2. Click "Delete PO".
   - The confirmation says that received lines and their vendor invoices stay.
3. Click "Delete PO" in the confirmation.
   - "PR-A2-21 Hose" leaves the PO. The PO itself is not removed.
4. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
5. Type the PO number in the list's search.
   - The PO is still listed.
6. Click "Vendor Invoices" in the Parts left navigation.
   - The Vendor Invoices list opens.
7. Type "PR-A2-21-INV" in the search box.
   - "PR-A2-21-INV" is still listed with total $0.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Freight counts in Subtotal and a percentage discount leaves it alone

Why: PRD Validation question 23: Freight counts in Subtotal, and a percentage discount does not reduce it. No test covered either on the work order.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Invoicing & payments → View', 'See Financial Data', 'Work order lines → Create & Edit' and 'Settings → App Settings'.
- Work at one location where your role has these permissions.
- Make sure this location's sales tax rate is 0%.
- Have a discount template "PR-A2-22 Discount" on the Fees & Discounts page in settings: Type "Discount", Calculation Type "% of Subtotal", 10%, not taxable.
- Have a vendor created for this test, "PR-A2-22 Vendor", with no default tax.
- Have a work order for customer "PR-A2-22 Customer" with one approved line holding only the part "PR-A2-22 Bolt" (quantity 1, cost $60.00, price $100.00), no other fee and no shop supplies.
- Have "PR-A2-22 Bolt" received from "PR-A2-22 Vendor" on vendor invoice "PR-A2-22-INV" with $15.00 vendor freight and "Charge freight to customers" ticked, so the work order has a $15.00 Freight line.
- Have "PR-A2-22 Discount" added to the work order.

**Steps and expected results**

1. Open the work order.
   - The Freight row reads $15.00.
2. Click the "Finance" tab.
   - Subtotal reads $115.00 ($100.00 + $15.00 freight).
   - "PR-A2-22 Discount" reads -$10.00 (10% × $100.00), not -$11.50.
   - The total reads $105.00 ($115.00 − $10.00).

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · QB Unexported report: purchasing editors can export a vendor invoice

Why: PRD Validation question 30: this is a change from today and no test covered the report.

**Preconditions**

- Sign in as a user whose role has 'Reports → View', 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data' at this location.
- Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).
- Have two vendor invoices for vendor "PR-A2-23 Vendor", "PR-A2-23-1" and "PR-A2-23-2", that failed to reach QuickBooks because no freight account was set. Set the freight account in the QuickBooks settings afterwards, without sending them again.

**Steps and expected results**

1. Click "Reports" in the top menu.
   - The Reports page opens.
2. Open the "QB Unexported" report.
   - "PR-A2-23-1" and "PR-A2-23-2" are listed.
3. Use "Export" on "PR-A2-23-1".
   - "PR-A2-23-1" is sent and leaves the report.
4. Use "Mark as Exported" on "PR-A2-23-2".
   - "PR-A2-23-2" leaves the report.
5. Open the bills of the QuickBooks test company.
   - One bill "PR-A2-23-1" is there. No bill "PR-A2-23-2" was made.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · QB Unexported report: Export needs purchasing Create & Edit

Why: PRD Validation question 30: this is a change from today and no test covered the report.

**Preconditions**

- Sign in as a user whose role has 'Reports → View', 'Vendor and order management → View' and 'See Financial Data' at this location, and does not have 'Vendor and order management → Create & Edit'.
- Work at a location whose books are in a QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).
- Have two vendor invoices for vendor "PR-A2-24 Vendor", "PR-A2-24-1" and "PR-A2-24-2", that failed to reach QuickBooks because no freight account was set.

**Steps and expected results**

1. Click "Reports" in the top menu.
   - The Reports page opens.
2. Open the "QB Unexported" report.
   - "PR-A2-24-1" and "PR-A2-24-2" are listed.
3. Try to use "Export" on "PR-A2-24-1".
   - "Export" can't be used on it.
4. Try to use "Mark as Exported" on "PR-A2-24-2".
   - "Mark as Exported" can't be used on it. Both vendor invoices are still on the report.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A vendor whose parts all arrived leaves the PO's Vendor column

Why: PRD Validation question 35: no test covered a vendor whose parts have all arrived.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have two vendors created for this test, "PR-A2-25 Napa" and "PR-A2-25 Parts Co".
- Have a work order with two approved lines: "PR-A2-25-A" (quantity 1, cost $30.00) ordered first from "PR-A2-25 Napa", and "PR-A2-25-B" (quantity 1, cost $20.00) ordered after it from "PR-A2-25 Parts Co". Nothing is received yet. Note the work order's number.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
2. Type the work order's number in the list's search.
   - One PO is listed. Its Vendor reads "PR-A2-25 Napa +1".
3. Open the PO.
   - PO detail opens.
4. Receive all of "PR-A2-25-A" on vendor invoice "PR-A2-25-INV".
   - The receipt saves.
5. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
6. Type the work order's number in the list's search.
   - Vendor reads "PR-A2-25 Parts Co", with no "+1".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Delete is not offered after a part was returned from the work order

Why: PRD Validation question 38: a part returned from the work order also blocks the delete. No test covered that return.

**Preconditions**

- Sign in as a user with "Vendor and order management → View", "Vendor and order management → Create & Edit", "Vendor and order management → Delete" and "See Financial Data" at the location.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-26 Customer" with part "PR-A2-26 Hose" (quantity 2, cost $20.00), received on vendor invoice "PR-A2-26-INV" from "PR-A2-26 Vendor", unpaid. 1 of the 2 was then returned from the work order, with the part's own Return action.
- Have a second unpaid vendor invoice "PR-A2-26-OK" from "PR-A2-26 Vendor" for 1 inventory part, with no return.

**Steps and expected results**

1. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
2. Type "PR-A2-26" in the search box.
   - "PR-A2-26-INV" and "PR-A2-26-OK" are listed.
3. Click the "⋮" on the "PR-A2-26-INV" row.
   - The menu opens. "Delete Vendor Invoice" is not listed.
4. Close the menu and click the "⋮" on the "PR-A2-26-OK" row.
   - The menu lists "Delete Vendor Invoice".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Delete is not offered for an invoice with a return made before release

Why: PRD Validation question 38: returns made before release block the delete too. The record must be made on staging before the feature is deployed there.

**Preconditions**

- Use the staging environment. Do the steps after the feature is deployed to staging; the deployment day plays the release day.
- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (time zone America/Edmonton, Mountain Time).
- On staging, before the feature was deployed there, vendor invoice "PR-A2-27-INV" from "PR-A2-27 Vendor" was made for 2 "PR-A2-27 Filter" at $20.00, unpaid, and 1 of the 2 was returned to the vendor.

**Steps and expected results**

1. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
2. Type "PR-A2-27-INV" in the search box.
   - "PR-A2-27-INV" is listed.
3. Click the row's "⋮".
   - The menu opens. "Delete Vendor Invoice" is not listed.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · The default Tax on a receipt includes the core charge

Why: PRD Validation question 52: the default Tax includes the core charge. No test had a vendor tax and a core together.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-A2-28 Vendor", with a tax rate of 10%.
- Have an inventory PO for "PR-A2-28 Vendor" with 1 "PR-A2-28 Alternator" at cost $100.00 with a refundable core of $20.00, placed and not received.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
2. Click "Receive" on the row of the PO for "PR-A2-28 Vendor".
   - Receive Parts opens with the part and its core.
   - Subtotal reads $120.00 ($100.00 + $20.00).
   - Tax reads $12.00 (10% × $120.00).
   - Total reads $132.00.
3. Click "Cancel".
   - The window closes.
4. Tick the PO.
   - The bar reads "1 selected".
5. Click "Receive Selected".
   - The bulk receive page opens and shows the same Subtotal $120.00, Tax $12.00 and Total $132.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Add Part on Tasks offers only open jobs

Why: PRD Validation question 54: no test covered closed jobs in this list.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Part sales → View', 'Part sales → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- For customer "PR-A2-29 Customer", have an open work order, a work order that is Complete, a part sale that is not invoiced and a part sale that is invoiced. Note the four numbers.

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
2. Click the blue "Add Part" button in the toolbar.
   - The add-part row opens with the cursor in Destination and "Inventory" at the top of the list.
3. Type the open work order's number in Destination.
   - The open work order is offered, and "Inventory" is still at the top.
4. Replace it with the Complete work order's number.
   - That work order is not offered. "Inventory" is still offered.
5. Replace it with the number of the part sale that is not invoiced.
   - That part sale is offered.
6. Replace it with the invoiced part sale's number.
   - That part sale is not offered.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A new part number reaches the Part Library only when it is received

Why: PRD Validation question 55: no test checked when a new part number reaches the Part Library.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor named "PR-A2-30 Vendor".
- Have a new part number "PR-A2-30-GASKET" (description "PR-A2-30 Gasket", quantity 2) added on Tasks with "Add Part", Destination "Inventory" and vendor "PR-A2-30 Vendor", then ordered and not received. The number was in neither the Part Library nor Inventory before.

**Steps and expected results**

1. Click "Part Library" in the Parts left navigation (top menu "Parts").
   - The Part Library opens.
2. Search "PR-A2-30-GASKET".
   - The part is not found.
3. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
4. Search "PR-A2-30-GASKET".
   - The part is not found.
5. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
6. Click "Receive" on the row of the PO for "PR-A2-30 Vendor".
   - Receive Parts opens.
7. Type "PR-A2-30-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-A2-30-INV".
8. Click "Receive Parts (1)".
   - The receipt saves.
9. Click "Part Library" in the Parts left navigation.
   - The Part Library opens.
10. Search "PR-A2-30-GASKET".
   - "PR-A2-30-GASKET" is listed.
11. Click "Inventory" in the Parts left navigation.
   - The Inventory page opens.
12. Search "PR-A2-30-GASKET".
   - "PR-A2-30-GASKET" is listed with Total Qty 2.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Add Part on a PO offers only the job's approved lines

Why: PRD Validation question 60: no test covered a line that isn't approved in this window.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Have a vendor created for this test, "PR-A2-31 Vendor".
- Have a work order for customer "PR-A2-31 Customer" with four lines: "PR-A2-31 Line A" and "PR-A2-31 Line B" approved, "PR-A2-31 Line C" waiting for approval and "PR-A2-31 Line D" declined.
- Have a placed inventory PO for "PR-A2-31 Vendor" with one line, "PR-A2-31 Filter", nothing received. Start on its detail page.

**Steps and expected results**

1. Click "Add Part".
   - The add-part row opens.
2. In "Destination", choose the work order.
   - "Destination" shows the work order.
3. Type "PR-A2-31 Hose" in the part number box.
   - The row shows "PR-A2-31 Hose".
4. Type 1 in "Quantity".
   - Quantity shows 1.
5. Save the new part.
   - "Which line is this part for?" opens.
   - It lists "PR-A2-31 Line A" and "PR-A2-31 Line B".
   - It does not list "PR-A2-31 Line C" or "PR-A2-31 Line D".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A part sale's PO keeps the sale's number with alternate numbering on

Why: PRD Validation question 64: the existing test has alternate numbering off; no test had it on.

**Preconditions**

- Sign in as a user whose role has 'Part sales → Create & Edit', 'Vendor and order management → View' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is on.
- Have a vendor created for this test, "PR-A2-32 Vendor".
- Have an authorized part sale created for this test for customer "PR-A2-32 Buyer", holding part "PR-A2-32 Battery" (quantity 1, vendor "PR-A2-32 Vendor") on the Tasks "Auth To Order" tab, and no PO yet.

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens.
2. Click the "Auth To Order" tab.
   - The Auth To Order tab opens with its groups closed.
3. Open the group that holds this test's part, with the group's arrow.
   - "PR-A2-32 Battery" is listed in the part sale's group and is not ticked
4. Tick "PR-A2-32 Battery".
   - "PR-A2-32 Battery" is ticked
5. Click "Order".
   - "PR-A2-32 Battery" leaves the Auth To Order tab
6. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens
7. Search for the part sale's number.
   - One PO is listed for the part sale
   - Its PO number is exactly the part sale's number

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · A stock PO line's quantity locks once any of it is received

Why: PRD Validation question 68: the limit once part of the line is received is a change from today. No test covered it.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-A2-33 Vendor".
- Have a placed inventory PO for "PR-A2-33 Vendor" with one line, "PR-A2-33 Filter" (quantity 6, cost $10.00), nothing received. Start on its detail page.

**Steps and expected results**

1. Change the quantity of "PR-A2-33 Filter" to 4.
   - The quantity shows 4.
2. Click "Save" on the line's row.
   - The line shows quantity 4 and total $40.00 (4 × $10.00).
3. Click "Receive".
   - The receive window opens.
4. Change "Qty Received" to 1.
   - "Qty Received" shows 1.
5. Type "PR-A2-33-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-A2-33-INV".
6. Click "Receive Parts (1)".
   - The receipt saves and the line shows 1 received and 3 remaining.
7. Try to change the quantity of "PR-A2-33 Filter" on PO detail.
   - The quantity is read-only: it still shows 4.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Changing an ordered part's quantity on the job changes the PO too

Why: PRD Validation question 69: no test changed an ordered part's quantity on the work order.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-34 Customer" with one approved line holding "PR-A2-34 Hose" (quantity 4, cost $10.00, vendor "PR-A2-34 Vendor"), ordered, nothing received. Open that work order and note its number.

**Steps and expected results**

1. Change the quantity of "PR-A2-34 Hose" to 2 and save the part.
   - The work order shows "PR-A2-34 Hose" with quantity 2.
2. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
3. Type the work order's number in the list's search.
   - The PO is listed.
4. Open the PO.
   - "PR-A2-34 Hose" shows quantity 2.
5. Go back to the Purchase Orders list.
   - The list opens.
6. Click "⋮" on that PO's row.
   - The menu opens with "History".
7. Click "History".
   - An entry names you with date and time, old quantity 4 and new quantity 2.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Receive Parts asks before it closes when something was typed

Why: PRD Validation question 70: no test covered this question in Receive Parts.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-35 Customer" with "PR-A2-35 Filter" (quantity 1, cost $10.00, vendor "PR-A2-35 Vendor"), ordered and not received. Open that work order.

**Steps and expected results**

1. Click "Receive" on "PR-A2-35 Filter".
   - Receive Parts opens.
2. Type "PR-A2-35-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows "PR-A2-35-INV".
3. Click "X".
   - A question asks "Discard entered details?".
4. Choose not to discard.
   - Receive Parts is still open with "PR-A2-35-INV".
5. Click "Cancel".
   - The same question asks "Discard entered details?".
6. Confirm that you want to discard.
   - Receive Parts closes and the work order shows.
7. Click "Receive" on "PR-A2-35 Filter" again.
   - Receive Parts opens with "Vendor Invoice #" empty.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Receive Parts closes at once when nothing was typed

Why: PRD Validation question 70: the other half of the answer.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Have a placed inventory PO for vendor "PR-A2-36 Vendor" with 1 "PR-A2-36 Filter" at $10.00, nothing received. Start on its detail page.

**Steps and expected results**

1. Click "Receive".
   - Receive Parts opens.
2. Click "X" without typing anything.
   - Receive Parts closes at once, with no question.
3. Click "Receive" again.
   - Receive Parts opens.
4. Click "Cancel" without typing anything.
   - Receive Parts closes at once, with no question. PO detail still shows 1 to receive.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Cancelled units wait for approval before they can be ordered again

Why: PRD Validation question 74: no test cancelled units on a line that lost its approval.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit', 'Full View' and 'See Financial Data'. Full View sits under Work order lines.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-37 Customer" with one line holding "PR-A2-37 Filter" (description "PR-A2-37 Filter", quantity 4, cost $10.00, sell price $20.00, vendor "PR-A2-37 Vendor"). The line was approved, the filter was ordered, and the line was then set back to "Authorization required". Nothing is received.
- Start on the work order's PO detail page.

**Steps and expected results**

1. Click "Cancel" on the "PR-A2-37 Filter" line.
   - The confirmation opens with "The job still needs these 4" ticked.
2. Confirm the cancellation.
   - The 4 are cancelled on the PO.
3. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
4. Click the "Auth To Order" tab.
   - The tab opens.
5. Type "PR-A2-37" in Search.
   - "No parts match your search." shows: the line is not approved.
6. Open the work order.
   - The work order opens.
7. Click "Approve" on the line.
   - The line shows as approved.
8. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
9. Click the "Auth To Order" tab.
   - The tab opens.
10. Type "PR-A2-37" in Search.
   - The work order group is listed.
11. Expand the work order group.
   - "PR-A2-37 Filter" is listed with quantity 4 and "Order".

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## New · Cancelled units on a declined line are on no Tasks tab

Why: PRD Validation question 74: the declined half of the answer.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Work at one location for the whole test.
- Have a work order for customer "PR-A2-38 Customer" with one line holding "PR-A2-38 Filter" (description "PR-A2-38 Filter", quantity 4, cost $10.00, sell price $20.00, vendor "PR-A2-38 Vendor"). The line was approved, the filter was ordered, and the line was then declined. Nothing is received.
- Start on the work order's PO detail page.

**Steps and expected results**

1. Click "Cancel" on the "PR-A2-38 Filter" line.
   - The confirmation opens with "The job still needs these 4" ticked.
2. Confirm the cancellation.
   - The 4 are cancelled on the PO.
3. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens on the "Requested" tab.
4. Type "PR-A2-38" in Search.
   - "No parts match your search." shows on the Requested tab.
5. Click the "Auth To Order" tab.
   - The tab opens.
6. Type "PR-A2-38" in Search.
   - "No parts match your search." shows.
7. Click the "Receive" tab.
   - The tab opens.
8. Type "PR-A2-38" in Search.
   - "No parts match your search." shows.

AUTOMATION: Not available on Build to test Yet - Last checked 12/24/2026

## Wording only (25 tests)

The preconditions name the General Matrix (Settings → PARTS → Pricing → Matrices) and the Default tier, because Tiered Pricing renamed them on 23 December. Steps and results do not change.

- C10006638 Rotor cost fills the sell price from the matrix and Save quotes it
- C10006639 A typed sell price replaces the matrix price before Save
- C10006987 Quick Receive Add Part adds a line, moves the cursor and prices from the matrix
- C10006993 Quick Receive without See Financial Data saves the cost missing
- C10007028 Receiving a part at a higher cost keeps the line's margin
- C10007030 New sell price is rounded to the cent with half a cent rounding up
- C10007031 A manually overridden price reprices when the cost changes
- C10007032 A part with a Fixed Sell Price keeps its price on a work order
- C10007033 On a Fixed Line Total line only the cost changes at receipt
- C10007034 On a Fixed Labor line the line total changes with the part price
- C10007035 A line received twice at two costs takes the latest price for all
- C10007036 A part with no price gets the matrix price without its freight share
- C10007038 A blank price on an estimate draft is suggested from the matrix
- C10007039 A mistyped cost reprices and the price fix is in the history
- C10007041 A cost typed on a $0.00 inventory line sets Avg Cost and sell price
- C10007042 A filled-in inventory cost can be changed on Receive
- C10007044 Inventory sell price follows the part category's pricing matrix
- C10007045 An inventory part with a Fixed Sell Price keeps its sell price
- C10007049 A filled-in inventory cost can be changed on the bulk receive page
- C10007057 On an invoiced work order a part with no price gets the matrix price
- C10007087 A Quick Receive line saved with no cost is priced by its first cost
- C10007106 Freight shares on stock lines leave cost, Avg Cost and price alone
- C10007967 A $0.00-cost part with no price takes the matrix price at its new cost
- C10007968 A part with no price on a Fixed Line Total line stays without a price
- C10007970 A no-charge line keeps its price while the billable line reprices

## Remove

- C10007735 "Design: Leaving Tasks with unsaved lines shows the designed warning". Question 94: the window follows the PRD (title with a full stop, no subtitle), so the design version is no longer needed. The PRD version is already tested by PR-S1-100 to PR-S1-104.
- C10007746 "Design: Turning a parts switch shows a confirmation line". Question 103: the Settings page keeps saving as today, so the design's extra line is not built. The question before the switch is already tested by PR-TP-A-01 to PR-TP-A-04 (C10007920, C10007921, C10007922, C10007923).
- C10007753 "Design: With picking off, an approved stock part shows Picked". Question 108: the part shows "Received", not the design's "Picked". Tested by PR-INV-005 (C10007541), changed above.
- C10007739 "Design: The numbering switch is labelled Use alternate PO numbering". Question 96: the setting is called "Alternate purchase order numbering", as the PRD says, so the design's other name is not built. Tested by PR-S3-25 (C10006797).
- C10007085 "Invoicing with a pending part cost shows no cost without the permission". Question 116: invoicing without See Financial Data isn't possible, so nobody can reach this screen.
- C10007791 "A job part still Awaiting on a PO closed as fulfilled shows on the Receive tab". Question 118: a PO with a work order can't be closed as fulfilled, so Ammar asked us to remove this test. PR-S15-S19 (C10007790) still covers a PO closed before release.
