# Ship To: full text of the proposed test changes (22 December 2026)

Nothing here is in TMS yet. PRD "Ship To" version 36. Names like V35-1 are working names; TMS gives the numbers.

# Reworded tests (21)

## C10005540: New Customer closes at once when nothing changed

**Why:** The two "Cancel" steps are removed: these windows have no Cancel button and the PRD no longer names one. Escape and the close X stay.

**Preconditions**

- Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'.

**Steps**

1. Open Customers.
2. Click "New Customer".
3. Press Escape.
4. Click "New Customer".
5. Click the close X in the window's header.

**Expected result**

**Step 1:**

- The customer list opens.

**Step 2:**

- The New Customer window opens.

**Step 3:**

- The New Customer window closes at once, with no question.

**Step 4:**

- The New Customer window opens.

**Step 5:**

- The New Customer window closes at once, with no question.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005542: Edit Customer closes at once when nothing changed

**Why:** The two "Cancel" steps are removed: these windows have no Cancel button and the PRD no longer names one. Escape and the close X stay.

**Preconditions**

- Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'.
- Have a customer created for this test, "ST-S1-17 Shop", in Canada, with Phone "(250) 555-0117" and Notes "Gate code 1717", so the window opens with a formatted phone and notes.

**Steps**

1. Open the customer page of "ST-S1-17 Shop".
2. Click "Edit Customer".
3. Press Escape.
4. Click "Edit Customer".
5. Click the close X in the window's header.

**Expected result**

**Step 1:**

- The customer page opens.

**Step 2:**

- The Edit Customer window opens.

**Step 3:**

- The Edit Customer window closes at once, with no question.

**Step 4:**

- The Edit Customer window opens.

**Step 5:**

- The Edit Customer window closes at once, with no question.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005544: New Work Order closes at once when nothing changed

**Why:** The two "Cancel" steps are removed: these windows have no Cancel button and the PRD no longer names one. Escape and the close X stay.

**Preconditions**

- Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit'.

**Steps**

1. Open Work Orders.
2. Click "New Work Order".
3. Press Escape.
4. Click "New Work Order".
5. Click the close X in the window's header.

**Expected result**

**Step 1:**

- The work order list opens.

**Step 2:**

- The New Work Order window opens.

**Step 3:**

- The New Work Order window closes at once, with no question.

**Step 4:**

- The New Work Order window opens.

**Step 5:**

- The New Work Order window closes at once, with no question.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10006550: Create Invoice can't be used until a Ship To change has saved, then uses it

**Why:** Question 35 (a): the click is no longer remembered; Create Invoice can't be used until the save finishes, then the user clicks it.

**Old title:** Create Invoice right after a Ship To change invoices the new Ship To and tax

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-T1 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-T1 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T1 Yard" (1801 Water Street, Kelowna, British Columbia V1Y 9P1) with Taxes "ST-T1 HST".
- Have a work order for "ST-T1 Shop" created for this test with a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T1).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-T1's Finance tab.
2. Expand the Customer card.
3. Pick "ST-T1 Yard" in the "Ship To" field.
4. Straight away, before the Ship To change finishes saving, try to click "Create Invoice".
5. When "Create Invoice" can be used again, click it.
6. Open the invoice's PDF.
7. Reload the page.
8. Expand the Customer card.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice", the location's tax of $5.00 and a total of $105.00.

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-T1 Yard".

**Step 4:**

- While the change is saving, "Create Invoice" can't be used: the click does nothing and no invoice is created. If the change had already finished saving when you clicked, the invoice is created with "ST-T1 Yard", never with "This customer"; go on to the PDF step.

**Step 5:**

- The invoice is created with "ST-T1 Yard" and its tax "ST-T1 HST": tax $12.00, total $112.00.
- If the invoice itself cannot be created, the app's standard error message shows.

**Step 6:**

- The Ship To box prints "ST-T1 Yard" and "1801 Water Street".
- The tax line is "ST-T1 HST" $12.00 and the total is $112.00.

**Step 7:**

- Work order ST-T1 opens as Invoiced.

**Step 8:**

- The "Ship To" field reads "ST-T1 Yard" and is read-only.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10007804: On a part sale Create Invoice can't be used until a Ship To change has saved

**Why:** Question 35 (a), part sale.

**Old title:** Create Invoice right after a Ship To change on a part sale uses the new Ship To

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-TP-2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-TP-2 Shop", whose own address is 1302 Bernard Avenue, Kelowna, British Columbia V1Y 6N2, with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-2 Yard" (2302 Water Street, Kelowna, British Columbia V1Y 9R2) with Taxes "ST-TP-2 HST".
- Have a part sale for "ST-TP-2 Shop" created for this test with one part sold at $100.00, no fees or discounts, ready to invoice, whose Ship To reads "This customer" (part sale ST-TP-2).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open part sale ST-TP-2.
2. Expand the Customer card.
3. Pick "ST-TP-2 Yard" in the "Ship To" field.
4. Straight away, before the Ship To change finishes saving, try to click "Create Invoice".
5. When "Create Invoice" can be used again, click it.
6. Open the invoice's PDF.

**Expected result**

**Step 1:**

- The part sale shows "Create Invoice", the location's tax of $5.00 and a total of $105.00.

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-TP-2 Yard".

**Step 4:**

- While the change is saving, "Create Invoice" can't be used: the click does nothing and no invoice is created. If the change had already finished saving when you clicked, the invoice is created with "ST-TP-2 Yard", never with "This customer"; go on to the PDF step.

**Step 5:**

- The invoice is created with "ST-TP-2 Yard" and its tax "ST-TP-2 HST": tax $12.00, total $112.00.
- If the invoice itself cannot be created, the app's standard error message shows.

**Step 6:**

- The Ship To box prints "ST-TP-2 Yard" and "2302 Water Street".
- The tax line is "ST-TP-2 HST" $12.00 and the total is $112.00.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10007817: Create Invoice at the top can't be used until a Ship To change has saved

**Why:** Question 35 (a), the button at the top of the work order.

**Old title:** Create Invoice at the top of the work order right after a Ship To change

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-TP-15 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-TP-15 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-15 Yard" (2315 Water Street, Kelowna, British Columbia V1Y 9S3) with Taxes "ST-TP-15 HST".
- Have a work order for "ST-TP-15 Shop" created for this test with a service advisor and a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-TP-15).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-TP-15.
2. Expand the Customer card.
3. Pick "ST-TP-15 Yard" in the "Ship To" field.
4. Straight away, before the Ship To change finishes saving, try to click "Create Invoice" in the bar at the top of the work order.
5. When that "Create Invoice" can be used again, click it.
6. Open the Finance tab.
7. Open the invoice's PDF.

**Expected result**

**Step 1:**

- The bar at the top of the work order shows "Create Invoice".

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-TP-15 Yard".

**Step 4:**

- While the change is saving, "Create Invoice" can't be used: the click does nothing and no invoice is created. If the change had already finished saving when you clicked, the invoice is created with "ST-TP-15 Yard", never with "This customer"; go on to the PDF step.

**Step 5:**

- The invoice is created with the newly picked Ship To.
- If the invoice itself cannot be created, the app's standard error message shows.

**Step 6:**

- The invoice shows tax "ST-TP-15 HST" $12.00 and a total of $112.00, not the location's tax of $5.00.

**Step 7:**

- The Ship To box prints "ST-TP-15 Yard" and "2315 Water Street".

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10006552: The Ship To field can't be used while a pick saves, then takes a second pick

**Why:** Question 35 (a): the field is locked while a pick saves; a second pick is made after it.

**Old title:** Picking two Ship To addresses quickly keeps the last one and its tax

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have two taxes created for this test: "ST-T3 PST" at 7% and "ST-T3 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-T3 Shop", with Taxes on "Default Tax Settings" and two saved Ship To addresses: "ST-T3 Yard" (1803 Water Street, Kelowna, British Columbia V1Y 9P3) with Taxes "ST-T3 PST", and "ST-T3 Depot" (2803 Water Street, Kelowna, British Columbia V1Y 9P4) with Taxes "ST-T3 HST".
- Have an Estimate work order for "ST-T3 Shop" created for this test with a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To reads "This customer" (work order ST-T3).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-T3.
2. Expand the Customer card.
3. Pick "ST-T3 Yard" in the "Ship To" field.
4. Straight away, before that change finishes saving, try to click the "Ship To" field.
5. When the "Ship To" field can be used again, pick "ST-T3 Depot" in it.
6. Open the Finance tab.
7. Reload the page.
8. Expand the Customer card.

**Expected result**

**Step 1:**

- Work order ST-T3 opens.

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-T3 Yard".
- A toast reads "Tax changed to ST-T3 PST (7%)."

**Step 4:**

- While the change is saving, the field can't be used: its list does not open. If the change had already finished saving when you clicked, the list opens; go on to step 5.

**Step 5:**

- The field reads "ST-T3 Depot".
- A toast reads "Tax changed to ST-T3 HST (12%)."

**Step 6:**

- The tax is "ST-T3 HST": $12.00 on $100.00, total $112.00.

**Step 7:**

- Work order ST-T3 opens again.

**Step 8:**

- The "Ship To" field still reads "ST-T3 Depot": the second pick is the one saved.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10006557: Edit Address stays open until the edit has saved, then the new address is used

**Why:** Question 35 (a): the Edit Address window stays open until the edit has saved.

**Old title:** Picking a saved address right after editing it uses the edited address

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have two taxes created for this test: "ST-T8 PST" at 7% and "ST-T8 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-T8 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T8 Yard" (1808 Water Street, Kelowna, British Columbia V1Y 9P9) with Taxes "ST-T8 PST", used by no other work order or part sale, so an edit saves without asking.
- Have an Estimate work order for "ST-T8 Shop" created for this test with a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To reads "This customer" (work order ST-T8).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-T8.
2. Expand the Customer card.
3. Click the "Ship To" field.
4. Click the edit icon of "ST-T8 Yard".
5. Change Address 1 to "2808 Water Street".
6. Change Taxes to "ST-T8 HST".
7. Click "Save".
8. Straight away, when the window closes, click the "Ship To" field.
9. Pick "ST-T8 Yard".
10. Open the Finance tab.
11. Reload the page.
12. Expand the Customer card.

