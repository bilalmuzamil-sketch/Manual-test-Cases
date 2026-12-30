# PO and Receiving: 10 new tests from Ammar's answers 119 and 120 (drafts, not in TMS yet)

Source: "Fast POs PRD Review" https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn, Ammar Mughamis, 30 Dec 2026, 21:17 UTC. No existing test changes.

## 1. The second job's part of a phone order goes on that job's own PO

Folder: PO numbers and drafts (Story 3). References: SV-6941, SV-13717 (S3-R17 S3-E4 S4-R13) PRD Validation Q137

Why: Answer 119: the hose goes on S2-1060's own PO, as Ordered, with the phone order's vendor and phoned-in time; with no PO yet it gets one. Until now only tested on a job's own PO, not on a reserved PO.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Run this test after 09:00 at the location's local time.
- Have a vendor created for this test, "PR-N12-1 Vendor".
- Have a work order created for this test for customer "PR-N12-1 First" with one approved line and no parts. It has no PO.
- Have a work order created for this test for customer "PR-N12-1 Second" with one approved line and no parts. It has no PO. Note its number.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-1 Vendor", and then a phone order recorded on it with "Order", with "Phoned in at" set to 09:00 today. After that, "PR-N12-1 Radiator" (quantity 1) was added to it with "Add Part" for "PR-N12-1 First". The PO still shows "Parts Missing". Note its number, which starts with "I".
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Add Part".
   - The Add Part window opens.
2. In the Destination box, choose the work order for "PR-N12-1 Second".
   - The Destination box shows that work order.
3. Type "PR-N12-1 Hose" in "Part Number".
   - "Part Number" reads "PR-N12-1 Hose".
4. Type "PR-N12-1 Hose" in "Description".
   - "Description" reads "PR-N12-1 Hose".
5. Type 2 in "Quantity".
   - "Quantity" reads 2.
6. Click "Add".
   - The part moves into the parts list of the window.
7. Click "Save & Close".
   - A message reads "Saved PO [number] as ordered with PR-N12-1 Vendor.", with the number of the second work order.
   - The open PO still lists only "PR-N12-1 Radiator" and still shows "Parts Missing" and "Order Details Complete".
8. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
9. Type the number of the second work order in the list's search.
   - The PO is listed.
10. Open it.
   - "PR-N12-1 Hose", quantity 2, is in an order from "PR-N12-1 Vendor" and shows "Ordered".
   - No "Order", "Parts Missing" or "Order Details Complete" shows.
   - "PR-N12-1 Radiator" is not on it.
11. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
12. Click "⋮" on that PO's row.
   - The menu opens with "History".
13. Click "History".
   - The history opens. The order with "PR-N12-1 Hose" shows the phoned-in time, 09:00.

## 2. The second job's part of a phone order goes on that job's newest PO

Folder: PO numbers and drafts (Story 3). References: SV-6941, SV-13717 (S3-R17 S3-E4 S4-R13) PRD Validation Q137

Why: Answer 119: "If S2-1060 already has a PO, the hose goes on that one (its newest, if it has several)."

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-N12-2 Vendor".
- Have a work order created for this test for customer "PR-N12-2 First" with one approved line and no parts. It has no PO.
- Have a work order created for this test for customer "PR-N12-2 Second" with one approved line holding "PR-N12-2 Belt" (quantity 1, vendor "PR-N12-2 Vendor"), ordered and not received. Note its PO number: this is the older PO.
- After that, have a newer PO made for the second work order: save a "New PO" with no parts as a Draft, choose "PR-N12-2 Vendor" as its vendor, record a phone order on it with "Order", use "Add Part" on it to add "PR-N12-2 Filter" (quantity 1) for the second work order, and click "Order Details Complete". Note its number: this is the newer PO.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-2 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-2 Radiator" (quantity 1) was added to it with "Add Part" for "PR-N12-2 First". The PO still shows "Parts Missing".
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Add Part".
   - The Add Part window opens.
2. In the Destination box, choose the work order for "PR-N12-2 Second".
   - The Destination box shows that work order.
3. Type "PR-N12-2 Hose" in "Part Number".
   - "Part Number" reads "PR-N12-2 Hose".
4. Type "PR-N12-2 Hose" in "Description".
   - "Description" reads "PR-N12-2 Hose".
5. Type 1 in "Quantity".
   - "Quantity" reads 1.
6. Click "Add".
   - The part moves into the parts list of the window.
7. Click "Save & Close".
   - A message reads "Saved PO [number] as ordered with PR-N12-2 Vendor.", with the number of the newer PO.
   - The open PO still lists only "PR-N12-2 Radiator".
8. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
9. Type the number of the newer PO in the list's search.
   - The PO is listed.
