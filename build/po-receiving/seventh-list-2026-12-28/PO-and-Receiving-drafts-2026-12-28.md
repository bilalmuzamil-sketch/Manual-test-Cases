# PO and Receiving: 2 changes and 7 new tests from Ammar's answers of 28 Dec 2026

Drafts only. Nothing is in TMS yet.

## Change: Send Email needs Part Library and Inventory Create & Edit
https://tms.shopview.com/cases/10006789
Why: With one of these other rights Send Email is allowed, so the test could fail for the wrong reason.

**Preconditions**
- Sign in as a user whose role has 'Part Library and Inventory → View' and 'Vendor and order management → View'.
- Make sure the role does not have 'Vendor and order management → Create & Edit', 'See Financial Data', 'Part sales → Create & Edit' or 'Part Library and Inventory → Create & Edit': some of these also allow downloading, printing or emailing the vendor copy.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-S3-17 Vendor", with an email address.
- Have an ordered inventory PO created for this test with vendor "PR-S3-17 Vendor" and one line, part "PR-S3-17 Oil Filter" (quantity 4).

**Steps and expected results**
1. Open the PO from "Purchase Orders".
   - The PO shows "PR-S3-17 Vendor"'s order with "PR-S3-17 Oil Filter"
2. Choose "PR-S3-17 Vendor"'s order.
   - There is no working "Send Email" button (it is not shown, or it is greyed out and nothing happens when clicked)
   - "Download" and "Print" are shown
3. Click "Download".
   - A vendor copy file downloads

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-6941 (S3-R7)

## Change: Download and Print of the vendor copy need only Part Library view
https://tms.shopview.com/cases/10007550
Why: Shows that Part Library view alone is enough only when no other right helps.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View' and 'Part Library and Inventory → View', but not 'Part Library and Inventory → Create & Edit'.
- Make sure the role does not have 'Vendor and order management → Create & Edit', 'See Financial Data', 'Part sales → Create & Edit' or 'Part Library and Inventory → Create & Edit': some of these also allow downloading, printing or emailing the vendor copy.
- Have an inventory PO created for this test for the vendor "PR-INV-10 Vendor", with two placed lines: "PR-INV-10 Filter" (part number PRINV10-FLT, quantity 2, cost $8.00) and "PR-INV-10 Belt" (part number PRINV10-BLT, quantity 1, cost $25.00).

**Steps and expected results**
1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Click the PO's row.
   - PO detail opens.
   - "Download" and "Print" are offered for the vendor.
   - "Send Email" is not offered to this user, or shows disabled.
4. Click "Download" for "PR-INV-10 Vendor".
   - A vendor copy PDF of the PO downloads.
5. Click "Print" for "PR-INV-10 Vendor".
   - The print view of the vendor copy opens.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-6941 (S3-R7), INV-10

## New: Vendor order Create & Edit alone allows Download, Print and Send Email

Why: The live tests check only the Part Library rights, so a build that takes the vendor copy away from these staff would pass.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View' and 'Vendor and order management → Create & Edit'.
- Make sure the role does not have 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' or 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-F7-1 Vendor", with one contact whose email address you can read.
- Have an inventory PO created for this test (by another user) for "PR-F7-1 Vendor", with one placed line: "PR-F7-1 Filter" (quantity 2, cost $8.00).

**Steps and expected results**
1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Click the row of the PO for "PR-F7-1 Vendor".
   - PO detail opens with "PR-F7-1 Filter".
   - "Download", "Print" and "Send Email" are offered for the vendor.
4. Click "Download" for "PR-F7-1 Vendor".
   - A vendor copy PDF downloads. It shows the PO number and "PR-F7-1 Filter".
5. Click "Print" for "PR-F7-1 Vendor".
   - The print view of the vendor copy opens.
6. Close the print view.
   - PO detail shows.
7. Click "Send Email" for "PR-F7-1 Vendor".
   - The email window opens with the vendor's contact already ticked.
8. Click the send button in the email window.
   - A message confirms the order was sent by email, and the window closes.
   - The contact's mailbox receives the vendor copy of the PO.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-6941 (S3-R7)

## New: See Financial Data alone allows Download, Print and Send Email

