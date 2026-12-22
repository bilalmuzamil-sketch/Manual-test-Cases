# QA 1 CA in QuickBooks, look only (22 Dec 2026, 15:37–15:45 UTC)

**Result: the qb1 location South Dallas Service Center is connected to QA 1 CA** (QuickBooks company id 9341457601009222). The record ids ShopView holds on qb1 are the ids of the same records in QA 1 CA. Nothing was changed in QuickBooks.

## Company

- **Name:** QA 1 CA (legal name also QA 1 CA)
- **Country:** Canada. The address is Cooksville, Ontario, the home currency is CAD, and the sales tax agency is Canada Revenue Agency.

## Proof: qb1 compared with QA 1 CA

The qb1 side is `rows.json`, read today at 15:13–15:16 UTC from a QuickBooks list last updated at 15:09 UTC.

| What | qb1, South Dallas Service Center | QA 1 CA | Same? |
|---|---|---|---|
| Account "Customer Deposits", id | 1150040000 | 1150040000 | Yes |
| Product "Customer Credit", id | 31 | 31 | Yes |
| Product "Customer Deposit", id | 30 | 30 | Yes |
| Product "Fees", id | 32 | 32 | Yes |
| Product "Discount", id | 33 | 33 | Yes |
| Product "Parts", id | 29 | 29 | Yes |
| Number of customers | 686 | 686 | Yes |
| Number of vendors | 38 | 38 | Yes |
| Classes | Admin, East, North, South, West | Admin, East, North, South, West | Yes |
| Customers "A & J Truck & Trailer Repair" and "Aberdeen Diesel Services LLC" | present | present | Yes |
| Tax codes GST, HST ON, Zero-rated, Exempt | offered | present | Yes |
| Number of accounts | 95 offered | 95 (one, Subcontracted Services, is listed on both pages) | Yes |
| Number of products | 26 offered | 7 active | **No, see below** |

**Open point: Labor and Misc.** qb1 maps Labor to the product "Labor" (id 28), and Shop Supplies and Sublet to "Misc" (id 13). QA 1 CA's list of active products has neither, and searching for each name found nothing. I did not get the inactive products to show, so I do not know whether they were made inactive or are left off this list for another reason. Before the Ship To QuickBooks cases run on qb1, send one invoice with a labor line and check that it arrives.

## Sales tax codes

From Sales Tax → Manage sales tax, one agency (Canada Revenue Agency, GST/HST):

| Code | On sales | On purchases |
|---|---|---|
| GST | 5% | 5% |
| HST ON | 13% | 13% |
| Zero-rated | 0% | 0% |
| Exempt | 0% | 0% |

There is no HST BC code and no 7% code, which agrees with the leftovers in `MAPPING.md`. qb1 also offers "Out of Scope" and "GST/HST Adjustment"; this page does not list them.

## Newest 20 invoices

From Sales transactions, Type "Invoices", newest date first (195 invoices in the last 3 months). None is a Ship To record; the numbers start with S12289 or P12289.

| Date | Number | Amount (CAD) |
|---|---|---|
| 16 Dec 2026 | P12289-578 | $80.00 |
| 16 Dec 2026 | P12289-577 | $230.00 |
| 16 Dec 2026 | S12289-21259 | $210.00 |
| 16 Dec 2026 | S12289-21258 | $210.00 |
| 16 Dec 2026 | S12289-21257 | $90.00 |
| 15 Dec 2026 | S12289-21250 | $157.50 |
| 15 Dec 2026 | S12289-21228 | $157.50 |
| 15 Dec 2026 | S12289-21219 | $105.00 |
| 15 Dec 2026 | S12289-21218 | $174.04 |
| 15 Dec 2026 | S12289-21216 | $210.00 |
| 15 Dec 2026 | S12289-21217 | $95.50 |
| 15 Dec 2026 | S12289-21215 | $95.50 |
| 15 Dec 2026 | S12289-21214 | $210.00 |
| 15 Dec 2026 | S12289-21194 | $174.04 |
| 15 Dec 2026 | S12289-21177 | $174.04 |
| 15 Dec 2026 | S12289-21168 | $95.50 |
| 15 Dec 2026 | S12289-21166 | $95.50 |
| 15 Dec 2026 | S12289-21164 | $160.00 |
| 15 Dec 2026 | S12289-21162 | $95.50 |
| 15 Dec 2026 | S12289-21159 | $95.50 |

## Chart of accounts (95)

- **Bank:** Chequing
- **Accounts receivable:** Accounts Receivable; Accounts Receivable (A/R) - USD
- **Current assets:** Inventory Asset; Prepaid expenses; Uncategorised Asset; Uncategorized Asset; Undeposited Funds
- **Property, plant and equipment:** Accumulated Depreciation; Furniture and Equipment; Leasehold Improvements; Vehicles
- **Accounts payable:** Accounts Payable; Accounts Payable (A/P) - HKD
- **Credit card:** Visa Credit Card
- **Other current liabilities:** Customer Deposits; GST/HST Payable; GST/HST Suspense
- **Long-term liabilities:** Note Payable
- **Equity:** Opening Balance Equity; Owner's Equity; Owner's Equity - Contributions; Owner's Equity - Draws; Retained Earnings
- **Income:** Billable Expense Income; Billable Expenses Income; Commission Income; Discounts given; Fees Billed; Markup; Refunds-Allowances; Sales; Sales Discounts; Sales of Product Income; Services; Unapplied Cash Payment Income; Uncategorised Income; Uncategorized Income
- **Cost of goods sold:** Commissions Paid; Cost of Goods Sold; Cost of sales; Cost of Sales - billable expenses; Entertainment Booking Fees paid on behalf of clients; Inventory Shrinkage; Merchant Account Fees; Printed Materials purchased for clients; Venue Fees paid on behalf of clients
- **Expenses:** Advertising; Bank charges; Business Licenses and Permits; Charitable Contributions; Commissions and fees; Computer and Internet Expenses; Continuing Education; Dues and Subscriptions; Equipment rental; Insurance; Insurance Expense; Insurance Expense-General Liability Insurance; Insurance Expense-Health Insurance; Insurance Expense-Life and Disability Insurance; Interest expense; Janitorial Expense; Legal and professional fees; Meals and entertainment; Office expenses; Printing and Reproduction; Professional Fees; Promotional; Purchases; Rent Expense; Rent or lease payments; Repair and maintenance; Stationery and printing; Subcontracted Services; Supplies; Taxes - Property; Taxes and Licenses; Telephone Expense; Travel; Travel Expense; Travel meals; Unapplied Cash Bill Payment Expense; Uncategorised Expense; Uncategorized Expense; Utilities; Utilities - Electric & Gas; Utilities - Water
- **Other income:** Interest earned; Other Portfolio Income
- **Other expense:** Ask My Accountant; Depreciation Expense; Exchange Gain or Loss; Miscellaneous; Penalties and settlements