10. Open it.
   - "PR-N12-2 Filter" and "PR-N12-2 Hose" are on it.
   - "PR-N12-2 Hose", quantity 1, shows "Ordered". No "Order" shows.
11. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
12. Type the number of the older PO in the list's search.
   - The PO is listed.
13. Open it.
   - It still lists only "PR-N12-2 Belt".

## 3. Parts for two jobs saved at once: the top one decides whose PO it is

Folder: PO numbers and drafts (Story 3). References: SV-6941, SV-13717 (S3-R17 S3-E4 S4-R13) PRD Validation Q137

Why: Answer 119: "If staff save several parts at once, the top one in the list counts as the first."

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-N12-3 Vendor".
- Have a work order created for this test for customer "PR-N12-3 First" with one approved line and no parts. It has no PO. Note its number.
- Have a work order created for this test for customer "PR-N12-3 Second" with one approved line and no parts. It has no PO. Note its number.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-3 Vendor", and then a phone order recorded on it with "Order". It has no parts and shows "Parts Missing". Note its number, which starts with "I".
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Add Part".
   - The Add Part window opens.
2. In the Destination box, choose the work order for "PR-N12-3 First".
   - The Destination box shows that work order.
3. Type "PR-N12-3 Radiator" in "Part Number".
   - "Part Number" reads "PR-N12-3 Radiator".
4. Type "PR-N12-3 Radiator" in "Description".
   - "Description" reads "PR-N12-3 Radiator".
5. Type 1 in "Quantity".
   - "Quantity" reads 1.
6. Click "Add".
   - The part moves into the parts list of the window.
7. In the Destination box, choose the work order for "PR-N12-3 Second".
   - The Destination box shows that work order.
8. Type "PR-N12-3 Hose" in "Part Number".
   - "Part Number" reads "PR-N12-3 Hose".
9. Type "PR-N12-3 Hose" in "Description".
   - "Description" reads "PR-N12-3 Hose".
10. Type 1 in "Quantity".
   - "Quantity" reads 1.
11. Click "Add".
   - Both parts are in the parts list of the window. Note which one is at the top of that list, and which work order it is for.
12. Click "Save & Close".
   - The window closes.
   - The open PO keeps its number. It lists only the part that was at the top, as "Ordered", and still shows "Parts Missing".
13. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
14. Type the number of the work order whose part was not at the top in the list's search.
   - The PO is listed.
15. Open it.
   - It lists only the other part, quantity 1, as "Ordered" from "PR-N12-3 Vendor".
   - No "Order", "Parts Missing" or "Order Details Complete" shows.

## 4. With stock added first, a job's part goes on the job's own PO

Folder: PO numbers and drafts (Story 3). References: SV-6941, SV-13717 (S3-R17 S3-E4 S4-R13) PRD Validation Q137

Why: Answer 119, option A: "If the first part is stock, I2-1050 stays an inventory PO, and each job's part goes on that job's own PO, as Ordered."

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Run this test after 09:00 at the location's local time.
- Have a vendor created for this test, "PR-N12-4 Vendor".
- Have a work order created for this test for customer "PR-N12-4 Customer" with one approved line and no parts. It has no PO. Note its number.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-4 Vendor", and then a phone order recorded on it with "Order", with "Phoned in at" set to 09:00 today. After that, "PR-N12-4 Filter" (quantity 4) was added to it with "Add Part" and the Destination "Inventory". The PO still shows "Parts Missing". Note its number, which starts with "I".
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Add Part".
   - The Add Part window opens.
2. In the Destination box, choose the work order for "PR-N12-4 Customer".
   - The Destination box shows that work order.
3. Type "PR-N12-4 Hose" in "Part Number".
   - "Part Number" reads "PR-N12-4 Hose".
4. Type "PR-N12-4 Hose" in "Description".
   - "Description" reads "PR-N12-4 Hose".
5. Type 1 in "Quantity".
   - "Quantity" reads 1.
6. Click "Add".
   - The part moves into the parts list of the window.
7. Click "Save & Close".
   - A message reads "Saved PO [number] as ordered with PR-N12-4 Vendor.", with the number of the work order.
   - The open PO still lists only "PR-N12-4 Filter" and still shows "Parts Missing".
8. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
9. Type the number of the work order in the list's search.
   - The PO is listed.
10. Open it.
   - "PR-N12-4 Hose", quantity 1, is in an order from "PR-N12-4 Vendor" and shows "Ordered".
   - No "Order", "Parts Missing" or "Order Details Complete" shows.
   - "PR-N12-4 Filter" is not on it.
11. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
12. Click "⋮" on that PO's row.
   - The menu opens with "History".