Why: The live tests check only the Part Library rights, so a build that takes the vendor copy away from these staff would pass.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View' and 'See Financial Data'.
- Make sure the role does not have 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit' or 'Vendor and order management → Create & Edit'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-F7-2 Vendor", with one contact whose email address you can read.
- Have an inventory PO created for this test (by another user) for "PR-F7-2 Vendor", with one placed line: "PR-F7-2 Filter" (quantity 2, cost $8.00).

**Steps and expected results**
1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Click the row of the PO for "PR-F7-2 Vendor".
   - PO detail opens with "PR-F7-2 Filter".
   - "Download", "Print" and "Send Email" are offered for the vendor.
4. Click "Download" for "PR-F7-2 Vendor".
   - A vendor copy PDF downloads. It shows the PO number and "PR-F7-2 Filter".
5. Click "Print" for "PR-F7-2 Vendor".
   - The print view of the vendor copy opens.
6. Close the print view.
   - PO detail shows.
7. Click "Send Email" for "PR-F7-2 Vendor".
   - The email window opens with the vendor's contact already ticked.
8. Click the send button in the email window.
   - A message confirms the order was sent by email, and the window closes.
   - The contact's mailbox receives the vendor copy of the PO.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-6941 (S3-R7)

## New: Part sales Create & Edit alone allows Download and Print

Why: The live tests check only the Part Library rights, so a build that takes the vendor copy away from these staff would pass.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View', 'Part sales → View' and 'Part sales → Create & Edit'.
- Make sure the role does not have 'Part Library and Inventory → View', 'Part Library and Inventory → Create & Edit', 'Vendor and order management → Create & Edit' or 'See Financial Data'.
- Work at one location for the whole test.
- Have a vendor created for this test, "PR-F7-3 Vendor", with one contact whose email address you can read.
- Have an inventory PO created for this test (by another user) for "PR-F7-3 Vendor", with one placed line: "PR-F7-3 Filter" (quantity 2, cost $8.00).

**Steps and expected results**
1. Click "Parts" in the top menu.
   - The Parts page opens.
2. Click "Purchase Orders" in the Parts left navigation.
   - The Purchase Orders list opens.
3. Click the row of the PO for "PR-F7-3 Vendor".
   - PO detail opens with "PR-F7-3 Filter".
   - "Download" and "Print" are offered for the vendor.
4. Click "Download" for "PR-F7-3 Vendor".
   - A vendor copy PDF downloads. It shows the PO number and "PR-F7-3 Filter".
5. Click "Print" for "PR-F7-3 Vendor".
   - The print view of the vendor copy opens.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-6941 (S3-R7)

## New: A cost entered after receipt sets the price of a part that has none

Why: The live tests start from a typed price or use Quick Receive. None has a part with no price at all whose cost comes later, which is what changes from today.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View' and 'See Financial Data'.
- Work at one location for the whole test.
- Make sure the location is connected to neither QuickBooks nor Accounting Hub.
- Make sure the "General Matrix" (Settings → PARTS → Pricing → "Matrices") marks up a $20.00 cost by 50% in its Default column.
- Have a vendor created for this test, "PR-F7-4 Vendor", with no default tax.
- Have a customer created for this test, "PR-F7-4 Customer" (a new customer starts on the Default tier).
- Have a work order (not invoiced) for "PR-F7-4 Customer" with an approved line holding part "PR-F7-4 Gauge" (quantity 1, no cost, no sell price), ordered from "PR-F7-4 Vendor" and received with Receive Parts on vendor invoice "PR-F7-4-INV" with its cost left blank.

**Steps and expected results**
1. Open the work order for "PR-F7-4 Customer".
   - "PR-F7-4 Gauge" is received and shows no cost and no sell price.
2. Click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
3. Open vendor invoice "PR-F7-4-INV".
   - It is held with "Line cost missing".
4. Click "Edit Vendor Invoice".
   - The page turns into the form.
5. Type 20.00 in the Cost box of "PR-F7-4 Gauge".
   - The line Total reads $20.00.
6. Click "Save Vendor Invoice".
   - "Vendor Invoice PR-F7-4-INV saved." shows.
7. Open the work order for "PR-F7-4 Customer".
   - "PR-F7-4 Gauge" shows cost $20.00 and sell price $30.00 ($20.00 + 50%).

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-13722 (S9-R24 S9-R1 S9-R2)

## New: Canada QuickBooks: delete and receive again on a closed No Charge job