**Expected result**

**Step 1:**

- Work order ST-T8 opens.

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The Ship To list shows "ST-T8 Yard" with an edit icon.

**Step 4:**

- The "Edit Address" window opens with Address 1 "1808 Water Street" and Taxes "ST-T8 PST".

**Step 5:**

- Address 1 reads "2808 Water Street".

**Step 6:**

- Taxes reads "ST-T8 HST".

**Step 7:**

- The Edit Address window stays open until the edit has saved, then closes without asking about other documents. The address can't be picked before that.

**Step 8:**

- The Ship To list opens with "ST-T8 Yard" in it.

**Step 9:**

- The field reads "ST-T8 Yard" and its hint line reads "2808 Water Street, Kelowna".
- A toast reads "Tax changed to ST-T8 HST (12%)."

**Step 10:**

- The tax is "ST-T8 HST": $12.00 on $100.00, total $112.00. It is not "ST-T8 PST" ($7.00).

**Step 11:**

- Work order ST-T8 opens again.

**Step 12:**

- The "Ship To" field still reads "ST-T8 Yard" with the hint line "2808 Water Street, Kelowna": the edited address is the one saved on the work order.
- If the work order could not take the edited address, a message said why.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10006553: Print Work Order can't be used until a Ship To change has saved

**Why:** Question 35 (a): Print Work Order can't be used while the change saves. The invoicing permissions were not needed by any step and are removed.

**Old title:** Print Work Order right after a Ship To change prints the new Ship To

**Preconditions**

- Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit'.
- Have a customer created for this test, "ST-T4 Shop", whose own address is 104 Bernard Avenue, Kelowna, British Columbia V1Y 6N1, with a saved Ship To address "ST-T4 Yard" at 1804 Water Street, Kelowna, British Columbia V1Y 9P5.
- Have an Estimate work order for "ST-T4 Shop" created for this test whose Ship To reads "This customer" (work order ST-T4).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-T4.
2. Expand the Customer card.
3. Pick "ST-T4 Yard" in the "Ship To" field.
4. Straight away, before the Ship To change finishes saving, open the work order's menu.
5. When "Print Work Order" can be used, click it.

**Expected result**

**Step 1:**

- Work order ST-T4 opens.

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-T4 Yard".

**Step 4:**

- While the change is saving, "Print Work Order" can't be used. If the change had already finished saving, it can be used; go on to step 5.

**Step 5:**

- The printout shows a "Ship To" row after Company with the address of "ST-T4 Yard" on one line: 1804 Water Street, Kelowna, British Columbia V1Y 9P5.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10007815: Edit Address keeps a saved Default Tax Settings and shows only the hint

**Why:** Question 37 (a): the case expected the opposite (the tax pre-selected) and was on hold; it now expects the saved choice kept, and the hold is lifted.

**Old title:** Edit Address on a no-tax saved address pre-selects the tax used before there

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.
- Have a tax created for this test, "ST-TP-13 HST" at 12%.
- Have a customer created for this test, "ST-TP-13 Shop", with a saved Ship To address "ST-TP-13 Yard" at 1313 Water Street, Kelowna, British Columbia V1Y 9S1, with Taxes on "Default Tax Settings".
- Have another customer created for this test, "ST-TP-13 Other", with an Estimate work order whose Ship To is a one-off address at 2313 Water Street, Kelowna, British Columbia V1Y 9S2 with Taxes "ST-TP-13 HST".

**Steps**

1. Open the customer page of "ST-TP-13 Shop".
2. Click "Edit Customer".
3. Click the "Ship To" field.
4. Click the edit icon of "ST-TP-13 Yard".
5. Change Address 1 to "2313 Water Street".
6. Change ZIP/Postal Code to "V1Y 9S2".
7. Click in Contact Phone.

**Expected result**

**Step 1:**

- The customer page opens.

**Step 2:**

- The Edit Customer window opens.

**Step 3:**

- The Ship To list opens.

**Step 4:**

- The Edit Address window opens with Taxes on "Default Tax Settings".

**Step 5:**

- Address 1 reads "2313 Water Street".

**Step 6:**

- ZIP/Postal Code reads "V1Y 9S2".

**Step 7:**

- Taxes still reads "Default Tax Settings": the saved choice is kept.
- Under Taxes a gray hint reads "Used before in V1Y 9S2: ST-TP-13 HST (12%)".

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10007807: A Ship To tax can be deleted straight after its only work order is deleted

**Why:** Question 38 (a): "straight away" is now the rule and a build change. The case now opens the taxes straight after the delete and really deletes the tax.

**Old title:** Deleting the only work order that uses a Ship To tax frees the tax

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Work orders → Delete' and 'App Settings' (to reach Settings → Taxes).
- Have a tax created for this test, "ST-TP-5 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-TP-5 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-TP-5 Yard" (1305 Gordon Drive, Kelowna, British Columbia V1Y 9R5) with Taxes "ST-TP-5 HST".
- Have an Estimate work order for "ST-TP-5 Shop" created for this test whose Ship To is "ST-TP-5 Yard" (work order ST-TP-5).
- No other work order or part sale uses "ST-TP-5 HST".

**Steps**

1. Open Settings → Taxes.
2. Click "ST-TP-5 HST".
3. Click the close X of the Edit Tax window.
4. Open work order ST-TP-5.
5. Click "Delete Work Order" in the work order's menu.
6. Confirm the delete.
7. Straight away, open Settings → Taxes.
8. Click "ST-TP-5 HST".
9. Click "Delete".

**Expected result**

**Step 1:**

- "ST-TP-5 HST" is listed.

**Step 2:**

- The "Edit Tax" window opens and its "Delete" button is greyed out: the open work order's Ship To uses the tax.

**Step 3:**

- The Edit Tax window closes and "ST-TP-5 HST" is still listed.

**Step 4:**

- Work order ST-TP-5 opens.

**Step 5:**

- The delete confirmation shows.

**Step 6:**

- The work order is deleted and the work order list shows.

**Step 7:**

- "ST-TP-5 HST" is listed.

**Step 8:**

- The "Edit Tax" window opens and its "Delete" button can be clicked straight away (it is not greyed out): no open document uses the tax any more.

**Step 9:**

- The tax is deleted and is no longer listed.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10006551: A discount above the subtotal still invoices the Ship To just picked

**Why:** Question 35 (a). The old steps picked a Ship To while the discount window was opening. On the Ship To site a person cannot do that: the field is locked from the click on, and the window covers it. The case now does what a user can do, and the "Continue waits" rule moves to a developer check (V35-9).

**Old title:** Changing the Ship To as the discount warning opens still creates the invoice

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-T2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-T2 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T2 Yard" (1802 Water Street, Kelowna, British Columbia V1Y 9P2) with Taxes "ST-T2 HST".
- Have a work order for "ST-T2 Shop" created for this test with one line carrying one part sold at $100.00, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T2).
- Work order ST-T2 has a work order discount of $150.00, larger than its $100.00 subtotal: from the work order's menu, "Add Work Order Fee / Discount", Type "Discount", Calculation type "Flat Amount", Amount 150.00, then "Add Discount".
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-T2's Finance tab.
2. Expand the Customer card.
3. Pick "ST-T2 Yard" in the "Ship To" field.
4. Straight away, click "Create Invoice".
5. If "Create Invoice" could not be used, click it again once the "Ship To" field can be used.
6. Click "Continue" in the "Discount exceeds subtotal" window.
7. Open the invoice's PDF.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice".

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-T2 Yard".

**Step 4:**

- While the Ship To change is saving, "Create Invoice" can't be used and no invoice is created. If the change had already saved, the "Discount exceeds subtotal" window opens.

**Step 5:**

- The "Discount exceeds subtotal" window is open.

**Step 6:**

- The window closes and one invoice is created with "ST-T2 Yard" and its tax "ST-T2 HST".

**Step 7:**

- The Ship To box prints "ST-T2 Yard" and "1802 Water Street".
- The tax line names "ST-T2 HST".

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005761: In Canada an invoice reaches QuickBooks with its Ship To address

**Why:** Names the country, so the tester knows a Canadian company is meant. What is checked does not change. The US has its own case.

**Old title:** An invoice reaches QuickBooks with the Ship To as its shipping address

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-S13-1 Shop", with a saved Ship To address "ST-S13-1 Yard" at 1301 Ellis Street, Address 2 "Gate 3", Kelowna, British Columbia V1Y 8F1, Canada.
- Have a work order for "ST-S13-1 Shop" created for this test with Ship To "ST-S13-1 Yard", Complete and ready to invoice (work order ST-S13-1).

**Steps**

1. Open work order ST-S13-1's Finance tab.
2. Click "Create Invoice".
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice".

**Step 2:**

- The invoice is created; note its number, tax and total.

**Step 3:**

- Its "Shipping to" box reads "1301 Ellis Street", "Gate 3", "Kelowna British Columbia", "V1Y 8F1", with the province's full name. QuickBooks does not print the country of a Canadian address.
- Its tax and total equal the ones noted in step 2.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005762: In Canada QuickBooks gets ShopView's own tax whatever the Ship To

**Why:** Names the country, so the tester knows a Canadian company is meant. What is checked does not change. The US has its own case.

**Old title:** QuickBooks gets ShopView's own tax whatever the Ship To

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-S13-2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a 12% tax on Administration → QuickBooks → Taxes.
- Have a customer created for this test, "ST-S13-2 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-2 Spokane Yard" at 1302 Division Street, Spokane, Washington 99202, United States, with Taxes "ST-S13-2 HST".
- Have a work order for "ST-S13-2 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, Ship To "ST-S13-2 Spokane Yard", Complete and ready to invoice (work order ST-S13-2).

**Steps**

1. Open work order ST-S13-2's Finance tab.
2. Click "Create Invoice".
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The estimate shows tax $12.00 and total $112.00.

**Step 2:**

- The invoice is created with tax $12.00 and total $112.00.

**Step 3:**

- Its tax amount is $12.00 and its total $112.00, the same as ShopView's.
- Its tax code is the one "ST-S13-2 HST" is matched to; the US shipping address did not change it.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005763: In Canada a credit for an invoice with a Ship To reaches QuickBooks

