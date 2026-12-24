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

## Wording only (26 tests)

The preconditions name the General Matrix (Settings → PARTS → Pricing → Matrices) and the Default tier, because Tiered Pricing renamed them on 23 December. Steps and results do not change.

- C10006638 Rotor cost fills the sell price from the matrix and Save quotes it
- C10006639 A typed sell price replaces the matrix price before Save
- C10006987 Quick Receive Add Part adds a line, moves the cursor and prices from the matrix
- C10006993 Quick Receive without See Financial Data saves the cost missing
- C10006994 A Quick Receive job line without See Financial Data is priced at its first cost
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