Why: The live tests on a closed internal job look at ShopView only. Nothing checks that the books give the old cost back and take the new one.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data' at this location.
- Work at a location whose books are in a Canadian QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).
- Make sure every account in the Accounts section of Administration › Integrations › QuickBooks is mapped, Inventory Asset and Cost of Parts included.
- Make sure Settings → Work Orders → "Internal Work Orders" is on.
- Have an expense account created for this test in the QuickBooks test company, "PR-F7-5 Goodwill Cost", and a No Charge category created for this test, "PR-F7-5 Goodwill" (Administration → Service → Internal Work Orders → New No Charge Category), whose QuickBooks expense account at this location is "PR-F7-5 Goodwill Cost".
- Have a vendor created for this test, "PR-F7-5 Vendor", with no tax rate, that also exists in the QuickBooks test company.
- Have a normal work order for customer "PR-F7-5 Customer" with one approved line holding part "PR-F7-5 Radiator" (quantity 1), received at $300.00 with no tax on vendor invoice "F75-INV" from "PR-F7-5 Vendor". The vendor invoice is unpaid and is already in QuickBooks.
- After that, the work order was marked "No Charge" with the category "PR-F7-5 Goodwill" and closed today, so its cost moved to that category.
- Have the QuickBooks test company open in a second browser tab.

**Steps and expected results**
1. In QuickBooks, open "Chart of accounts".
   - The list of accounts opens.
2. On the row of "PR-F7-5 Goodwill Cost", click "Run report".
   - The report of the account totals $300.00: the cost that moved there when the job was closed.
3. In ShopView, click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
4. Open the row "⋮" of "F75-INV".
   - The row menu opens.
5. Click "Delete Vendor Invoice".
   - "Delete vendor invoice F75-INV?" shows.
6. Click "Delete Vendor Invoice" in the dialog.
   - "Vendor Invoice F75-INV deleted." shows.
7. In QuickBooks, reload the report of "PR-F7-5 Goodwill Cost".
   - The report totals $0.00: the $300.00 went back.
   - The bill "F75-INV" is no longer among the bills of "PR-F7-5 Vendor".
8. In ShopView, click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
9. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
10. Open the group that holds this test's part, with the group's arrow.
   - "PR-F7-5 Radiator" is listed.
11. Tick "PR-F7-5 Radiator".
   - It is ticked.
12. Click "Receive".
   - Receive Parts opens.
13. Type "F75-INV2" in "Vendor Invoice #".
   - "Vendor Invoice #" shows F75-INV2.
14. Change the Cost of "PR-F7-5 Radiator" to 280.00.
   - Cost reads $280.00.
15. Click "Receive Parts (1)".
   - The receipt saves with no error message.
16. In QuickBooks, reload the report of "PR-F7-5 Goodwill Cost".
   - The report totals $280.00: only the new cost, not $580.00 and not $0.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-13726 (S13-R66 S13-R57) SV-13730 (S17-R1)

## New: US QuickBooks: delete and receive again on a closed No Charge job

Why: The live tests on a closed internal job look at ShopView only. Nothing checks that the books give the old cost back and take the new one.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Vendor and order management → Delete' and 'See Financial Data' at this location.
- Work at a US location whose books are in a US QuickBooks test company (Administration › Integrations › QuickBooks shows it connected).
- Make sure every account in the Accounts section of Administration › Integrations › QuickBooks is mapped, Inventory Asset and Cost of Parts included.
- Make sure Settings → Work Orders → "Internal Work Orders" is on.
- Have an expense account created for this test in the QuickBooks test company, "PR-F7-6 Goodwill Cost", and a No Charge category created for this test, "PR-F7-6 Goodwill" (Administration → Service → Internal Work Orders → New No Charge Category), whose QuickBooks expense account at this location is "PR-F7-6 Goodwill Cost".
- Have a vendor created for this test, "PR-F7-6 Vendor", with no tax rate, that also exists in the QuickBooks test company.
- Have a normal work order for customer "PR-F7-6 Customer" with one approved line holding part "PR-F7-6 Radiator" (quantity 1), received at $300.00 with no tax on vendor invoice "F76-INV" from "PR-F7-6 Vendor". The vendor invoice is unpaid and is already in QuickBooks.
- After that, the work order was marked "No Charge" with the category "PR-F7-6 Goodwill" and closed today, so its cost moved to that category.
- Have the QuickBooks test company open in a second browser tab.