**Why:** Names the country. The shipping address moves to its own check for a developer or automation, because QuickBooks never shows it on a credit memo: a tester would have marked this test Failed for something that did arrive.

**Old title:** A credit memo reaches QuickBooks with its invoice's Ship To

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a customer created for this test, "ST-S13-3 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-3 Yard" at 1303 Ellis Street, Kelowna, British Columbia V1Y 8F3, Canada.
- Have a work order for "ST-S13-3 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-S13-3 Yard", invoiced and sent to QuickBooks (work order ST-S13-3).
- QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts.

**Steps**

1. Open work order ST-S13-3's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Store Credit" with the whole part returned.
4. Type the reason "ST-S13-3 part returned".
5. Click "Issue Credit".
6. In QuickBooks, open the credit memo with that number.

**Expected result**

**Step 1:**

- The invoice shows tax $5.00 and total $105.00.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows total $105.00.

**Step 4:**

- The reason shows.

**Step 5:**

- The credit is created; note its number.

**Step 6:**

- Its tax is $5.00 and its total $105.00, the same as ShopView's.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005764: In Canada a part sale credit with a Ship To reaches QuickBooks

**Why:** Names the country. The shipping address moves to its own check for a developer or automation, because QuickBooks never shows it on a credit memo: a tester would have marked this test Failed for something that did arrive.

**Old title:** A part sale credit reaches QuickBooks with its invoice's Ship To

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a customer created for this test, "ST-S13-4 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-4 Drop Ship Location" at 422 Macaw Avenue, Vancouver, British Columbia V5K 8F4, Canada.
- Have a part sale for "ST-S13-4 Shop" created for this test with one part sold at $100.00, whose Ship To is "ST-S13-4 Drop Ship Location", invoiced and sent to QuickBooks (part sale ST-S13-4).
- QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts.

**Steps**

1. Open part sale ST-S13-4's Finance tab.
2. Click "Issue Credit" in the part sale's ⋮ menu.
3. Choose "Issue Store Credit" with the whole part returned.
4. Type the reason "ST-S13-4 part returned".
5. Click "Issue Credit".
6. In QuickBooks, open the credit memo with that number.

**Expected result**

**Step 1:**

- The part sale shows tax $5.00 and total $105.00.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows total $105.00.

**Step 4:**

- The reason shows.

**Step 5:**

- The credit is created; note its number.

**Step 6:**

- Its tax is $5.00 and its total $105.00, the same as ShopView's.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005765: In Canada the refund of a credit sends no Ship To address of its own

**Why:** The old case asked for a "refund receipt" with the credit's number. For a new credit the app no longer sends one: QuickBooks gets the credit memo and a cheque for the refund (seen on staging today, credit CM-4926). A tester would have found nothing to open.

**Old title:** A credit refunded as a refund receipt has no shipping address

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-S13-5 Shop", with a saved Ship To address "ST-S13-5 Yard" at 1305 Ellis Street, Kelowna, British Columbia V1Y 8F5, Canada.
- Have a work order for "ST-S13-5 Shop" created for this test with Ship To "ST-S13-5 Yard", invoiced, paid and sent to QuickBooks, with one part that can be credited (work order ST-S13-5).
- QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts.

**Steps**

1. Open work order ST-S13-5's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Refund" with the whole part returned.
4. Choose the payment method "Cash".
5. Type the reason "ST-S13-5 part returned".
6. Click "Issue Credit".
7. In QuickBooks, open the credit memo with that number.
8. In QuickBooks, open that customer's cheque for the refund.

**Expected result**

**Step 1:**

- The invoice shows as paid.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows the credit's total; note it.

**Step 4:**

- "Cash" is selected.

**Step 5:**

- The reason shows.

**Step 6:**

- The credit is created and refunded; note its number.

**Step 7:**

- Its total equals the one noted in step 3.

**Step 8:**

- The cheque is for the total noted in step 3.
- It shows no Ship To address, as a refund does before Ship To.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005766: In Canada an invoice with This customer sends no shipping address

**Why:** Names the country, so the tester knows a Canadian company is meant. What is checked does not change. The US has its own case.

**Old title:** An invoice with This customer sends no shipping address

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-S13-6 Shop", linked to a QuickBooks customer that has no shipping address of its own.
- Have a work order for "ST-S13-6 Shop" created for this test with Ship To "This customer", Complete and ready to invoice (work order ST-S13-6).

**Steps**

1. Open work order ST-S13-6's Finance tab.
2. Click "Create Invoice".
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice".

**Step 2:**

- The invoice is created; note its number and total.

**Step 3:**

- Its "Shipping to" box is empty.
- Its total equals the ShopView total noted in step 2, so the invoice did sync.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005770: In Canada a part sale invoice reaches QuickBooks with its Ship To

**Why:** Names the country, so the tester knows a Canadian company is meant. What is checked does not change. The US has its own case.

**Old title:** A part sale invoice reaches QuickBooks with its Ship To

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-S13-10 Shop", with a saved Ship To address "ST-S13-10 Drop Ship Location" at 422 Macaw Avenue, Vancouver, British Columbia V5K 9F1, Canada.
- Have a part sale for "ST-S13-10 Shop" created for this test with Ship To "ST-S13-10 Drop Ship Location", ready to invoice (part sale ST-S13-10).

**Steps**

1. Open part sale ST-S13-10's Finance tab.
2. Invoice part sale ST-S13-10.
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The part sale is ready to invoice.

**Step 2:**

- The invoice is created; note its number.

**Step 3:**

- Its "Shipping to" box reads "422 Macaw Avenue", "Vancouver British Columbia", "V5K 9F1", with the province's full name. QuickBooks does not print the country of a Canadian address.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005767: In the US QuickBooks keeps ShopView's tax total and only splits it

**Why:** Names the US, gives a real address, and says which QuickBooks report shows the tax agencies: the invoice itself never shows them.

**Old title:** With Automated Sales Tax QuickBooks keeps ShopView's tax total

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- That QuickBooks company has Automated Sales Tax on: its Sales Tax page shows no set-up steps left to do.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-S13-7 Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a tax on Administration → QuickBooks → Taxes.
- Have a customer created for this test, "ST-S13-7 Shop", with a saved Ship To address "ST-S13-7 Yard" at 1 Frank H Ogawa Plaza, Oakland, California 94612, United States, with Taxes "ST-S13-7 Tax".
- California is a state where that QuickBooks company collects tax: its Sales Tax page lists California.
- Have a work order for "ST-S13-7 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-S13-7 Yard", Complete and ready to invoice (work order ST-S13-7).
- Nobody else may send invoices to that QuickBooks company during this test: it compares a report before and after one invoice.

**Steps**

1. In QuickBooks, type "Sales tax liability" in the search box at the top and open the "Sales Tax Liability Report" for this year to date.
2. In ShopView, open work order ST-S13-7's Finance tab.
3. Click "Create Invoice".
4. In QuickBooks, open the invoice with that number.
5. Open the "Sales Tax Liability Report" again for this year to date.

**Expected result**

**Step 1:**

- The report opens; note the total for each state's tax agency.

**Step 2:**

- The estimate shows tax $12.00 and total $112.00.

**Step 3:**

- The invoice is created; note its number.

**Step 4:**

- Its sales tax is $12.00 and its total $112.00, the same as ShopView's.

**Step 5:**

- The total for California's tax agency is $12.00 more than in step 1, and every other agency's total is unchanged: QuickBooks only splits ShopView's tax across the agencies of the shipping address.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## C10005768: In a US state with no tax collected ShopView's tax total stays

**Why:** Names the US, gives a real address, and says which QuickBooks report shows the tax agencies: the invoice itself never shows them.

**Old title:** A Ship To where QuickBooks collects no tax keeps the total as Out of scope

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- That QuickBooks company has Automated Sales Tax on: its Sales Tax page shows no set-up steps left to do.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-S13-8 Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a tax on Administration → QuickBooks → Taxes.
- Have a customer created for this test, "ST-S13-8 Shop", with a saved Ship To address "ST-S13-8 Yard" at 301 West 2nd Street, Austin, Texas 78701, United States, with Taxes "ST-S13-8 Tax".
- Texas is a state where that QuickBooks company does not collect tax: its Sales Tax page does not list Texas.
- Have a work order for "ST-S13-8 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-S13-8 Yard", Complete and ready to invoice (work order ST-S13-8).
- Nobody else may send invoices to that QuickBooks company during this test: it compares a report before and after one invoice.

**Steps**

1. In QuickBooks, type "Sales tax liability" in the search box at the top and open the "Sales Tax Liability Report" for this year to date.
2. In ShopView, open work order ST-S13-8's Finance tab.
3. Click "Create Invoice".
4. In QuickBooks, open the invoice with that number.
5. Open the "Sales Tax Liability Report" again for this year to date.

**Expected result**

**Step 1:**

- The report opens; note the total for each state's tax agency.

**Step 2:**

- The estimate shows tax $12.00 and total $112.00.

**Step 3:**

- The invoice is created; note its number.

**Step 4:**

- Its sales tax is $12.00 and its total $112.00, the same as ShopView's.

**Step 5:**

- Every state agency's total is the one noted in step 1: the $12.00 is not filed under any state where the company collects tax.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

# New tests a tester can run (29)

## V35-1: Reversing an invoice whose Ship To tax was deleted falls back quietly

**Why:** PRD review question 12 (a), 22 Dec: new rule for Reverse. We cover Reopen after a deleted tax, not Reverse.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data', 'View History Logs' and 'App Settings' (to reach Settings → Taxes).
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-V35-1 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-1 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-1 Yard" (3501 Gordon Drive, Kelowna, British Columbia V1Y 9T1) with Taxes "ST-V35-1 HST".
- Have a work order for "ST-V35-1 Shop" created for this test with a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To is "ST-V35-1 Yard", invoiced, with no payment, deposit or credit applied (so Reverse is allowed) (work order ST-V35-1).
- No other work order or part sale uses "ST-V35-1 HST".

**Steps**

1. Open work order ST-V35-1's Finance tab.
2. Open Settings → Taxes.
3. Click "ST-V35-1 HST".
4. Click "Delete".
5. Open work order ST-V35-1's Finance tab.
6. Reverse the invoice.
7. Expand the Customer card.
8. Open the Work Order Log from the work order's menu.

