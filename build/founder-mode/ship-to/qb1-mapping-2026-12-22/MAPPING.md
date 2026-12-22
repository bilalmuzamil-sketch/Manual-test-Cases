# Ship To — QuickBooks mapping on qb1, South Dallas Service Center (22 Dec 2026)

- **Site:** https://qb1.qa.shopview.com, Administration → QuickBooks. Its API host, read fresh with `signin_check.mjs`, is **sv13430api.qa.shopview.com**, and the version marker is **v26.50.3-2d2209a**. That is the Ship To branch, the same back end as sv13430.qa.shopview.com.
- **Signed in:** with the branch quick-login as Admin (template "administrator", 60 permissions). I switched location with the profile menu → **Change Location → South Dallas Service Center**.
- **Location:** South Dallas Service Center (`b3c8c820`). Country **CA**, time zone America/Edmonton.
- **Connected:** yes.
  - The page has no Connect button and says "Updated from QuickBooks 6 minutes ago".
  - ShopView's own check reads `quickBooksConnected: true`, with the fee and discount items mapped.
  - Nothing was disconnected or reconnected. QuickBooks/Intuit was not opened.
- **Read at:** 15:13–15:16 UTC.

## Result: nothing needed a new mapping that QuickBooks could supply

| | Rows |
|---|---|
| Already mapped, left as they are | **23** (7 Accounts, 4 Customer Money / Fees & Discounts items, 5 Products and Services with their class/COGS, 6 Taxes, Default class) |
| Empty, and QuickBooks has nothing to match | **2** |
| Mapped to a QuickBooks code that no longer exists, and there is no replacement | **1** |
| Changed by me | **0** (Save not pressed) |

Every Accounts row was already mapped to an account of the right type:
- Account Receivable → (Accounts Receivable) Accounts Receivable
- Inventory Asset → (Other Current Asset) Inventory Asset
- Received Payments → (Other Current Asset) Undeposited Funds
- Refunds Paid From → (Bank) Chequing
- Cost of Parts and Cost of Goods (tax) → (Cost Of Goods Sold) Cost Of Goods Sold
- Customer Deposits Liability → (Other Current Liability) Customer Deposits

The taxes the location uses are mapped where QuickBooks has a match:
- Exempt → Exempt
- Zero Tax → Exempt
- GST → GST
- ZZ PRDVAL QB GST 5% 42760 → GST
- ZZ PRDVAL QB HST 13% 42760 → HST ON
- Zero Rated → Zero-Rated

The full list, before → after, is in `rows.json`.

## Leftovers, and why

| ShopView row | Shown now | Why it is left |
|---|---|---|
| Taxes: **ZZ PRDVAL ShipTo tax 7% 85427** | empty ("Select Tax") | QuickBooks offers only **Exempt, GST, GST/HST Adjustment, HST ON, Out of Scope, Zero-rated** (`07`). None is a 7% tax (for example a BC PST code). An invoice that charges this tax will probably not sync until a matching code exists in the QuickBooks company. |
| Taxes: **HST BC** | **"Deleted In QuickBooks (ID 8)"** — "This no longer exists in QuickBooks. Pick a replacement." | This row is behind the banner *"1 mapping points to QuickBooks items that no longer exist. Syncs that use them may fail."* The company has no HST BC code (only HST ON), so there is nothing correct to pick (`05`). |
| Other: **Location** | empty | The QuickBooks Location list is empty ("No results"); the company has no QuickBooks locations (`06`). |

Ship To cases that use a British Columbia address with a 7% or HST BC tax would need one of two fixes before they can sync on qb1:
- a matching tax code added in the QuickBooks company, or
- a different ShopView tax on the work order.

## Which QuickBooks company (hints, not proof)

- The chart of accounts is Canadian: "(Bank) Chequing", "GST/HST Payable" and the "Uncategorised" spelling.
- The tax codes are the Canadian set (GST, HST ON, Zero-rated, Out of Scope).
- The classes are Admin, East, North, South and West.
- Its 686 QuickBooks customers include **"A & J Truck & Trailer Repair"** and **"Aberdeen Diesel Services LLC"**. On 9 Dec the playbook tied those two customers to **QA 1 CA**. This is names only.
- **Expected QA 1 CA (QA lead's rule: qb1 with a CA location). Not proved:** proving it needs a matching invoice in QuickBooks, and QuickBooks was not opened.
- Change since 9 Dec: the playbook then recorded South Dallas on qb1 as **not** linked and Fort Worth as linked. Today it is the other way round.

## Other locations on qb1 (look only)

The organization has only two locations:

| Location | Country | QuickBooks |
|---|---|---|
| South Dallas Service Center | CA | connected (above) |
| Fort Worth Fleet Center | CA | **not connected** (Connect offered) |

**There is no US location on qb1.** The two Ship To cases that need a US QuickBooks company with Automated Sales Tax (C10005767, C10005768) cannot run on qb1 as it is now. They need one of these:
- a US location connected to a US company on this branch, or
- another QA site, which the developer would name.

## Pictures

| File | What it shows |
|---|---|
| `01-quickbooks-page-before-top.png` | Administration → QuickBooks at South Dallas Service Center, top of the page with the "1 mapping points to QuickBooks items that no longer exist" banner |
| `02-quickbooks-page-before-full.png` | The whole page before (all sections) |
| `03-quickbooks-page-after-reload-full.png` | The whole page after a reload. Nothing changed, because nothing was saved |
| `04-row-shipto-tax-7-no-quickbooks-code.png` | The "ZZ PRDVAL ShipTo tax 7% 85427" row, empty |
| `05-row-hst-bc-deleted-in-quickbooks.png` | The "HST BC" row: "Deleted In QuickBooks (ID 8)" |
| `06-row-location-no-quickbooks-locations.png` | The "Location" row, empty |
| `07-quickbooks-tax-codes-offered.png` | The QuickBooks tax list opened on the 7% row (nothing picked): Exempt, GST, GST/HST Adjustment, HST ON, Out of Scope, Zero-rated |
