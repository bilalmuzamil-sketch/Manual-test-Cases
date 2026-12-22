# Ship To (FM) — what QuickBooks receives before Ship To, staging, 22 Dec 2026

These are the "before" records and pictures. After Ship To reaches staging, the tester repeats each record with the same data and compares it with the picture. Every comparison is "same as before", which the PRD states (S13-N1, S13-R2, S13-N3 and Release day). Nothing here is an expected result taken from the app.

- **Ship To was not on staging.** Checked at 14:53 UTC (v26.50.4-0ea8598), 15:08 UTC (v26.50.4-9a3b493) and, before QB-6, 17:20:54 UTC (v26.50.4-a60a7db): Edit Customer has no "Ship To" field.
- **All records were made on v26.50.4-9a3b493** or in the minutes after that version arrived (about 15:02 UTC). QB-6 was made later, on v26.50.4-a60a7db (17:22–17:24 UTC).
- **All of them reached QuickBooks**, within about a minute. Each was opened or listed there.
- The numbers, ids and times are in `records.json`; picture details are in `shots-qb.json`.

## The records

Every document is one part at $100.00 plus GST 5% $5.00 = **$105.00**.

| Record | ShopView location → QuickBooks company | Customer | ShopView number | QuickBooks number | What QuickBooks shows |
|---|---|---|---|---|---|
| **QB-1** invoice, QuickBooks customer has its own shipping address | Staging Heavy Duty - 9919 → STAGING Canada | ST-QB-1 Customer | S2-48488 | S2-48488 | Billing address: 100 ZZAUTOTEST Avenue SE, Calgary. Shipping to: 101 Shipping Lane NW, Edmonton (the QuickBooks customer's own) |
| **QB-2** credit memo from a work order invoice | Staging Heavy Duty - 9919 → STAGING Canada | ST-QB-2 Customer | invoice S2-48489, credit CM2-4925 | S2-48489, CM-4925(S2-48489) | Credit memo, Unapplied. Billing address only; the form has no shipping address box |
| **QB-3** part sale invoice and its full credit | Las Goku → QA 2 US | ST-QB-3 Customer | invoice PGOKU-3112, credit CMGOKU-4927 | PGOKU-3112, CM-4927(PGOKU-3112) | Billing address only on both, no shipping address. The credit memo's tax is $5.00, equal to ShopView's |
| **QB-4** credit refunded in cash | Staging Heavy Duty - 9919 → STAGING Canada | ST-QB-4 Customer | invoice S2-48490, credit CM2-4926 | S2-48490, CM-4926(S2-48490), a Cheque Expense, a $0.00 Payment | **A cheque for $105.00, not a refund receipt** (see below). Neither it nor the credit memo has a shipping address |
| **QB-5** invoice at a US location with ShopView tax | Las Goku → QA 2 US | ST-QB-5 Customer | SGOKU-48491 | SGOKU-48491 | Bill to: 500 ZZAUTOTEST Street, San Pablo. No shipping address. Sales tax $5.00, the ShopView tax |
| **QB-6** credit refunded in cash at a US location (the twin of QB-4) | Las Goku → QA 2 US | ST-QB-6 Customer | invoice SGOKU-48564, credit CMGOKU-4928 | SGOKU-48564, CM-4928(SGOKU-48564), a Check, a $0.00 Payment | **A check for $105.00 from Checking, not a refund receipt**, as in Canada. The credit memo shows "+ Shipping information" and no shipping address; its tax is $5.00 (rate shown California 8%) |

S2-48487 is an extra invoice for ST-QB-1 Customer, made before the QuickBooks shipping address was set. It appears in that customer's list but was not opened.

## Two findings to act on

**1. Refunding a credit does not send a refund receipt today (QB-4).** "Issue Refund" on a new credit reaches QuickBooks as:
- a credit memo (Applied),
- a **Cheque Expense** of $105.00 from Chequing, with the line "Customer Credit Refund: CM-4926" and no tax, and
- a $0.00 Payment that links the two.

The ShopView code (commit 9bacf397, 14 Dec 2026) sends a refund receipt only when the credit was made before the June 2026 credit change. No refund receipt appeared among STAGING Canada's sales transactions of the last 3 months. I read 567 of the 875 rows; the other 308 were not read.

The case **ST-S13-05 "A credit refunded as a refund receipt has no shipping address"** (PRD v22, S13-R2) therefore cannot be run with a new credit. The case has not been changed.

**2. The part sale credit carries ShopView's own tax (QB-3).** QuickBooks shows its rate as California 8%, but the credit memo's tax is $5.00. This agrees with question 10 on the PRD review page, which was already withdrawn on 22 Dec.

## Before you start

**Test users.** One per record: "ST-QB-n Tester" with the role "ST-QB-n Role". See Financial Data is on in every role.

| Record | Permissions |
|---|---|
| QB-1, QB-2, QB-4, QB-5, QB-6 | Customers: View. Work Orders: View, Create & Edit. Work Order Lines: Create & Edit. Pick Parts. Catalog/Inventory: View. Invoicing & Payments: View, Create & Edit |
| QB-3 | Customers: View. Part Sales: View, Create & Edit. Pick Parts. Catalog/Inventory: View. Invoicing & Payments: View, Create & Edit |

The customer page's Invoices tab is not shown to these users. Its pictures were taken as the staging administrator.

**Time zones, same on both sides of the comparison.**

| Where | App time zone | Browser time zone |
|---|---|---|
| ShopView at Staging Heavy Duty - 9919 | America/Edmonton | America/Edmonton |
| ShopView at Las Goku | America/Detroit | America/Detroit |
| QuickBooks, both companies | — | America/Edmonton |

**Las Goku needs four mappings first (QB-3 and QB-5), and they must be removed afterwards.** An administrator at Las Goku opens Administration → QuickBooks and sets:

| ShopView row | QuickBooks value |
|---|---|
| Labor | Services |
| Shop Supplies | Maintenance & Repair |
| Part | Pump |
| Tax GST | California |

All four were empty before. I set them at 14:57 UTC and emptied them again at 15:34:20 UTC; the page read back the same as before.

For QB-6 I set the same four again at 17:21:59 UTC and emptied them at 17:28:16 UTC; the read-back was the same as before, and the other settings did not change.

**Data already on staging.** Each record has its own customer (Net 30, no shop supplies, no other bill-to), contact "ST-QB-n Contact", unit "ST-QB-n Unit" and stock part ST-QB-n-P "ST-QB-n Part" (cost $60.00, sell price $100.00).

| Customer | Address | Taxes |
|---|---|---|
| ST-QB-1, 2, 4 Customer | 100, 200, 400 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada | Default (GST 5%) |
| ST-QB-3, 5 Customer | 300, 500 ZZAUTOTEST Street, San Pablo, California 94806, United States | GST (5%), chosen in Edit Customer |

## How to repeat each record

How it was done here: the users, customers, units, parts, work orders, and each work order's line and part request were created through the ShopView API. The part sale, and every pick, completion, invoice, payment and credit, was done on the screens as the test user. The "Prepare the work order" steps below are therefore the by-hand equivalent and were not clicked through; everything after them was.

### Work order invoice (first part of QB-1, QB-2, QB-4 and QB-5)

Prepare the work order:
1. Create a new work order for the record's customer and unit.
2. Add an approved line "ST-QB-n Part line" with no labor.
3. Add the part ST-QB-n-P to the line from stock, quantity 1, sell price $100.00.

Then:
1. On the Lines tab, press the part's pick button.
2. Press **Complete** on the line.
3. In "Tech stories", type "ZZAUTOTEST part fitted".
4. Press **Next**.
5. In "Missing Details", type a VIN no other unit uses, for example STQB1ZZAUTOTEST03. A VIN already in use brings up a merge warning. If this window does not open, the unit already has its VIN.
6. Press **Finish Work Order**.
7. Open the **Finance** tab.
8. Check the total is $105.00.
9. Press **Create Invoice**. The "New Customer Payment" window opens.
10. Reload the browser page to leave that window. **Do not close it with the X:** on the part sale the X removed the invoice, and I did not try it on a work order.

### QB-1

1. In QuickBooks, STAGING Canada, open ST-QB-1 Customer and check its shipping address is 101 Shipping Lane NW, Edmonton, Alberta T5J 0N3. It is already set there (Customers → Edit → Addresses, "Same as billing address" unticked).
2. As ST-QB-1 Tester at Staging Heavy Duty - 9919, make a work order invoice as above.
3. In QuickBooks, open the new invoice from the customer's Transaction List.
4. Compare the Billing address, Shipping to, tax and total with `st-qb1-04-quickbooks-invoice.png`.

### QB-2

1. As ST-QB-2 Tester at Staging Heavy Duty - 9919, make a work order invoice as above.
2. On the Finance tab, open the invoice's ⋮ menu.
3. Choose **Issue Credit**.
4. Choose **Issue Store Credit**, with the whole part returned.
5. Type the reason "ZZAUTOTEST part returned".
6. Press the window's confirm button.
7. In QuickBooks, open the new credit memo and compare it with `st-qb2-03-quickbooks-credit-memo.png`.

### QB-3 (after the Las Goku mapping)

1. As ST-QB-3 Tester at Las Goku, open Parts → Part Sales.
2. Press **New Part Sale**.
3. Choose ST-QB-3 Customer.
4. Press **Save**.
5. Press **Add Part**.
6. Choose ST-QB-3-P.
7. Type 100 as the Sell Price. The app suggests $133.33.
8. Type Amount 1 in the bin "General Storage".
9. Press **Save & Close**.
10. Press **Authorize**.
11. Press **Pick**.
12. Open the **Finance** tab.
13. Press **Create Invoice**. The "New Customer Payment" window opens. **Do not close it with the X: that removes the invoice.**
14. Choose the Payment Method "Charge Account".
15. Press **Charge Account**. The part sale reads Invoiced and stays unpaid.
16. Open the ⋮ menu.
17. Choose **Issue Credit**.
18. Choose "Parts are being returned" and **Issue Store Credit**, for the whole part.
19. Type the reason "ZZAUTOTEST part returned".
20. Press **Issue Credit**.
21. In QuickBooks, QA 2 US, compare the invoice with `st-qb3-03-quickbooks-invoice.png` and the credit memo with `st-qb3-05-quickbooks-credit-memo.png`.

### QB-4

1. As ST-QB-4 Tester at Staging Heavy Duty - 9919, make a work order invoice as above, but stay in the "New Customer Payment" window at step 10.
2. Choose the Payment Method "Cash".
3. Type the Reference Number "ST-QB-4 cash".
4. Press **Make Payment** ($105.00).
5. On the work order's Finance tab, open the invoice's ⋮ menu.
6. Choose **Issue Credit**.
7. Choose **Issue Refund**.
8. Choose the payment method "Cash".
9. Type the reason "ZZAUTOTEST part returned, cash refund".
10. Press the window's confirm button.
11. In QuickBooks, compare the customer's Transaction List with `st-qb4-02-quickbooks-customer-list.png`, the credit memo with `st-qb4-03-quickbooks-credit-memo.png` and the cheque with `st-qb4-04-quickbooks-refund-cheque.png`.

### QB-5 (after the Las Goku mapping)

1. As ST-QB-5 Tester at Las Goku, make a work order invoice as above.
2. In QuickBooks, QA 2 US, open the new invoice and compare it with `st-qb5-03-quickbooks-invoice.png`.
3. Open **See the math** and compare it with `st-qb5-04-quickbooks-invoice-see-the-math.png`.

**Tax at QA 2 US.** Automated Sales Tax is on. Its settings list two agencies (Alabama Department of Revenue, California Department of Tax and Fee Administration) and the custom rate "California" 8%, which belongs to the Alabama agency. "See the math" shows only "California (8%)" and no split by agency, so there is no agency split to compare. "Location of Sale" is the QuickBooks company's own address, not the shop's.

### QB-6 (after the Las Goku mapping), the US twin of QB-4

Test user ST-QB-6 Tester (role ST-QB-6 Role, the same permissions as QB-4). Customer ST-QB-6 Customer, 600 ZZAUTOTEST Street, San Pablo, California 94806, United States, Taxes GST (5%) chosen in Edit Customer. Contact ST-QB-6 Contact, unit ST-QB-6 Unit, stock part ST-QB-6-P "ST-QB-6 Part" (cost $60.00, sell $100.00). VIN used: STQB6ZZAUTOTEST01.

1. As ST-QB-6 Tester at Las Goku, make a work order invoice as above, but stay in the "New Customer Payment" window at step 10.
2. Choose the Payment Method "Cash".
3. Type the Reference Number "ST-QB-6 cash".
4. Press **Make Payment** ($105.00).
5. On the work order's Finance tab, open the invoice's ⋮ menu.
6. Choose **Issue Credit**.
7. Choose **Issue Refund**, with the whole part returned.
8. Choose the payment method "Cash".
9. Type the reason "ZZAUTOTEST part returned, cash refund".
10. Press **Issue Refund**.
11. In QuickBooks, QA 2 US, compare the customer's Transaction List with `st-qb6-02-quickbooks-customer-list.png`, the credit memo with `st-qb6-03-quickbooks-credit-memo.png` and the check with `st-qb6-04-quickbooks-refund-check.png`.

What QA 2 US received (17:23 UTC): Invoice SGOKU-48564 $105.00 Paid; Payment "ST-QB-6 cash" $105.00; Credit Memo CM-4928(SGOKU-48564) −$105.00 Applied (refund status PAID); a **Check** of $105.00 from Checking to ST-QB-6 Customer, category Accounts Receivable, line "Customer Credit Refund: CM-4928", Tax not ticked; and a $0.00 Payment. Both the check and the $0.00 payment carry the memo "Refund of credit CM-4928 — ZZAUTOTEST part returned, cash refund — ST-QB-6 Tester". So a US cash refund arrives the same way as the Canadian one in QB-4: a credit memo plus a check, no refund receipt. Reports → Unexported Items at Las Goku did not list any of them.

## Checking that old invoices are not sent again (S13-N3)

After the release, these documents should still appear once each, with the same amounts and addresses: S2-48487, S2-48488, S2-48489, S2-48490, PGOKU-3112, SGOKU-48491, SGOKU-48564 and the four credit memos. **Do not edit, credit or delete them before that check.** Make new ones for the repeats above.

## Not taken

- **A refund receipt**: a new credit does not produce one (finding 1).
- **A tax split by agency**: QuickBooks does not show one on the invoice.

## Pictures

QuickBooks pictures hide the signed-in person's name and email. Every picture carries the caption strip with user, location, time zones, time and version.

| Picture | What it shows | User | Taken |
|---|---|---|---|
| `st-qb1-01-shopview-invoice.png` | ShopView: work order S2-48488 Finance tab, invoice INV-S2-48488 of ST-QB-1 Customer after Create Invoice | ST-QB-1 Tester | 2026-12-22 15:05:42 UTC |
| `st-qb1-02-quickbooks-customer-addresses.png` | QuickBooks customer ST-QB-1 Customer, Customer Details: billing address in Calgary and its own, different shipping address in Edmonton (set in QuickBooks after the first invoice) | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:13:39 UTC |
| `st-qb1-03-quickbooks-customer-list.png` | QuickBooks customer ST-QB-1 Customer in STAGING Canada, Transaction List: Invoice S2-48487 (made before the shipping address was set) and Invoice S2-48488 (made after), $105.00 each | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:33:12 UTC |
| `st-qb1-04-quickbooks-invoice.png` | QuickBooks invoice S2-48488 (22/12/2026, $100.00 + 5% tax $5.00 = $105.00) opened in its full form: Billing address = the ShopView customer address (Calgary); Shipping to = the QuickBooks customer's own shipping address (Edmonton), filled in by QuickBooks | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:13:58 UTC |
| `st-qb2-01-shopview-issue-credit.png` | ShopView: Issue Credit window on work order S2-48489 (ST-QB-2 Customer), outcome Issue Store Credit, 1 part, subtotal $100.00, tax $5.00, total $105.00 | ST-QB-2 Tester | 2026-12-22 15:09:19 UTC |
| `st-qb2-02-quickbooks-customer-list.png` | QuickBooks customer ST-QB-2 Customer in STAGING Canada, Transaction List: Invoice S2-48489 $105.00 and Credit Memo CM-4925(S2-48489) -$105.00, Unapplied | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:33:41 UTC |
| `st-qb2-03-quickbooks-credit-memo.png` | QuickBooks credit memo CM-4925(S2-48489) (22/12/2026, $100.00 + 5% tax $5.00 = $105.00) opened in its full form: Billing Address = the ShopView customer address; the form has no shipping address box | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:12:36 UTC |
| `st-qb2-04-shopview-customer-invoices-tab.png` | ShopView: ST-QB-2 Customer, Invoices tab, listing invoice S2-48489 and credit memo CM-4925 (signed in as the administrator; the Invoices tab is not shown to ST-QB-2 Tester) | Admin Shopview (staging admin) | 2026-12-22 15:14:14 UTC |
| `st-qb3-01-shopview-part-sale-invoice.png` | ShopView part sale invoice INV-PGOKU-3112 for ST-QB-3 Customer at Las Goku, status Invoiced: part $100.00, GST (5%) $5.00, total $105.00 | ST-QB-3 Tester | 2026-12-22 15:29:11 UTC |
| `st-qb3-02-shopview-issue-credit.png` | ShopView Issue Credit window on part sale PGOKU-3112: Issue Store Credit, whole part returned, subtotal $100.00, tax $5.00, total $105.00 | ST-QB-3 Tester | 2026-12-22 15:29:47 UTC |
| `st-qb3-03-quickbooks-invoice.png` | QuickBooks invoice PGOKU-3112 in QA 2 US (12/22/2026): Bill to = the ShopView customer address; Location of Sale = the QuickBooks company's own address; no shipping address ("Add shipping info"); subtotal $100.00, sales tax $5.00 (the ShopView tax), invoice total $105.00 | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:30:03 UTC |
| `st-qb3-04-quickbooks-customer-list.png` | QuickBooks customer ST-QB-3 Customer in QA 2 US, Transaction List: Invoice PGOKU-3112 and its Credit Memo | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:30:39 UTC |
| `st-qb3-05-quickbooks-credit-memo.png` | QuickBooks credit memo CM-4927(PGOKU-3112) in QA 2 US (12/22/2026), for the whole part sale: Billing Address = the ShopView customer address; no shipping address ("+ Shipping information"); subtotal $100.00, tax $5.00 (equal to the ShopView tax, although the QuickBooks rate shown is California 8%), total $105.00 | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:31:06 UTC |
| `st-qb3-06-shopview-customer-invoices-tab.png` | ShopView customer ST-QB-3 Customer, Invoices tab (as Admin): invoice PGOKU-3112 $105.00 and its credit memo, shown as CMGOKU-4927, -$105.00, Unapplied | Admin Shopview (staging admin) | 2026-12-22 15:32:38 UTC |
| `st-qb4-01-shopview-issue-refund.png` | ShopView: Issue Credit window on paid work order S2-48490 (ST-QB-4 Customer), outcome Issue Refund, payment method Cash, 1 part, subtotal $100.00, tax $5.00, total $105.00 | ST-QB-4 Tester | 2026-12-22 15:17:18 UTC |
| `st-qb4-02-quickbooks-customer-list.png` | QuickBooks customer ST-QB-4 Customer, Transaction List: Invoice S2-48490 $105.00 Paid; Payment "ST-QB-4 cash" $105.00; Credit Memo CM-4926(S2-48490) -$105.00 Applied; Cheque Expense $105.00 and Payment $0.00, both with memo "Refund of credit CM-4926" | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:19:06 UTC |
| `st-qb4-03-quickbooks-credit-memo.png` | QuickBooks credit memo CM-4926(S2-48490) ($100.00 + 5% tax $5.00 = $105.00) opened in its full form: Billing Address = the ShopView customer address; no shipping address box | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:21:11 UTC |
| `st-qb4-04-quickbooks-refund-cheque.png` | QuickBooks Cheque of 22/12/2026 for $105.00 to ST-QB-4 Customer, Chequing, line "Customer Credit Refund: CM-4926" to Accounts Receivable: Mailing address = the ShopView customer address; Amounts are Out of Scope of Tax, no tax | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:20:17 UTC |
| `st-qb4-05-shopview-customer-invoices-tab.png` | ShopView: ST-QB-4 Customer, Invoices tab with "Open only" off, listing paid invoice S2-48490 and refunded credit CM2-4926 (signed in as the administrator) | Admin Shopview (staging admin) | 2026-12-22 15:18:48 UTC |
| `st-qb5-01-shopview-invoice.png` | ShopView: work order SGOKU-48491 Finance tab at Las Goku, invoice INV-SGOKU-48491 of ST-QB-5 Customer: part $100.00, GST 5% $5.00, total $105.00 | ST-QB-5 Tester | 2026-12-22 15:20:25 UTC |
| `st-qb5-02-quickbooks-customer-list.png` | QuickBooks customer ST-QB-5 Customer in QA 2 US, Transaction List: Invoice SGOKU-48491 $105.00, Due in 30 days | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:22:15 UTC |
| `st-qb5-03-quickbooks-invoice.png` | QuickBooks invoice SGOKU-48491 in QA 2 US (12/22/2026) opened in its full form: Bill to = the ShopView customer address; Location of Sale = the QuickBooks company's own address; no shipping address ("Add shipping info"); subtotal $100.00, sales tax $5.00 (the ShopView tax, although the QuickBooks rate shown is California 8%), invoice total $105.00 | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:24:09 UTC |
| `st-qb5-04-quickbooks-invoice-see-the-math.png` | QuickBooks invoice SGOKU-48491, "See the math" panel ("How your sales tax is calculated"): sales tax rate California (8%); no split by agency is listed | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:24:25 UTC |
| `st-qb5-05-quickbooks-sales-tax-settings.png` | QA 2 US Sales tax settings: automated sales tax is on (two tax agencies; custom rate California 8%, agency Alabama Department of Revenue) | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 15:25:46 UTC |
| `st-qb5-06-shopview-invoice-totals.png` | ShopView invoice SGOKU-48491 for ST-QB-5 Customer at Las Goku (seen as Admin, whole page): part $100.00, GST (5%) $5.00, total $105.00 | Admin Shopview (staging admin) | 2026-12-22 15:34:05 UTC |
| `st-qb6-01-shopview-issue-refund.png` | ShopView: Issue Credit window on paid work order SGOKU-48564 (ST-QB-6 Customer) at Las Goku, outcome Issue Refund, payment method Cash, 1 part, subtotal $100.00, tax $5.00, total $105.00 | ST-QB-6 Tester | 2026-12-22 17:23:37 UTC |
| `st-qb6-02-quickbooks-customer-list.png` | QuickBooks customer ST-QB-6 Customer in QA 2 US, Transaction List: Invoice SGOKU-48564 $105.00 Paid; Payment "ST-QB-6 cash" $105.00; Credit Memo CM-4928(SGOKU-48564) -$105.00 Applied; Check $105.00 Paid and Payment $0.00 Closed, both with memo "Refund of credit CM-4928 — ZZAUTOTEST part returned, cash refund — ST-QB-6 Tester" | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 17:26:02 UTC |
| `st-qb6-03-quickbooks-credit-memo.png` | QuickBooks credit memo CM-4928(SGOKU-48564) in QA 2 US (12/22/2026) opened in its full form: Refund status PAID; Billing Address = the ShopView customer address (600 ZZAUTOTEST Street, San Pablo); no shipping address, only the link "+ Shipping information"; Location of Sale = the QuickBooks company address (123 Sierra Way, San Pablo); line "ST-QB-6 Part" $100.00 taxable; tax rate California (8%) but tax $5.00 (the ShopView tax); total $105.00 | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 17:26:19 UTC |
| `st-qb6-04-quickbooks-refund-check.png` | QuickBooks Check of 12/22/2026 in QA 2 US for $105.00 to ST-QB-6 Customer from Checking: Mailing address = the ShopView customer address; one category line Accounts Receivable "Customer Credit Refund: CM-4928" $105.00, Tax not ticked; memo "Refund of credit CM-4928 — ZZAUTOTEST part returned, cash refund — ST-QB-6 Tester" | QA lead's QuickBooks sandbox login (hidden) | 2026-12-22 17:27:11 UTC |
| `st-qb6-05-shopview-customer-invoices-tab.png` | ShopView: ST-QB-6 Customer, Invoices tab with "Open only" off, listing paid invoice SGOKU-48564 and refunded credit (signed in as the administrator) | Admin Shopview (staging admin) | 2026-12-22 17:24:46 UTC |