**Expected result**

**Step 1:**

- The invoice shows the tax "ST-V35-1 HST" at $12.00 and a total of $112.00.

**Step 2:**

- "ST-V35-1 HST" is listed.

**Step 3:**

- The "Edit Tax" window opens and its "Delete" button can be clicked.

**Step 4:**

- The tax is deleted and is no longer listed.

**Step 5:**

- The invoice still shows the tax "ST-V35-1 HST" at $12.00 and a total of $112.00.

**Step 6:**

- The work order is open again.
- The tax is the location's tax: $5.00 on $100.00, total $105.00.
- No message about the tax shows: no "Tax changed" toast and no other message.

**Step 7:**

- The "Ship To" field still reads "ST-V35-1 Yard".

**Step 8:**

- The log shows the reversed invoice, with no tax change entry and no other entry about the deleted tax.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-2: Deleting one of two work orders on a Ship To tax keeps the tax in use

**Why:** Question 38 is a build change to when a tax counts as in use. This guards the other side: one open work order left still blocks the delete.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Work orders → Delete' and 'App Settings' (to reach Settings → Taxes).
- Have a tax created for this test, "ST-V35-2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-2 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-2 Yard" (3502 Gordon Drive, Kelowna, British Columbia V1Y 9T2) with Taxes "ST-V35-2 HST".
- Have two Estimate work orders for "ST-V35-2 Shop" created for this test, both with Ship To "ST-V35-2 Yard" (work orders ST-V35-2-1 and ST-V35-2-2).
- No other work order or part sale uses "ST-V35-2 HST".

**Steps**

1. Open work order ST-V35-2-1.
2. Click "Delete Work Order" in the work order's menu.
3. Confirm the delete.
4. Straight away, open Settings → Taxes.
5. Click "ST-V35-2 HST".

**Expected result**

**Step 1:**

- Work order ST-V35-2-1 opens.

**Step 2:**

- The delete confirmation shows.

**Step 3:**

- The work order is deleted and the work order list shows.

**Step 4:**

- "ST-V35-2 HST" is listed.

**Step 5:**

- The "Edit Tax" window opens and its "Delete" button is greyed out: open work order ST-V35-2-2 still uses the tax.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-3: Picking This customer on the only work order frees its Ship To tax

**Why:** S9-E1 now says "Once no Open document uses it"; deleting the work order is only the example. Changing its Ship To is the everyday way, and no case covered it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit' and 'App Settings' (to reach Settings → Taxes).
- Have a tax created for this test, "ST-V35-3 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-3 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-3 Yard" (3503 Gordon Drive, Kelowna, British Columbia V1Y 9T3) with Taxes "ST-V35-3 HST".
- Have an Estimate work order for "ST-V35-3 Shop" created for this test whose Ship To is "ST-V35-3 Yard" (work order ST-V35-3).
- No other work order or part sale uses "ST-V35-3 HST".

**Steps**

1. Open work order ST-V35-3.
2. Expand the Customer card.
3. Pick "This customer" in the "Ship To" field.
4. Open Settings → Taxes.
5. Click "ST-V35-3 HST".
6. Click "Delete".

**Expected result**

**Step 1:**

- Work order ST-V35-3 opens.

**Step 2:**

- The "Ship To" field reads "ST-V35-3 Yard".

**Step 3:**

- The field reads "This customer".

**Step 4:**

- "ST-V35-3 HST" is listed.

**Step 5:**

- The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out): no open document uses the tax any more.

**Step 6:**

- The tax is deleted and is no longer listed.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-6: A credit whose Ship To equals its Credit To address prints no Ship To

**Why:** PRD review wording fix, now a rule in v34: a credit's Ship To is compared with its Credit To. No credit case checked an equal address.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Use a location whose invoices use the modern document design.
- Have a customer created for this test, "ST-V35-6 Shop", whose own address is 3506 Ellis Street, Kelowna, British Columbia V1Y 1Z6, Canada.
- Have another customer created for this test, "ST-V35-6 Payer", whose own address is 4506 Water Street, Kelowna, British Columbia V1Y 6Z6, Canada.
- Have a work order for "ST-V35-6 Shop" created for this test with Bill To "ST-V35-6 Payer" and a one-off Ship To "ST-V35-6 Payer Site" at 4506 Water Street, Kelowna, British Columbia V1Y 6Z6, invoiced, with one part that can be credited (work order ST-V35-6).

**Steps**

1. Open work order ST-V35-6's Finance tab.
2. Issue a credit for the part from the invoice's menu.
3. Open the credit memo's PDF.

**Expected result**

**Step 1:**

- The invoice shows.

**Step 2:**

- A credit memo is created.

**Step 3:**

- The Credit To block prints "ST-V35-6 Payer" and "4506 Water Street".
- No Ship To block prints: the Ship To is the same address as Credit To.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-7: A credit billed to another payer still prints the shop's own Ship To address

**Why:** The other half of the same new rule: an address hidden on the invoice prints on the credit when it differs from Credit To.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Use a location whose invoices use the modern document design.
- Have a customer created for this test, "ST-V35-7 Shop", whose own address is 3507 Ellis Street, Kelowna, British Columbia V1Y 1Z7, Canada.
- Have another customer created for this test, "ST-V35-7 Payer", whose own address is 4507 Water Street, Kelowna, British Columbia V1Y 6Z7, Canada.
- Have a work order for "ST-V35-7 Shop" created for this test with Bill To "ST-V35-7 Payer" and a one-off Ship To "ST-V35-7 Own Site" at 3507 Ellis Street, Kelowna, British Columbia V1Y 1Z7 (the shop's own address, kept with "Keep This Address" when the app asked), invoiced, with one part that can be credited (work order ST-V35-7).

**Steps**

1. Open work order ST-V35-7's Finance tab.
2. Open the invoice's PDF.
3. Issue a credit for the part from the invoice's menu.
4. Open the credit memo's PDF.

**Expected result**

**Step 1:**

- The invoice shows.

**Step 2:**

- No Ship To box and no Ship To banner prints: the Ship To is the same address as the Customer block.

**Step 3:**

- A credit memo is created.

**Step 4:**

- The Credit To block prints "ST-V35-7 Payer" and "4507 Water Street".
- Beside it a Ship To block prints "ST-V35-7 Own Site" and "3507 Ellis Street": it differs from Credit To, and a credit prints no Customer block.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-8: Changing a work order's customer through the Public API resets its Ship To

**Why:** PRD review wording fix, now in the rule: changing the customer through the Public API resets the Ship To like any customer change. No case covered it.

**Preconditions**

- You have a Public API key for the organization, the Public API documentation, and a REST client (for example Postman) to send requests.
- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data' (to check the work order in the app).
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have two taxes created for this test: "ST-V35-8 PST" at 7% and "ST-V35-8 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-8 First Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-8 First Yard" (3508 Quorlan Way, Kelowna, British Columbia V1Y 9K8) with Taxes "ST-V35-8 PST".
- Have another customer created for this test, "ST-V35-8 Second Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-8 Second Yard" (4508 Quorlan Way, Kelowna, British Columbia V1Y 9K9) with Taxes "ST-V35-8 HST", set as its default Ship To; note the customer's id.
- Have an Estimate work order for "ST-V35-8 First Shop" created for this test with a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To is "ST-V35-8 First Yard" (work order ST-V35-8).

**Steps**

1. Send the Public API request that updates a work order, changing the customer of work order ST-V35-8 to "ST-V35-8 Second Shop".
2. In the app, open work order ST-V35-8.
3. Expand the Customer card.
4. Open the Finance tab.

**Expected result**

**Step 1:**

- The request is accepted and the response names "ST-V35-8 Second Shop".
- No field in the response is named for a Ship To, and "Quorlan" does not appear in it.

**Step 2:**

- Work order ST-V35-8 opens with customer "ST-V35-8 Second Shop".

**Step 3:**

- The "Ship To" field reads "ST-V35-8 Second Yard", the new customer's default. It no longer reads "ST-V35-8 First Yard".

**Step 4:**

- The tax is "ST-V35-8 HST": $12.00 on $100.00, total $112.00.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-11: With no internet, Create Invoice after a Ship To change says why

**Why:** Question 36 (a): Chris agreed a test that turns the internet off. Held on question 40: the PRD says both that Create Invoice can't be used and that it shows this message.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Have a tax created for this test, "ST-V35-11 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-11 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-11 Yard" (3511 Water Street, Kelowna, British Columbia V1Y 9S7) with Taxes "ST-V35-11 HST".
- Have a work order for "ST-V35-11 Shop" created for this test with a line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-V35-11).

**Steps**

1. Open work order ST-V35-11's Finance tab.
2. Expand the Customer card.
3. Turn off your computer's internet connection (for example, turn Wi-Fi off).
4. Pick "ST-V35-11 Yard" in the "Ship To" field.
5. Click "Create Invoice".
6. Turn the internet connection back on.
7. Reload the page.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice".

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The computer is offline.

**Step 4:**

- The Ship To change cannot save yet: it waits for the connection.

**Step 5:**

- No invoice is created.
- The message reads "Invoice not created. The Ship To change is waiting for a connection."

**Step 6:**

- The computer is online again.

**Step 7:**

- Work order ST-V35-11 is not invoiced: "Create Invoice" still shows.

AUTOMATION: HOLD - waiting for the product owner's answer to Ship To question 40 (when the two messages show)

---

## V35-13: Create invoice in the work order's menu uses the Ship To just picked

**Why:** The menu on an unfinished work order is a fourth way to Create Invoice, found while reading labels. No case covered it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Make sure "Require Review Before Completion" is off in Settings → Work Orders (it applies to the whole organization; turn it back on after the test if it was on).
- Have a tax created for this test, "ST-V35-13 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-13 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-13 Yard" (3513 Water Street, Kelowna, British Columbia V1Y 9S5) with Taxes "ST-V35-13 HST".
- Have a work order for "ST-V35-13 Shop" created for this test whose one line is Approved and carries one part sold at $100.00, already picked, with its tech story written and nothing else left to finish (the unit has its VIN and mileage), and a contact on the work order, whose Ship To reads "This customer" (work order ST-V35-13).
- This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.