**Steps and expected results**
1. In QuickBooks, open "Chart of accounts".
   - The list of accounts opens.
2. On the row of "PR-F7-6 Goodwill Cost", click "Run report".
   - The report of the account totals $300.00: the cost that moved there when the job was closed.
3. In ShopView, click "Vendor Invoices" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - The Vendor Invoices list opens.
4. Open the row "⋮" of "F76-INV".
   - The row menu opens.
5. Click "Delete Vendor Invoice".
   - "Delete vendor invoice F76-INV?" shows.
6. Click "Delete Vendor Invoice" in the dialog.
   - "Vendor Invoice F76-INV deleted." shows.
7. In QuickBooks, reload the report of "PR-F7-6 Goodwill Cost".
   - The report totals $0.00: the $300.00 went back.
   - The bill "F76-INV" is no longer among the bills of "PR-F7-6 Vendor".
8. In ShopView, click "Tasks" under "Supply Chain" in the Parts left navigation.
   - Tasks opens.
9. Click the "Receive" tab.
   - The Receive tab opens with its groups closed.
10. Open the group that holds this test's part, with the group's arrow.
   - "PR-F7-6 Radiator" is listed.
11. Tick "PR-F7-6 Radiator".
   - It is ticked.
12. Click "Receive".
   - Receive Parts opens.
13. Type "F76-INV2" in "Vendor Invoice #".
   - "Vendor Invoice #" shows F76-INV2.
14. Change the Cost of "PR-F7-6 Radiator" to 280.00.
   - Cost reads $280.00.
15. Click "Receive Parts (1)".
   - The receipt saves with no error message.
16. In QuickBooks, reload the report of "PR-F7-6 Goodwill Cost".
   - The report totals $280.00: only the new cost, not $580.00 and not $0.00.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-13726 (S13-R66 S13-R57) SV-13730 (S17-R1)

## New: Accounting Hub: a No Charge job's part posts to its category's account

Why: No live test has a No Charge part on a vendor invoice in Accounting Hub, and S18-R2 says it goes to its category.

**Preconditions**
- Sign in as a user whose role has 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Work orders → View', 'Work orders → Order parts' and 'See Financial Data' at this location.
- Work at a location whose books are in Accounting Hub (not QuickBooks).
- Make sure Settings → Work Orders → "Internal Work Orders" is on.
- Have a No Charge category created for this test, "PR-F7-7 Goodwill" (Administration → Service → Internal Work Orders → New No Charge Category), mapped in Accounting Hub to an expense account created for this test, "PR-F7-7 Goodwill Cost".
- Have a vendor created for this test, "PR-F7-7 Vendor", with no default tax.
- Have a work order for customer "PR-F7-7 Customer", marked "No Charge" with the category "PR-F7-7 Goodwill", with one approved line holding part "PR-F7-7 Radiator" (quantity 1, cost $250.00).
- Have a second work order for "PR-F7-7 Customer", billable as usual, with one approved line holding part "PR-F7-7 Hose" (quantity 1, cost $40.00).
- Have both parts ordered from "PR-F7-7 Vendor" and not received.

**Steps and expected results**
1. Click "Tasks" under "Supply Chain" in the Parts left navigation (top menu "Parts").
   - Tasks opens.
2. Click the "Receive" tab.
   - The Receive tab opens.
3. Choose "Group By".
   - The Group By choices show.
4. Choose "Vendor".
   - The parts are grouped by vendor.
5. Open the group of "PR-F7-7 Vendor" with its arrow.
   - Both parts are listed.
6. Tick "PR-F7-7 Radiator".
   - It is ticked.
7. Tick "PR-F7-7 Hose".
   - Both are ticked.
8. Click "Receive".
   - Receive Parts opens with both parts.
9. Type "F77-INV" in "Vendor Invoice #".
   - "Vendor Invoice #" shows F77-INV.
10. Click "Receive Parts (2)".
   - The receipt saves with no error message.
11. In Accounting Hub, open the bill "F77-INV".
   - The bill totals $290.00: $250.00 for "PR-F7-7 Radiator" on the account "PR-F7-7 Goodwill Cost", and $40.00 for "PR-F7-7 Hose" on the usual account for parts on work orders.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-13731 (S18-R2)
