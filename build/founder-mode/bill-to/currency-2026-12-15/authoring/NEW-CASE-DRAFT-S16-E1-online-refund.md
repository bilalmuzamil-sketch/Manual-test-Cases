# New case (PRD v35 S16-E1, online deposit refund email)

Folder: Bill To / Customer portal (10000040) · Refs: SV-12318 (S16-E1 G3) · Run 62

**Title:** An online deposit refunded after the Bill To changed emails only the shop

**Preconditions**
- The customer portal release with Bill To support is live, and the shop uses the customer portal; its online checkout is a test checkout marked "Sandbox".
- Sign in as a user whose role has 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can take deposits.
- In the customer portal, Settings: Payments → Payment Notifications is on, with a shop email address whose mailbox you can read.
- Three customers exist that no other test uses: "BT-S16-14 Fleet", the customer the work is for, with a portal contact "BT-S16-14 Fleet Contact" whose mailbox you can read; "BT-S16-14 Payer"; and "BT-S16-14 New Payer".
- Work order BT-S16-14, for "BT-S16-14 Fleet", is Approved, billed to "BT-S16-14 Payer", with no deposit taken.
- The test card is the payment provider's public test card that always asks for authentication: 4000 0027 6000 3184, any future expiry date, any 3-digit security code. (Asking for authentication gives you time to change the Bill To after you click "Pay" and before the payment goes through.)

**Steps**
1. Open work order BT-S16-14's Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).
2. Click "Add Deposit", type 25.00 in "Deposit Amount" and click "Collect In Portal".
3. In the customer portal tab that opens, in the "Collect a deposit" window, click "Continue online", then "Continue to checkout".
4. Type 4000 0027 6000 3184 in "Card number", any future date in "MM / YY", any 3 digits in "Security code", any name in "Name on card" and any ZIP code, then click "Pay".
5. Leave the test authentication window open. In the shop tab, open work order BT-S16-14, click the Customer card's "Bill To" field and pick "BT-S16-14 New Payer".
6. Go back to the checkout tab and complete the test authentication.
7. Reload work order BT-S16-14's Finance tab.
8. Open the shop's mailbox and the mailbox of "BT-S16-14 Fleet Contact".

**Expected Result**
- Step 1: The Finance tab shows no deposit.
- Step 2: The customer portal opens in a new tab with the "Collect a deposit" window for work order BT-S16-14, "Billed to" "BT-S16-14 Payer".
- Step 3: The checkout for CA$25.00 (or $25.00) opens, marked "Sandbox".
- Step 4: The test authentication window opens; the payment has not gone through yet.
- Step 5: The "Bill To" field reads "BT-S16-14 New Payer" (it is not locked, because no deposit is recorded yet).
- Step 6: The payment is taken, then refunded automatically, because the Bill To changed before the payment went through.
- Step 7: No $25.00 deposit is recorded on work order BT-S16-14.
- Step 8: The shop's mailbox has the refund email for the $25.00 deposit. "BT-S16-14 Fleet Contact" gets no refund email and no deposit email, because a deposit collected in the portal is not linked to a customer contact. Neither mailbox has a "payment received" email.

Source: Bill To PRD v35 (Confluence page 1003585538, 15 Dec 2026), S16-E1: "If the Bill To changes between that check and the payment going through (seconds for a card; a bank payment can take days to clear), the payment is taken, ShopView refuses to record the deposit with G3, and the portal refunds it automatically. This window is accepted for this release. The refund emails only the shop, for online and card-reader deposits alike. A deposit collected in the portal is not linked to a customer contact, so the customer gets no deposit emails, as today. No "payment received" email is sent. The platform fee is kept, as on every refund."
Not yet checked against a build.
AUTOMATION: HOLD - step 8 needs real mailboxes

Why this route: the test site's online checkout offers only Card and Apple Pay (seen in the test-execution lane's checkout picture, 15 Dec), so the bank route PRD v35 mentions is not available; a card that asks for authentication holds the payment after "Pay" until the tester completes it, which gives time to change the Bill To by hand.