**Steps**

1. Open work order ST-V35-13.
2. Expand the Customer card.
3. Pick "ST-V35-13 Yard" in the "Ship To" field.
4. Straight away, open the work order's ⋮ menu (top right).
5. Straight away, click "Create invoice".
6. If "Create invoice" could not be used, click it again from the menu once the "Ship To" field can be used.
7. If a window opens to finish the line first, fill in what it asks and finish it.
8. Open the invoice's PDF.

**Expected result**

**Step 1:**

- Work order ST-V35-13 opens.

**Step 2:**

- The "Ship To" field reads "This customer".

**Step 3:**

- The field reads "ST-V35-13 Yard".

**Step 4:**

- The menu lists "Create invoice".

**Step 5:**

- While the Ship To change is saving, "Create invoice" can't be used and no invoice is created.

**Step 6:**

- The menu item takes the click and the work order goes on to its invoice.

**Step 7:**

- One invoice is created with "ST-V35-13 Yard" and its tax "ST-V35-13 HST": tax $12.00, total $112.00.

**Step 8:**

- The Ship To box prints "ST-V35-13 Yard" and "3513 Water Street".
- The total is $112.00.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-14: A Ship To tax can be deleted straight after its only part sale is deleted

**Why:** Question 38 (a) covers every open document. Only the work order side had a case.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Part sales → Create & Edit', 'Part sales → Delete' and 'App Settings' (to reach Settings → Taxes).
- Have a tax created for this test, "ST-V35-14 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-14 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-14 Yard" (3514 Gordon Drive, Kelowna, British Columbia V1Y 9T4) with Taxes "ST-V35-14 HST".
- Have an Estimate part sale for "ST-V35-14 Shop" created for this test whose Ship To is "ST-V35-14 Yard" (part sale ST-V35-14).
- No other work order or part sale uses "ST-V35-14 HST".

**Steps**

1. Open Settings → Taxes.
2. Click "ST-V35-14 HST".
3. Click the close X of the Edit Tax window.
4. Open part sale ST-V35-14.
5. Click "Delete Part Sale" in the part sale's ⋮ menu.
6. Confirm the delete.
7. Straight away, open Settings → Taxes.
8. Click "ST-V35-14 HST".
9. Click "Delete".

**Expected result**

**Step 1:**

- "ST-V35-14 HST" is listed.

**Step 2:**

- The "Edit Tax" window opens and its "Delete" button is greyed out: the open part sale's Ship To uses the tax.

**Step 3:**

- The Edit Tax window closes.

**Step 4:**

- Part sale ST-V35-14 opens.

**Step 5:**

- The delete confirmation shows.

**Step 6:**

- The part sale is deleted.

**Step 7:**

- "ST-V35-14 HST" is listed.

**Step 8:**

- The "Edit Tax" window opens and its "Delete" button can be clicked straight away (it is not greyed out): no open document uses the tax any more.

**Step 9:**

- The tax is deleted and is no longer listed.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-15: In history an older version with no customer address uses the current one

**Why:** Question 39 (a): new sentence in S5-N2 and a build change. The existing case only covers versions that hold the address.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.
- Have a customer created for this test, "ST-V35-15 Shop", saved with only its name, so it has no address yet.
- Have an Estimate work order for "ST-V35-15 Shop" created for this test whose Ship To is a one-off address "ST-V35-15 Site" at 3515 Ellis Street, Kelowna, British Columbia V1Y 1Z5, Canada (work order ST-V35-15).
- After the Ship To was set, a line was added to work order ST-V35-15, so it has an earlier version made while the customer had no address.

**Steps**

1. Open work order ST-V35-15.
2. Click the History tab.
3. Click the row for the version made just after the Ship To was set.
4. Expand the Customer card.
5. In the customer's Edit Customer window, fill in the customer's own address: 3515 Ellis Street, Kelowna, British Columbia V1Y 1Z5, Canada.
6. Click "Save".
7. In work order ST-V35-15's History tab, click that row again.
8. Expand the Customer card.

**Expected result**

**Step 1:**

- Work order ST-V35-15 opens.

**Step 2:**

- The history list shows.

**Step 3:**

- That version opens in history mode.

**Step 4:**

- The card shows a read-only "Ship To" field reading "ST-V35-15 Site": the customer has no address yet, so it differs.

**Step 5:**

- The address fields hold the typed address.

**Step 6:**

- The customer is saved with that address.

**Step 7:**

- That version opens in history mode.

**Step 8:**

- The card shows "Bill To" but no "Ship To" field: this version holds no customer address, so the address the customer has now counts, and the Ship To is that same address.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US1: In the US an invoice reaches QuickBooks with its Ship To address

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-US1 Shop", with a saved Ship To address "ST-US1 Yard" at 2 Frank H Ogawa Plaza, Address 2 "Suite 300", Oakland, California 94612, United States.
- Have a work order for "ST-US1 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-US1 Yard", Complete and ready to invoice (work order ST-US1).

**Steps**

1. Open work order ST-US1's Finance tab.
2. Click "Create Invoice".
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice".

**Step 2:**

- The invoice is created; note its number, tax and total.

**Step 3:**

- Its "Ship to" box reads "2 Frank H Ogawa Plaza", then "Suite 300", then "Oakland, California 94612 USA", with the state's full name.
- Its tax and total equal the ones noted in step 2.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US2: In the US a credit for an invoice with a Ship To reaches QuickBooks

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-US2 Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a tax on Administration → QuickBooks → Taxes.
- Have a customer created for this test, "ST-US2 Shop", with a saved Ship To address "ST-US2 Yard" at 3 Frank H Ogawa Plaza, Oakland, California 94612, United States, with Taxes "ST-US2 Tax".
- Have a work order for "ST-US2 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-US2 Yard", invoiced and sent to QuickBooks, with that part free to be credited (work order ST-US2).
- QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts.

**Steps**

1. Open work order ST-US2's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Store Credit" with the whole part returned.
4. Type the reason "ST-US2 part returned".
5. Click "Issue Credit".
6. In QuickBooks, open the credit memo with that number.

**Expected result**

**Step 1:**

- The invoice shows tax $12.00 and total $112.00.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows total $112.00.

**Step 4:**

- The reason shows.

**Step 5:**

- The credit is created; note its number.

**Step 6:**

- Its tax is $12.00 and its total $112.00, the same as ShopView's.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US3: In the US a part sale credit with a Ship To reaches QuickBooks

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-US3 Shop", with a saved Ship To address "ST-US3 Yard" at 4 Frank H Ogawa Plaza, Oakland, California 94612, United States.
- Have a part sale for "ST-US3 Shop" created for this test with Ship To "ST-US3 Yard", invoiced and sent to QuickBooks, with one part that can be credited (part sale ST-US3).
- QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts.

**Steps**

1. Open part sale ST-US3's Finance tab.
2. Click "Issue Credit" in the part sale's ⋮ menu.
3. Choose "Issue Store Credit" with the whole part returned.
4. Type the reason "ST-US3 part returned".
5. Click "Issue Credit".
6. In QuickBooks, open the credit memo with that number.

**Expected result**

**Step 1:**

- The invoice shows.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows the credit's total; note it.

**Step 4:**

- The reason shows.

**Step 5:**

- The credit is created; note its number.

**Step 6:**

- Its total equals the one noted in step 3.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US4: In the US the refund of a credit sends no Ship To address of its own

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-US4 Shop", with a saved Ship To address "ST-US4 Yard" at 5 Frank H Ogawa Plaza, Oakland, California 94612, United States.
- Have a work order for "ST-US4 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-US4 Yard", invoiced, paid and sent to QuickBooks, with that part free to be credited (work order ST-US4).
- QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts. If QuickBooks also lists a $0.00 credit memo whose number ends in "TX1", leave it: it is a tax adjustment.

**Steps**

1. Open work order ST-US4's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Refund" with the whole part returned.
4. Choose the payment method "Cash".
5. Type the reason "ST-US4 part returned".
6. Click "Issue Credit".
7. In QuickBooks, open the credit memo with that number.
8. In QuickBooks, open that customer's check for the refund.

**Expected result**

**Step 1:**

- The invoice shows as paid.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows the credit's total; note it.

**Step 4:**

- "Cash" is selected.

**Step 5:**

- The reason shows.

**Step 6:**

- The credit is created and refunded; note its number.

**Step 7:**

- Its total equals the one noted in step 3.

**Step 8:**

- The check is for the total noted in step 3.
- It shows no Ship To address, as a refund does before Ship To.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US5: In the US an invoice with This customer keeps ShopView's tax total

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- That QuickBooks company has Automated Sales Tax on: its Sales Tax page shows no set-up steps left to do.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a customer created for this test, "ST-US5 Shop", with its own address 6 Frank H Ogawa Plaza, Oakland, California 94612, United States, Taxes on "Default Tax Settings", linked to a QuickBooks customer that has no shipping address of its own.
- Have a work order for "ST-US5 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "This customer", Complete and ready to invoice (work order ST-US5).
- Nobody else may send invoices to that QuickBooks company during this test: it compares a report before and after one invoice.

**Steps**

1. In QuickBooks, type "Sales tax liability" in the search box at the top and open the "Sales Tax Liability Report" for this year to date.
2. In ShopView, open work order ST-US5's Finance tab.
3. Click "Create Invoice".
4. In QuickBooks, open the invoice with that number.
5. Open the "Sales Tax Liability Report" again for this year to date.

**Expected result**

**Step 1:**

- The report opens; note the total for each state's tax agency.

**Step 2:**

- The estimate shows tax $5.00 and total $105.00.

**Step 3:**

- The invoice is created; note its number.

**Step 4:**

- It shows no "Ship to" address.
- Its sales tax is $5.00 and its total $105.00, the same as ShopView's.

**Step 5:**

- The total for California's tax agency is $5.00 more than in step 1, and every other agency's total is unchanged: QuickBooks splits ShopView's tax across the agencies of the customer's address.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US6: In the US a part sale invoice reaches QuickBooks with its Ship To

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-US6 Shop", with a saved Ship To address "ST-US6 Yard" at 7 Frank H Ogawa Plaza, Oakland, California 94612, United States.
- Have a part sale for "ST-US6 Shop" created for this test with Ship To "ST-US6 Yard", ready to invoice (part sale ST-US6).