13. Click "History".
   - The history opens. The order with "PR-N12-4 Hose" shows the phoned-in time, 09:00.

## 5. A phone order's PO keeps taking parts for the first job

Folder: PO numbers and drafts (Story 3). References: SV-6941, SV-13717 (S3-R17 S3-E4 S4-R13) PRD Validation Q137

Why: Answer 119, option A: only the first job's parts stay on the reserved PO.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-N12-5 Vendor".
- Have a work order created for this test for customer "PR-N12-5 First" with one approved line and no parts. It has no PO.
- Have a work order created for this test for customer "PR-N12-5 Second" with one approved line and no parts. It has no PO.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-5 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-5 Radiator" (quantity 1) was added to it with "Add Part" for "PR-N12-5 First", and then "PR-N12-5 Hose" (quantity 1) for "PR-N12-5 Second", which went on the second work order's own PO. The phone-ordered PO still shows "Parts Missing". Note its number, which starts with "I".
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Add Part".
   - The Add Part window opens.
2. In the Destination box, choose the work order for "PR-N12-5 First".
   - The Destination box shows that work order.
3. Type "PR-N12-5 Clamp" in "Part Number".
   - "Part Number" reads "PR-N12-5 Clamp".
4. Type "PR-N12-5 Clamp" in "Description".
   - "Description" reads "PR-N12-5 Clamp".
5. Type 3 in "Quantity".
   - "Quantity" reads 3.
6. Click "Add".
   - The part moves into the parts list of the window.
7. Click "Save & Close".
   - The open PO lists "PR-N12-5 Radiator" and "PR-N12-5 Clamp", quantity 3, both "Ordered". "PR-N12-5 Hose" is not on it.
   - "Parts Missing" still shows.
8. Open the work order for "PR-N12-5 First" from "Work Orders" in the top menu.
   - The work order opens.
9. Click the "Parts" tab.
   - "PR-N12-5 Radiator" and "PR-N12-5 Clamp" both show the number of the phone-ordered PO.

## 6. After Order Details Complete a second job's part is a Draft on its own PO

Folder: PO numbers and drafts (Story 3). References: SV-6941, SV-13717 (S3-R17 S4-R14) PRD Validation Q137

Why: Answer 119: "A part for another job added after it is Draft until staff order it, as in question 99."

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure Settings → Work Orders → 'Alternate purchase order numbering' is off.
- Have a vendor created for this test, "PR-N12-6 Vendor".
- Have a work order created for this test for customer "PR-N12-6 First" with one approved line and no parts. It has no PO.
- Have a work order created for this test for customer "PR-N12-6 Second" with one approved line and no parts. It has no PO. Note its number.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-6 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-6 Radiator" (quantity 1) was added to it with "Add Part" for "PR-N12-6 First", and "Order Details Complete" was clicked. "Parts Missing" no longer shows.
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Add Part".
   - The Add Part window opens.
2. In the Destination box, choose the work order for "PR-N12-6 Second".
   - The Destination box shows that work order.
3. Type "PR-N12-6 Hose" in "Part Number".
   - "Part Number" reads "PR-N12-6 Hose".
4. Type "PR-N12-6 Hose" in "Description".
   - "Description" reads "PR-N12-6 Hose".
5. Type 1 in "Quantity".
   - "Quantity" reads 1.
6. Click "Add".
   - The part moves into the parts list of the window.
7. Click "Save & Close".
   - The Add Part window closes. The open PO still lists only "PR-N12-6 Radiator".
8. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
9. Type the number of the second work order in the list's search.
   - The PO is listed.
10. Open it.
   - "PR-N12-6 Hose" shows "Draft".
   - "Order" shows beside the vendor order's name.

## 7. Add Part stays on a phone order after its first part has arrived

Folder: Phone orders (Story 4). References: SV-13717, SV-13718 (S4-R13 S4-R14 S5-R12) PRD Validation Q138

Why: Answer 120: on a phone order Add Part shows until Order Details Complete, even when every part entered so far has arrived; the PO stays listed with Parts Missing and does not show Fulfilled.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-N12-7 Vendor", with no default tax.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-7 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-7 Radiator" (quantity 1, cost $50.00) was added to it with "Add Part" and the Destination "Inventory", and received on vendor invoice "PR-N12-7-INV". Nobody clicked "Order Details Complete". Note the PO number.

**Steps and expected results**

1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens.
2. Click the "Drafts" button.
   - The Drafts window lists the noted PO with "Parts Missing".
3. Click "Close".
   - The Drafts window closes.
4. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
5. Type the noted PO number in the list's search.
   - The PO is listed.
