# Draft new case (PRD v35 S16-E1, online deposit refund email) — NOT written to TMS yet

Folder: Bill To / Customer portal (10000040) · Refs: SV-12318 (S16-E1 S16-R7 G3) · Run 62

**Title:** An online deposit refunded after the Bill To changed emails only the shop

**Preconditions**
- The customer portal release with Bill To support is live, and the shop uses the customer portal.
- Sign in as a user whose role has 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can take deposits.
- The portal's online checkout offers a bank payment (a payment that takes time to clear), and a test bank account is at hand. **[TO CONFIRM on the staging portal: the exact option name in the checkout]**
- Three customers exist that no other test uses: "BT-S16-14 Fleet", the customer the work is for, with a contact "BT-S16-14 Fleet Contact" whose mailbox you can read; "BT-S16-14 Payer"; and "BT-S16-14 New Payer". You can also read the shop's own email (the location's email address).
- Work order BT-S16-14, for "BT-S16-14 Fleet", is Approved, billed to "BT-S16-14 Payer", with no deposit taken.

**Steps**
1. Open work order BT-S16-14's Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).
2. Click "Add Deposit", type 25.00 in "Deposit Amount" and click "Collect In Portal". Leave the customer portal tab that opens.
3. In the "Collect a deposit" window click "Continue online", then "Continue to checkout".
4. Pay the $25.00 with the test bank account. **[label to confirm]**
5. Before the bank payment clears, go back to work order BT-S16-14, click the Customer card's "Bill To" field and pick "BT-S16-14 New Payer".
6. When the bank payment has cleared, reload work order BT-S16-14's Finance tab and open the shop's Payments list.
7. Open the mailbox of "BT-S16-14 Fleet Contact" and the shop's mailbox.

**Expected Result**
- Step 1: The Finance tab shows no deposit.
- Step 2: The customer portal opens with the "Collect a deposit" window for work order BT-S16-14, "Billed to" "BT-S16-14 Payer".
- Step 3: The checkout opens for $25.00 (the checkout may add a fee).
- Step 4: The bank payment is accepted and waits to clear.
- Step 5: The "Bill To" field reads "BT-S16-14 New Payer" (the field is not locked, because no deposit is recorded yet).
- Step 6: No $25.00 deposit is recorded on work order BT-S16-14; the payment shows as refunded automatically, and the platform fee is kept, as on every refund.
- Step 7: The shop's mailbox has the refund email; "BT-S16-14 Fleet Contact" gets no refund email and no deposit email, because a deposit collected in the portal is not linked to a customer contact; neither mailbox has a "payment received" email.

Source: Bill To PRD v35 (Confluence page 1003585538, 15 Dec 2026), S16-E1: "If the Bill To changes between that check and the payment going through (seconds for a card; a bank payment can take days to clear), the payment is taken, ShopView refuses to record the deposit with G3, and the portal refunds it automatically. This window is accepted for this release. The refund emails only the shop, for online and card-reader deposits alike. A deposit collected in the portal is not linked to a customer contact, so the customer gets no deposit emails, as today. No "payment received" email is sent. The platform fee is kept, as on every refund."
Not yet checked against a build.
AUTOMATION: HOLD - step 7 needs real mailboxes and step 6 waits for a bank payment to clear

Why the bank route: by hand, a tester cannot change the Bill To in the few seconds between the portal's check and a card charge; PRD v35 says a bank payment can take days to clear, which gives a tester time to change the Bill To.