**Steps**

1. Open part sale ST-US6's Finance tab.
2. Invoice part sale ST-US6.
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The part sale is ready to invoice.

**Step 2:**

- The invoice is created; note its number, tax and total.

**Step 3:**

- Its "Ship to" box reads "7 Frank H Ogawa Plaza", then "Oakland, California 94612 USA", with the state's full name.
- Its tax and total equal the ones noted in step 2.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-US7: In the US a Ship To in Canada keeps its address and ShopView's tax total

**Why:** New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- That QuickBooks company has Automated Sales Tax on: its Sales Tax page shows no set-up steps left to do.
- Work at a location whose own tax rate is 5%; below it is called the location's tax.
- Have a tax created for this test, "ST-US7 Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a tax on Administration → QuickBooks → Taxes.
- Have a customer created for this test, "ST-US7 Shop", with a saved Ship To address "ST-US7 Yard" at 1307 Ellis Street, Kelowna, British Columbia V1Y 8G7, Canada, with Taxes "ST-US7 Tax".
- Have a work order for "ST-US7 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-US7 Yard", Complete and ready to invoice (work order ST-US7).

**Steps**

1. Open work order ST-US7's Finance tab.
2. Click "Create Invoice".
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The estimate shows tax $12.00 and total $112.00.

**Step 2:**

- The invoice is created; note its number.

**Step 3:**

- Its "Ship to" box reads "1307 Ellis Street", "Kelowna", "British Columbia" (the full name), "V1Y 8G7" and Canada.
- Its sales tax is $12.00 and its total $112.00, the same as ShopView's.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V35-ST1: In Canada a This customer invoice still shows the customer's own shipping

**Why:** New. A shop that never uses Ship To must see no change in QuickBooks after the release.

**Preconditions**

- Sign in on staging as "ST-QB-1 Tester", whose role "ST-QB-1 Role" has exactly 'Customers → View', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (its time zone setting is America/Edmonton, Mountain Time).
- Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a "Ship To" field). Staging Heavy Duty - 9919 is connected to the QuickBooks sandbox company "STAGING Canada"; you need a QuickBooks login that opens it.
- Use the same user and the same location as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Have the customer "ST-QB-1 Customer", set up on staging before Ship To reached it; in QuickBooks it has its own shipping address, 101 Shipping Lane NW, Edmonton.
- Have a work order for "ST-QB-1 Customer" created for this test, left on Ship To "This customer", with one line carrying one "ST-QB-1 Part" (part number ST-QB-1-P) from stock at $100.00 and no labor, Complete and ready to invoice (total $105.00).
- The attached picture st-qb1-04-quickbooks-invoice.png shows invoice S2-48488 for the same customer and the same part, made before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb1-02-quickbooks-customer-addresses.png

st-qb1-04-quickbooks-invoice.png

**Steps**

1. In QuickBooks, open the customer "ST-QB-1 Customer" and its Customer Details.
2. On staging, open the work order's Finance tab.
3. Click "Create Invoice".
4. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- Its billing and shipping addresses are the ones in st-qb1-02-quickbooks-customer-addresses.png.

**Step 2:**

- The Finance tab shows "Create Invoice" and total $105.00.

**Step 3:**

- The invoice is created; note its number.

**Step 4:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb1-04-quickbooks-invoice.png: billing address in Calgary, "Shipping to" 101 Shipping Lane NW, Edmonton, tax $5.00, total $105.00.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V35-ST2: In Canada a credit with This customer reaches QuickBooks as before Ship To

**Why:** New. A shop that never uses Ship To must see no change in QuickBooks after the release.

**Preconditions**

- Sign in on staging as "ST-QB-2 Tester", whose role "ST-QB-2 Role" has exactly 'Customers → View', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (its time zone setting is America/Edmonton, Mountain Time).
- Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a "Ship To" field). Staging Heavy Duty - 9919 is connected to the QuickBooks sandbox company "STAGING Canada"; you need a QuickBooks login that opens it.
- Use the same user and the same location as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Have the customer "ST-QB-2 Customer", set up on staging before Ship To reached it.
- Have a work order for "ST-QB-2 Customer" created for this test, left on Ship To "This customer", with one line carrying one "ST-QB-2 Part" (part number ST-QB-2-P) from stock at $100.00 and no labor, invoiced and sent to QuickBooks (total $105.00).
- The attached picture st-qb2-03-quickbooks-credit-memo.png shows credit memo CM-4925(S2-48489) for the same customer and the same part, made before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb2-03-quickbooks-credit-memo.png

**Steps**

1. Open the work order's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Store Credit" with the whole part returned.
4. Type the reason "ZZAUTOTEST part returned".
5. Confirm the window.
6. In QuickBooks, open the credit memo with that number.

**Expected result**

**Step 1:**

- The invoice shows.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows subtotal $100.00, tax $5.00 and total $105.00.

**Step 4:**

- The reason shows.

**Step 5:**

- The credit is created; note its number.

**Step 6:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb2-03-quickbooks-credit-memo.png: billing address only, no shipping address, tax $5.00, total $105.00.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V35-ST3: In the US a part sale and its credit reach QuickBooks as before Ship To

**Why:** New. A shop that never uses Ship To must see no change in QuickBooks after the release.

**Preconditions**

- Sign in on staging as "ST-QB-3 Tester", whose role "ST-QB-3 Role" has exactly 'Customers → View', 'Part sales → View', 'Part sales → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at Las Goku (its time zone setting is America/Detroit, Eastern Time).
- Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a "Ship To" field). Las Goku is connected to the QuickBooks sandbox company "QA 2 US"; you need a QuickBooks login that opens it.
- Use the same user and the same location as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Before the test, a staging administrator at Las Goku opens Administration → QuickBooks and sets Labor to "Services", Shop Supplies to "Maintenance & Repair", Part to "Pump" and Tax GST to "California". All four were empty; empty them again after the test.
- Have the customer "ST-QB-3 Customer", set up on staging before Ship To reached it.
- Have a part sale for "ST-QB-3 Customer" created for this test, left on Ship To "This customer", with one "ST-QB-3 Part" (part number ST-QB-3-P) at $100.00, authorized and picked (total $105.00).
- The attached pictures st-qb3-03-quickbooks-invoice.png and st-qb3-05-quickbooks-credit-memo.png show invoice PGOKU-3112 and its credit memo CM-4927(PGOKU-3112) for the same customer and the same part, made before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb3-03-quickbooks-invoice.png

st-qb3-05-quickbooks-credit-memo.png

**Steps**

1. Open the part sale's Finance tab.
2. Click "Create Invoice".
3. In the "New Customer Payment" window, choose the Payment Method "Charge Account". Do not close the window with its X: that removes the invoice.
4. Click "Charge Account".
5. In QuickBooks, open the invoice with that number.
6. On staging, click "Issue Credit" in the part sale's ⋮ menu.
7. Choose "Parts are being returned" and "Issue Store Credit" for the whole part.
8. Type the reason "ZZAUTOTEST part returned".
9. Click "Issue Credit".
10. In QuickBooks, open the credit memo with that number.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice".

**Step 2:**

- The "New Customer Payment" window opens.

**Step 3:**

- "Charge Account" is selected.

**Step 4:**

- The part sale reads Invoiced; note the invoice number.

**Step 5:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb3-03-quickbooks-invoice.png: bill to address in San Pablo, no shipping address, sales tax $5.00, total $105.00.

**Step 6:**

- The "Issue Credit" window opens.

**Step 7:**

- The window shows subtotal $100.00, tax $5.00 and total $105.00.

**Step 8:**

- The reason shows.

**Step 9:**

- The credit is created; note its number.

**Step 10:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb3-05-quickbooks-credit-memo.png: billing address only, no shipping address, tax $5.00, total $105.00.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V35-ST4: In Canada a cash refund reaches QuickBooks as before Ship To

**Why:** New. A shop that never uses Ship To must see no change in QuickBooks after the release.

**Preconditions**

- Sign in on staging as "ST-QB-4 Tester", whose role "ST-QB-4 Role" has exactly 'Customers → View', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at Staging Heavy Duty - 9919 (its time zone setting is America/Edmonton, Mountain Time).
- Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a "Ship To" field). Staging Heavy Duty - 9919 is connected to the QuickBooks sandbox company "STAGING Canada"; you need a QuickBooks login that opens it.
- Use the same user and the same location as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Have the customer "ST-QB-4 Customer", set up on staging before Ship To reached it.
- Have a work order for "ST-QB-4 Customer" created for this test, left on Ship To "This customer", with one line carrying one "ST-QB-4 Part" (part number ST-QB-4-P) from stock at $100.00 and no labor, invoiced and paid in cash (total $105.00).
- The attached pictures st-qb4-02-quickbooks-customer-list.png, st-qb4-03-quickbooks-credit-memo.png and st-qb4-04-quickbooks-refund-cheque.png show what a cash refund of the same part sent for the same customer before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb4-02-quickbooks-customer-list.png

st-qb4-03-quickbooks-credit-memo.png

st-qb4-04-quickbooks-refund-cheque.png

**Steps**

1. Open the work order's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Refund" with the whole part returned.
4. Choose the payment method "Cash".
5. Type the reason "ZZAUTOTEST part returned, cash refund".
6. Confirm the window.
7. In QuickBooks, open the "ST-QB-4 Customer" Transaction List.
8. Open the credit memo with that number.
9. Open the cheque for the same refund.

**Expected result**

**Step 1:**

- The invoice shows as paid.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows total $105.00.

**Step 4:**

- "Cash" is selected.

**Step 5:**

- The reason shows.

**Step 6:**

- The credit is created and refunded; note its number.

**Step 7:**

- The refund added the same kinds of rows, with the same amounts, as in st-qb4-02-quickbooks-customer-list.png: a credit memo of -$105.00, a cheque of $105.00 and a payment of $0.00.

**Step 8:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb4-03-quickbooks-credit-memo.png: billing address only, no shipping address, tax $5.00, total $105.00.