6. Open it.
   - "PR-N12-7 Radiator" is received. "Parts Missing" and "Order Details Complete" show.
   - The status does not read "Fulfilled".
   - "Add Part" shows and can be clicked.
7. Click "Add Part".
   - The Add Part window opens.
8. Choose "Inventory" in the Destination box.
   - The Destination box shows "Inventory".
9. Type "PR-N12-7 Hose" in "Part Number".
   - "Part Number" reads "PR-N12-7 Hose".
10. Type "PR-N12-7 Hose" in "Description".
   - "Description" reads "PR-N12-7 Hose".
11. Type 2 in "Quantity".
   - "Quantity" reads 2.
12. Click "Add".
   - The part moves into the parts list of the window.
13. Click "Save & Close".
   - "PR-N12-7 Hose", quantity 2, is on this PO and shows "Ordered". No "Order" shows.
   - "Parts Missing" still shows.

## 8. Add Part stays on a phone order after its last open part is cancelled

Folder: Phone orders (Story 4). References: SV-13717, SV-13718 (S4-R14 S5-R12) PRD Validation Q138

Why: Answer 120: "... even when every part entered so far has arrived or was cancelled."

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-N12-8 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-N12-8 Customer" with one approved line and no parts. It has no PO.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-8 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-8 Hose" (quantity 2, cost $20.00) was added to it with "Add Part" for that work order, and 1 of the 2 was received on vendor invoice "PR-N12-8-INV". Nobody clicked "Order Details Complete". Note the PO number.
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Cancel" on the "PR-N12-8 Hose" line.
   - A confirmation titled "Cancel the 1 PR-N12-8 Hose not yet received?" opens.
2. Clear the tick box "The job still needs this 1".
   - The tick box is cleared.
3. Click "Cancel" in the confirmation.
   - The hose line shows Ordered 2, Received 1, Cancelled 1 and Outstanding 0.
   - The status does not read "Fulfilled". "Parts Missing" still shows.
   - "Add Part" still shows and can be clicked.
4. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
5. Type the noted PO number in the list's search.
   - The PO is listed.
6. Open it.
   - The same PO opens, still with "Parts Missing" and "Add Part".

## 9. Order Details Complete makes a fully received phone order Fulfilled

Folder: Phone orders (Story 4). References: SV-13717, SV-13718 (S4-R14 S5-R12) PRD Validation Q138

Why: Answer 120: "After Order Details Complete, and on all other POs, question 102 applies": no Add Part on a PO whose parts have all arrived.

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-N12-9 Vendor", with no default tax.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-9 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-9 Radiator" (quantity 1, cost $50.00) was added to it with "Add Part" and the Destination "Inventory", and received on vendor invoice "PR-N12-9-INV". Nobody clicked "Order Details Complete". Note the PO number.
- Have a second PO made for this test with "New PO", saved as a Draft with no parts and vendor "PR-N12-9 Vendor". Note its number.
- Start on the detail page of the phone-ordered PO.

**Steps and expected results**

1. Click "Order Details Complete".
   - "Parts Missing" no longer shows and the status reads "Fulfilled".
   - The page has no "Add Part" and no "Receive".
2. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens.
3. Click the "Drafts" button.
   - The Drafts window lists the second PO. It does not list the phone-ordered PO.

## 10. On an invoiced job's phone order, Add Part is greyed out

Folder: Phone orders (Story 4). References: SV-13716, SV-13717 (S2-R29 S4-R14) PRD Validation Q138

Why: Answer 120: "Add Part is still disabled when the PO's job is invoiced or paid."

**Preconditions**

- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts', 'Work order lines → Create & Edit' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure Settings → Work Orders → 'Require Ordering Parts' is on.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Have a vendor created for this test, "PR-N12-10 Vendor", with no default tax.
- Have a work order created for this test for customer "PR-N12-10 Customer" with one approved line and no parts. It has no PO.
- Have a PO made for this test with "New PO", saved as a Draft with no parts, vendor "PR-N12-10 Vendor", and then a phone order recorded on it with "Order". After that, "PR-N12-10 Hose" (quantity 1, cost $20.00) was added to it with "Add Part" for that work order, and received on vendor invoice "PR-N12-10-INV". Nobody clicked "Order Details Complete". Note the PO number.
- After that, have the work order completed and invoiced.

**Steps and expected results**

1. Click "Purchase Orders" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Purchase Orders list opens.
2. Type the noted PO number in the list's search.
   - The PO is listed.
3. Open it.
   - "Parts Missing" shows. The status does not read "Fulfilled".
4. Hover over "Add Part".
   - "Add Part" is greyed out.
   - A tooltip reads "Parts can’t be added to an invoiced or paid work order or part sale."