**Step 9:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb4-04-quickbooks-refund-cheque.png: mailing address in Calgary, no tax, $105.00.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V35-ST5: In the US a This customer invoice reaches QuickBooks as before Ship To

**Why:** New. A shop that never uses Ship To must see no change in QuickBooks after the release.

**Preconditions**

- Sign in on staging as "ST-QB-5 Tester", whose role "ST-QB-5 Role" has exactly 'Customers → View', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at Las Goku (its time zone setting is America/Detroit, Eastern Time).
- Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a "Ship To" field). Las Goku is connected to the QuickBooks sandbox company "QA 2 US"; you need a QuickBooks login that opens it.
- Use the same user and the same location as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Before the test, a staging administrator at Las Goku opens Administration → QuickBooks and sets Labor to "Services", Shop Supplies to "Maintenance & Repair", Part to "Pump" and Tax GST to "California". All four were empty; empty them again after the test.
- Have the customer "ST-QB-5 Customer", set up on staging before Ship To reached it.
- Have a work order for "ST-QB-5 Customer" created for this test, left on Ship To "This customer", with one line carrying one "ST-QB-5 Part" (part number ST-QB-5-P) from stock at $100.00 and no labor, Complete and ready to invoice (total $105.00).
- The attached picture st-qb5-03-quickbooks-invoice.png shows invoice SGOKU-48491 for the same customer and the same part, made before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb5-03-quickbooks-invoice.png

**Steps**

1. Open the work order's Finance tab.
2. Click "Create Invoice".
3. In QuickBooks, open the invoice with that number.

**Expected result**

**Step 1:**

- The Finance tab shows "Create Invoice" and total $105.00.

**Step 2:**

- The invoice is created; note its number.

**Step 3:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb5-03-quickbooks-invoice.png: bill to address in San Pablo, no shipping address, sales tax $5.00 (ShopView's), total $105.00.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V35-ST6: In the US invoices made before the release are not sent to QuickBooks again

**Why:** C10005772 checks this for the Canadian company only.

**Preconditions**

- Have a QuickBooks login that opens the sandbox company "QA 2 US", which the staging location Las Goku is connected to.
- Use staging, after the Ship To feature has reached it (a customer's Edit Customer window shows a "Ship To" field).
- Use the same QuickBooks login and company as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Run this test before the other Las Goku tests in this folder, or leave out the documents those tests added: compare only the numbers named here.
- Have invoice PGOKU-3112 with its credit memo CM-4927(PGOKU-3112) for "ST-QB-3 Customer", and invoice SGOKU-48491 for "ST-QB-5 Customer", all $105.00 and dated 12/22/2026, sent to QuickBooks before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb3-04-quickbooks-customer-list.png

st-qb5-02-quickbooks-customer-list.png

**Steps**

1. In QuickBooks, open the "ST-QB-3 Customer" Transaction List.
2. Open the "ST-QB-5 Customer" Transaction List.
3. Open invoice SGOKU-48491.

**Expected result**

**Step 1:**

- PGOKU-3112 and CM-4927(PGOKU-3112) are listed once each with the amounts in st-qb3-04-quickbooks-customer-list.png.

**Step 2:**

- SGOKU-48491 is listed once, $105.00, as in st-qb5-02-quickbooks-customer-list.png.

**Step 3:**

- It has no shipping address.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V35-ST7: In the US a cash refund reaches QuickBooks as before Ship To

**Why:** New. A shop that never uses Ship To must see no change in QuickBooks after the release.

**Preconditions**

- Sign in on staging as "ST-QB-6 Tester", whose role "ST-QB-6 Role" has exactly 'Customers → View', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at Las Goku (its time zone setting is America/Detroit, Eastern Time).
- Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a "Ship To" field). Las Goku is connected to the QuickBooks sandbox company "QA 2 US"; you need a QuickBooks login that opens it.
- Use the same user and the same location as the attached "before" pictures, with the app's time-zone setting and your computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.
- Before the test, a staging administrator at Las Goku opens Administration → QuickBooks and sets Labor to "Services", Shop Supplies to "Maintenance & Repair", Part to "Pump" and Tax GST to "California". All four were empty; empty them again after the test.
- Have the customer "ST-QB-6 Customer", set up on staging before Ship To reached it.
- Have a work order for "ST-QB-6 Customer" created for this test, left on Ship To "This customer", with one line carrying one "ST-QB-6 Part" (part number ST-QB-6-P) from stock at $100.00 and no labor, invoiced and paid in cash (total $105.00).
- The attached pictures st-qb6-02-quickbooks-customer-list.png, st-qb6-03-quickbooks-credit-memo.png and st-qb6-04-quickbooks-refund-check.png show what a cash refund of the same part sent for the same customer before Ship To reached staging.

"Before" pictures (staging, taken before Ship To reached it)

pictures: staging-before-2026-12-22/quickbooks

st-qb6-02-quickbooks-customer-list.png

st-qb6-03-quickbooks-credit-memo.png

st-qb6-04-quickbooks-refund-check.png

**Steps**

1. Open the work order's Finance tab.
2. Click "Issue Credit" in the invoice's ⋮ menu.
3. Choose "Issue Refund" with the whole part returned.
4. Choose the payment method "Cash".
5. Type the reason "ZZAUTOTEST part returned, cash refund".
6. Confirm the window.
7. In QuickBooks, open the "ST-QB-6 Customer" Transaction List.
8. Open the credit memo with that number.
9. Open the check for the same refund.

**Expected result**

**Step 1:**

- The invoice shows as paid.

**Step 2:**

- The "Issue Credit" window opens.

**Step 3:**

- The window shows total $105.00.

**Step 4:**

- "Cash" is selected.

**Step 5:**

- The reason shows.

**Step 6:**

- The credit is created and refunded; note its number.

**Step 7:**

- The refund added the same kinds of rows, with the same amounts, as in st-qb6-02-quickbooks-customer-list.png: a credit memo of -$105.00, a check of $105.00 and a payment of $0.00.

**Step 8:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb6-03-quickbooks-credit-memo.png: billing address in San Pablo, no shipping address, tax $5.00, total $105.00.

**Step 9:**

- Apart from the number, dates and unit details, it shows the same fields with the same values as in st-qb6-04-quickbooks-refund-check.png: mailing address in San Pablo, no tax, $105.00.

AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging

---

## V36-1: The update question lists the documents you can't edit first

**Why:** New rule in PRD version 36, changed today at 15:43 UTC.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit', with access to the test location only.
- Have a second location in the organization that this user cannot access; below it is called the other location.
- Have a customer created for this test, "ST-V36-1 Shop", with a saved Ship To address "ST-V36-1 Yard" at 3601 Richter Street, Kelowna, British Columbia V1Y 3T6, Canada.
- Have three Estimate work orders for "ST-V36-1 Shop" created for this test, each with Ship To "ST-V36-1 Yard", in this order: ST-V36-1-1 and ST-V36-1-2 at the test location, then ST-V36-1-3 at the other location (created by a user who can reach it).

**Steps**

1. Open the customer page of "ST-V36-1 Shop".
2. Click "Edit Customer".
3. Click the "Ship To" field.
4. Click the edit icon of "ST-V36-1 Yard".
5. Change Address 1 to "3611 Richter Street".
6. Click "Save" in the Edit Address window.

**Expected result**

**Step 1:**

- The customer page opens.

**Step 2:**

- The Edit Customer window opens.

**Step 3:**

- The Ship To list opens.

**Step 4:**

- The Edit Address window opens.

**Step 5:**

- Address 1 reads "3611 Richter Street".

**Step 6:**

- The question reads "3 open estimates use ST-V36-1 Yard. Update them too?"
- Work order ST-V36-1-3 is the first in the list, with "(you can't edit it, so it keeps the old address)".
- ST-V36-1-1 and ST-V36-1-2 follow it, without that note.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V36-2: More than 10 documents show the first 10 and a blue Show all link

**Why:** New rule in PRD version 36, changed today at 15:43 UTC.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.
- Have a customer created for this test, "ST-V36-2 Shop", with a saved Ship To address "ST-V36-2 Yard" at 3602 Richter Street, Kelowna, British Columbia V1Y 3T7, Canada.
- Have 25 Estimate work orders for "ST-V36-2 Shop" created for this test, each with Ship To "ST-V36-2 Yard"; note their numbers.

**Steps**

1. Open the customer page of "ST-V36-2 Shop".
2. Click "Edit Customer".
3. Click the "Ship To" field.
4. Click the edit icon of "ST-V36-2 Yard".
5. Change Address 1 to "3612 Richter Street".
6. Click "Save" in the Edit Address window.
7. Click "Show all".
8. Scroll to the end of the list.

**Expected result**

**Step 1:**

- The customer page opens.

**Step 2:**

- The Edit Customer window opens.

**Step 3:**

- The Ship To list opens.

**Step 4:**

- The Edit Address window opens.

**Step 5:**

- Address 1 reads "3612 Richter Street".

**Step 6:**

- The question reads "25 open estimates use ST-V36-2 Yard. Update them too?"
- Ten of the work orders are listed, then a blue "Show all" link.

**Step 7:**

- The list now holds all 25 work orders.
- The list scrolls inside the window.

**Step 8:**

- All 25 numbers you noted are in the list, once each.
- "Just The Saved Address" and "Update All" stay in view the whole time.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V36-3: Exactly 10 documents are all listed, with no Show all link

**Why:** The edge of the new rule: "more than 10" starts at 11.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.
- Have a customer created for this test, "ST-V36-3 Shop", with a saved Ship To address "ST-V36-3 Yard" at 3603 Richter Street, Kelowna, British Columbia V1Y 3T8, Canada.
- Have ten Estimate work orders for "ST-V36-3 Shop" created for this test, each with Ship To "ST-V36-3 Yard"; note their numbers.

**Steps**

1. Open the customer page of "ST-V36-3 Shop".
2. Click "Edit Customer".
3. Click the "Ship To" field.
4. Click the edit icon of "ST-V36-3 Yard".
5. Change Address 1 to "3613 Richter Street".
6. Click "Save" in the Edit Address window.

**Expected result**

**Step 1:**

- The customer page opens.

**Step 2:**

- The Edit Customer window opens.

**Step 3:**

- The Ship To list opens.

**Step 4:**

- The Edit Address window opens.

**Step 5:**

- Address 1 reads "3613 Richter Street".

**Step 6:**

- The question reads "10 open estimates use ST-V36-3 Yard. Update them too?"
- All ten numbers are listed.
- There is no "Show all" link.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V36-4: Update All is refused when more than 500 documents use the address

**Why:** New limit in PRD version 36, changed today at 15:43 UTC. It needs 501 work orders, so I would make them with a script for the tester.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.
- Have a customer created for this test, "ST-V36-4 Shop", with a saved Ship To address "ST-V36-4 Yard" at 3604 Richter Street, Kelowna, British Columbia V1Y 3T9, Canada.
- Have 501 Estimate work orders for "ST-V36-4 Shop" created for this test, each with Ship To "ST-V36-4 Yard"; the first is work order ST-V36-4-1 and the last is work order ST-V36-4-501. The work orders are made in bulk with the script named in this feature's setup notes, not by hand.

**Steps**

1. Open work order ST-V36-4-1.
2. Expand the Customer card.
3. Click the "Ship To" field.
4. Click the edit icon of "ST-V36-4 Yard".
5. Change Address 1 to "3614 Richter Street".
6. Click "Save" in the Edit Address window.
7. Click "Update All".
8. In a second tab, open work order ST-V36-4-501.
9. Expand its Customer card.
10. Back in the first tab, click "Just The Saved Address".
11. Reload work order ST-V36-4-1.
12. Expand its Customer card.
13. Click the "Ship To" field.

**Expected result**

**Step 1:**

- Work order ST-V36-4-1 opens.

**Step 2:**

- The "Ship To" field reads "ST-V36-4 Yard".

**Step 3:**

- The Ship To list opens.

**Step 4:**

- The Edit Address window opens.

**Step 5:**

- Address 1 reads "3614 Richter Street".

**Step 6:**

- The question reads "501 open estimates use ST-V36-4 Yard. Update them too?"

**Step 7:**

- The window stays open and shows "Update All can change up to 500 documents at once. Choose Just The Saved Address."
- Nothing is saved.

**Step 8:**

- Work order ST-V36-4-501 opens.

**Step 9:**

- The Ship To hint line reads "3604 Richter Street, Kelowna", the old address.

**Step 10:**

- The Edit Address window closes.

**Step 11:**

- Work order ST-V36-4-1 opens.

**Step 12:**

- The hint line still reads "3604 Richter Street, Kelowna": the document keeps its copy.

**Step 13:**

- The list shows "ST-V36-4 Yard" with "3614 Richter Street": only the saved address changed.

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

## V36-5: Update All still works with exactly 500 documents

**Why:** The edge of the new limit: 500 is still allowed.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'.
- Have a customer created for this test, "ST-V36-5 Shop", with a saved Ship To address "ST-V36-5 Yard" at 3605 Richter Street, Kelowna, British Columbia V1Y 3V1, Canada.
- Have 500 Estimate work orders for "ST-V36-5 Shop" created for this test, each with Ship To "ST-V36-5 Yard"; the first is work order ST-V36-5-1 and the last is work order ST-V36-5-500. The work orders are made in bulk with the script named in this feature's setup notes, not by hand.

**Steps**

1. Open work order ST-V36-5-1.
2. Expand the Customer card.
3. Click the "Ship To" field.
4. Click the edit icon of "ST-V36-5 Yard".
5. Change Address 1 to "3615 Richter Street".
6. Click "Save" in the Edit Address window.
7. Click "Update All".
8. Open work order ST-V36-5-1.
9. Expand its Customer card.
10. Open work order ST-V36-5-500.
11. Expand its Customer card.

**Expected result**

**Step 1:**

- Work order ST-V36-5-1 opens.

**Step 2:**

- The "Ship To" field reads "ST-V36-5 Yard".

**Step 3:**

- The Ship To list opens.

**Step 4:**

- The Edit Address window opens.

**Step 5:**

- Address 1 reads "3615 Richter Street".

**Step 6:**

- The question reads "500 open estimates use ST-V36-5 Yard. Update them too?"

**Step 7:**

- The window closes once everything is saved, with no error.

**Step 8:**

- Work order ST-V36-5-1 opens.

**Step 9:**

- The hint line reads "3615 Richter Street, Kelowna".

**Step 10:**

- Work order ST-V36-5-500 opens.

**Step 11:**

- The hint line reads "3615 Richter Street, Kelowna".

AUTOMATION: Not available on Build to test Yet - Not yet checked against a build

---

# New checks for a developer or automation (4)

## V35-9: Continue in the discount window waits for a Ship To change still saving

**Why:** Keeps the PRD rule that C10006551 used to check, now that its steps are the ones a person can do.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Have a tax created for this test, "ST-V35-9 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-9 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-9 Yard" (3509 Water Street, Kelowna, British Columbia V1Y 9S9) with Taxes "ST-V35-9 HST".
- Have a work order for "ST-V35-9 Shop" created for this test with one line carrying one part sold at $100.00, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-V35-9).
- Work order ST-V35-9 has a work order discount of $150.00, larger than its $100.00 subtotal: from the work order's menu, "Add Work Order Fee / Discount", Type "Discount", Calculation type "Flat Amount", Amount 150.00, then "Add Discount".
- This check needs a Ship To change that is still saving when "Continue" is clicked, which a tester cannot time by hand.

**Steps**

1. In work order ST-V35-9's "Discount exceeds subtotal" window, click "Continue" while a change of the Ship To to "ST-V35-9 Yard" is still saving.

**Expected result**

**Step 1:**

- No invoice is created until the Ship To change has saved.
- Then one invoice is created, with "ST-V35-9 Yard" and its tax "ST-V35-9 HST".

AUTOMATION: HOLD - a manual tester cannot click Continue during the save; developer or automated check

---

## V35-10: Continue shows why no invoice was made when the Ship To change did not save

**Why:** Question 36 (a): both exact messages are now in the PRD. This checks them where the developer built them.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Have a tax created for this test, "ST-V35-10 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.
- Have a customer created for this test, "ST-V35-10 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-V35-10 Yard" (3510 Water Street, Kelowna, British Columbia V1Y 9S8) with Taxes "ST-V35-10 HST".
- Have two work orders for "ST-V35-10 Shop" created for this test, each with one line carrying one part sold at $100.00 and a work order discount of $150.00, Complete and ready to invoice, whose Ship To reads "This customer" (work orders ST-V35-10-1 and ST-V35-10-2).
- This check needs a Ship To change that is still saving when "Continue" is clicked and then fails, or loses its connection, which a tester cannot cause by hand.

**Steps**

1. In work order ST-V35-10-1's "Discount exceeds subtotal" window, click "Continue" while a Ship To change is saving and then fails.
2. In work order ST-V35-10-2's "Discount exceeds subtotal" window, click "Continue" while a Ship To change waits for a connection.

**Expected result**

**Step 1:**

- No invoice is created.
- The message reads "Invoice not created. The Ship To change could not be saved."

**Step 2:**

- No invoice is created.
- The message reads "Invoice not created. The Ship To change is waiting for a connection."

AUTOMATION: HOLD - a manual tester cannot make the save fail or pause at that moment; developer or automated check

---

## V35-16: In Canada QuickBooks stores the invoice's Ship To on its credit memos

**Why:** Keeps the PRD rule that a credit memo carries its invoice's Ship To, now that the manual tests check only what a tester can see.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-V35-16 Shop", with a saved Ship To address "ST-V35-16 Yard" at 1316 Ellis Street, Address 2 "Unit 5", Kelowna, British Columbia V1Y 8F6, Canada.
- Have a work order with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, and a part sale with one part sold at $100.00, both for "ST-V35-16 Shop", created for this test with Ship To "ST-V35-16 Yard", invoiced and sent to QuickBooks (work order ST-V35-16-1, part sale ST-V35-16-2).
- QuickBooks keeps a credit memo's shipping address but shows it on no screen, so a manual tester cannot see it. A developer or an automated check reads the credit memo's own data.

**Steps**

1. Issue a store credit for the whole part of work order ST-V35-16-1.
2. Issue a store credit for the whole part of part sale ST-V35-16-2.
3. Read the shipping address QuickBooks stores on each of the two credit memos.

**Expected result**

**Step 1:**

- The credit reaches QuickBooks as a credit memo.

**Step 2:**

- The credit reaches QuickBooks as a credit memo.

**Step 3:**

- Both hold their invoice's Ship To: street "1316 Ellis Street", Address 2 "Unit 5", city "Kelowna", "British Columbia" by full name, "V1Y 8F6" and the country Canada.

AUTOMATION: HOLD - QuickBooks shows this address on no screen; developer or automated check

---

## V35-17: In the US QuickBooks stores the invoice's Ship To on its credit memos

**Why:** Keeps the PRD rule that a credit memo carries its invoice's Ship To, now that the manual tests check only what a tester can see.

**Preconditions**

- Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.
- Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.
- Have a customer created for this test, "ST-V35-17 Shop", with a saved Ship To address "ST-V35-17 Yard" at 9 Frank H Ogawa Plaza, Address 2 "Unit 5", Oakland, California 94612, United States.
- Have a work order with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, and a part sale with one part sold at $100.00, both for "ST-V35-17 Shop", created for this test with Ship To "ST-V35-17 Yard", invoiced and sent to QuickBooks (work order ST-V35-17-1, part sale ST-V35-17-2).
- QuickBooks keeps a credit memo's shipping address but shows it on no screen, so a manual tester cannot see it. A developer or an automated check reads the credit memo's own data.

**Steps**

1. Issue a store credit for the whole part of work order ST-V35-17-1.
2. Issue a store credit for the whole part of part sale ST-V35-17-2.
3. Read the shipping address QuickBooks stores on each of the two credit memos.

**Expected result**

**Step 1:**

- The credit reaches QuickBooks as a credit memo.

**Step 2:**

- The credit reaches QuickBooks as a credit memo.

**Step 3:**

- Both hold their invoice's Ship To: street "9 Frank H Ogawa Plaza", Address 2 "Unit 5", city "Oakland", "California" by full name, "94612" and the country United States.

AUTOMATION: HOLD - QuickBooks shows this address on no screen; developer or automated check

---
