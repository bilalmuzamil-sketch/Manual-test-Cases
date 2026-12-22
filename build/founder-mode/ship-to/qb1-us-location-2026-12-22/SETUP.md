# Ship To: a US location on qb1 connected to QuickBooks "QA 1 US" (22 Dec 2026)

Ship To feature squad. Set-up work only. Nothing here judges a result against the PRD; it records what the screens showed.

- **Site:** https://qb1.qa.shopview.com, API host sv13430api.qa.shopview.com (the same back end as https://sv13430.qa.shopview.com). Version marker **v26.50.3-2d2209a**.
- **Signed in:** branch quick-login as **Admin** (template "administrator").
- **QuickBooks:** sandbox https://sandbox.qbo.intuit.com with the QA lead's sandbox sign-in. The sign-in is kept in /tmp only and its name and email are hidden in every picture.
  - The session in `/tmp/intuit/qb-qa1us-state.json` was used throughout and saved back after every run. It is left on company **QA 1 US**.
  - `/tmp/intuit/qb-stqb-state.json` had expired (Intuit's "Let's get you in to QuickBooks" page). No password was typed. QA 1 CA was reached instead from the live QA 1 US session: Settings (gear) → **Switch company** → "Choose your company" lists QA 1 CA, QA 1 US, QA 2 CA, QA 2 US, Sandbox Company US f5a8 and STAGING Canada.
- Times are UTC. Nothing was sent by email.

## 1. The new US location

The check first: Settings → Locations listed only **South Dallas Service Center** (CA, Quebec) and **Fort Worth Fleet Center** (CA, New Brunswick). No US location existed, active or inactive. Neither existing location was changed.

**Its own tax first.** Settings → Taxes → **New Tax**:

| Field | Value |
|---|---|
| Name | ZZAUTOTEST Ship To US CA 7.25% |
| Rate Name / Rate | California sales tax / 7.25 |
| Tax Labor | on |
| Tax Parts | on |
| Tax Shop Supplies | off |

**Then the location.** Settings → Locations → **New Location** → Save & Close:

| Field | Value |
|---|---|
| Name | **ZZAUTOTEST Ship To US** (id fa9c21cd-8dcb-433f-9823-0644aae803ea) |
| Address 1 | 1 Dr Carlton B Goodlett Pl |
| City | San Francisco |
| State/Province | California |
| Country | United States |
| ZIP/Postal Code | 94102 |
| Timezone | America/Los_Angeles |
| Telephone | (415) 555 - 0142 |
| Taxes | ZZAUTOTEST Ship To US CA 7.25% |
| Sales Tax Rounding | Line By Line (Default), left as it was |
| Everything else | left empty or at its default |

- The dialog asked for no currency.
- Admin was enrolled in the new location automatically: the profile menu → Change Location lists it.

Why California: QA 1 US's own business address is **123 Sierra Way, San Pablo CA 87999**, and California is one of its two tax agencies.

Pictures: `l01-new-tax-filled.png`, `l02-taxes-list-after.png`, `l03-new-location-filled.png`, `l04-locations-list-after.png`.

## 2. Connecting it to QA 1 US

Click path:
1. Profile menu → **Change Location: …** → ZZAUTOTEST Ship To US.
2. Settings → QuickBooks. The page shows the green "Connect to QuickBooks" button (`c01-us-location-quickbooks-before.png`).
3. Press it. A pop-up opens Intuit's **"Please select your company"** page (appcenter.intuit.com, ShopView's QA app, sign-in scopes "accounting openid profile email phone address", return address on qb-auth.qa.shopview.com) (`c03-intuit-consent-before-connect.png`).
4. Type **QA 1 US** in "Search for a company". QA 1 US was the only match.
   - Under the box, Intuit showed **"Apps already connected to QA 1 US"**: ShopView's QA app was already linked to QA 1 US before this.
   - No warning appeared about breaking another connection.
5. Press **Next**. Intuit closed the pop-up straight away and showed no second consent page.

**Proof it connected:**
- The US location's QuickBooks settings no longer offer Connect.
- They read QA 1 US's lists: 31 customers; taxes CA-Contra Costa-Contra Costa-San Pablo, California, Out of scope, Tucson, TAX, NON, CustomSalesTax; the sample company's accounts and items.
- Last refresh 16:02:22 UTC, status idle.

**South Dallas Service Center was not touched.** It stayed connected throughout (its last refresh was 15:56:52 UTC, and later reads showed it still connected). Fort Worth Fleet Center stays unconnected.

## 3. QuickBooks QA 1 US: Sales tax set-up (finished)

Path: QuickBooks QA 1 US → Sales Tax. The page read "Let's set up your new and improved sales tax centre — You're just 2 steps away".

1. **Get started.** Step 1 "Here's the address we have for you": Business address **123 Sierra Way, San Pablo CA 87999**. Kept as it was → **Next**.
2. Step 2 "Bulk matching". Each old rate was tied to its new agency:

   | Old rate | Rate | Old agency | New official agency chosen |
   |---|---|---|---|
   | California | 8% | Board of Equalization | California Department Of Tax And Fee Administration (State) |
   | Tucson City (in "Tucson (combined rate)") | 2% | Arizona Dept. of Revenue | Arizona Department Of Revenue (State) |
   | AZ State tax (in "Tucson (combined rate)") | 7.1% | Arizona Dept. of Revenue | Arizona Department Of Revenue (State) |

3. **Next.** "Review your rates" listed California 8%, Tucson City 2% and AZ State tax 7.1%, each under its new agency.
4. **Save** → "You're all set!" → **Continue**.

**Result:**
- Sales Tax → Overview shows "Registered 2, Tax agencies setup" and the banner "Your sales tax due may be wrong because information is missing for some agencies — Fix now". Filing frequency is "Not set"; I left it.
- Sales Tax → Sales tax settings: Tax agencies **Arizona Department of Revenue** and **California Department of Tax and Fee Administration** (start 01/01/2012, Accrual). Custom rates "California" 8% (California agency) and "Tucson (combined)" 9.10%.

**States QA 1 US collects in:** California and Arizona only. Sales Tax → Economic nexus lists every other state with no agency set up. Texas already shows one $100.00 sale from another session.

| Use | State | A real street address to use |
|---|---|---|
| Collecting (for C10005767) | California | 1 Frank H Ogawa Plaza, Oakland, CA 94612 (Oakland City Hall; the proof customer uses it) |
| Collecting, second choice | Arizona | 255 W Alameda St, Tucson, AZ 85701 (Tucson City Hall) |
| Not collecting (for C10005768) | Texas, has a sales tax but no agency in QA 1 US | 301 W 2nd St, Austin, TX 78701 (Austin City Hall) |
| Not collecting, second choice | Oregon, has no sales tax | 1221 SW 4th Ave, Portland, OR 97204 (Portland City Hall) |

Pictures: `u02-qa1us-sales-tax-before.png`, `u03-sales-tax-step1-business-address.png`, `u04-sales-tax-step2-agencies.png`, `u05-sales-tax-step2-agencies-chosen.png`, `u06-sales-tax-after-step2-next.png`, `u07-sales-tax-after-setup.png`, `f04-qa1us-economic-nexus.png`, `f11-qa1us-sales-tax-settings.png`.

**QA 1 US company setting changed (needed for credits):**
- Change: Settings (gear) → Account and settings → **Advanced** → Automation → **"Automatically apply credits" On → Off** and **"Automatically apply bill payments" On → Off** → Save.
- Why: ShopView's Unexported Items at the US location showed three credit memos from another session (CM-4405, CM-4406, CM-4407, customer "ZZ PRDVAL ShipTo US 9757") stopped with: *"QuickBooks is set to automatically apply credits and payments, which would auto-apply this credit to the wrong invoice. Turn both settings off in QuickBooks (Account and Settings → Advanced → Automation) and retry."*
- The ShopView QuickBooks page's Deposit Sync box also asks for these to be off.
- Those three items were not retried by me. They belong to the other session.
- Pictures: `f05-qa1us-settings-advanced-automation.png`, `f06-qa1us-automation-edit-before.png`, `f07-qa1us-automation-edit-after.png`, `f08-qa1us-automation-after-save.png`.

## 4. Mapping at ZZAUTOTEST Ship To US (Settings → QuickBooks)

Done on the page itself: each row's box, pick the QuickBooks entry, **Save**, then reload. The read-back after reload agrees with every row below. The choices are the same as those used for Las Goku on staging (Labor "Services", Shop Supplies "Maintenance & Repair", Part "Pump", the location's tax "California").

| Section | ShopView row | Before | After |
|---|---|---|---|
| Accounts | Account Receivable | (empty) | (Accounts Receivable) Accounts Receivable (A/R) |
| Accounts | Inventory Asset | (empty) | (Other Current Asset) Inventory Asset |
| Accounts | Received Payments | (empty) | (Other Current Asset) Undeposited Funds |
| Accounts | Refunds Paid From | (empty) | (Bank) Checking |
| Accounts | Cost of Parts | (empty) | (Cost of Goods Sold) Cost of Goods Sold |
| Accounts | Cost of Goods (tax) | (empty) | (Cost of Goods Sold) Cost of Goods Sold |
| Accounts | Customer Deposits Liability | (empty) | **(empty) — QA 1 US has no customer-deposit liability account** |
| Products and Services | Customer Deposit Item | (empty) | (empty), as above |
| Products and Services | Customer Credit Item | (empty) | Refunds & Allowances |
| Products and Services | Fee Item | (empty) | Services |
| Products and Services | Discount Item | (empty) | Refunds & Allowances |
| Products and Services | Labor | (empty) | Services |
| Products and Services | Shop Supplies | (empty) | Maintenance & Repair |
| Products and Services | Part | (empty) | Pump |
| Taxes | Exempt | (empty) | NON |
| Taxes | Zero Tax | (empty) | NON |
| Taxes | Zero Rated | (empty) | NON |
| Taxes | ZZAUTOTEST Ship To US CA 7.25% (the location's tax) | (empty) | California |
| Taxes | GST, HST BC, ZZ PRDVAL QB GST 5% 42760, ZZ PRDVAL QB HST 13% 42760, ZZ PRDVAL ShipTo tax 7% 85427, ZZ PRDVAL US TX 8.25% 9757 | (empty) | (empty): organisation-wide Canadian and other sessions' taxes, not used at this location |
| Other | Class | (empty) | QA-ShopWide-11275-Dot1030 |
| Other | Location | (empty) | (empty): QA 1 US has "Track locations" Off, so there is nothing to pick |

**Still shown at the top of the page:** "QB sync paused for deposits and goodwill credits: Customer Deposits liability account, Customer Deposit product/service, Customer Credit product/service must be mapped."
- Deposits cannot sync from this location until QA 1 US gets a customer-deposits liability account.
- Credit memos and refunds did sync (section 6).

Pictures: `m01-us-quickbooks-mapping-before.png`, `m02-us-quickbooks-mapping-filled.png`, `m03-us-quickbooks-mapping-after-reload.png`, `m04-us-quickbooks-taxes-before.png`, `m05-us-quickbooks-taxes-filled.png`, `m06-us-quickbooks-mapping-after-reload-2.png`.

## 5. Proof record: one $100 invoice reaches QA 1 US

**In ShopView, at ZZAUTOTEST Ship To US:**
- Customer **ZZAUTOTEST ST-QBUS Proof**, 1 Frank H Ogawa Plaza, Oakland, California 94612, United States, Net 30. Contact ZZAUTOTEST QBUS Proof. Unit ZZAUTOTEST QBUS, VIN 1FTBR3U84RKA22231.
- Work order **S-19872**: one line "ZZAUTOTEST QBUS Labor", fixed $100.00, completed.
- Ship To left at the default "This customer".
- Work order → **Create Invoice** (header button). Invoice **INV-S-19872**: subtotal $100.00, tax ZZAUTOTEST Ship To US CA 7.25% = $7.25, total **$107.25**.
- No email was sent.
- Reports → Unexported Items stayed free of it.

**In QuickBooks, QA 1 US** (Sales → Invoices → S-19872-13430 → View/Edit):

| On the QuickBooks form | Shown |
|---|---|
| Invoice no. | S-19872-13430, 12/22/2026, due 01/21/2027, Net 30 |
| Bill to | ZZAUTOTEST QBUS Proof / ZZAUTOTEST ST-QBUS Proof / 1 Frank H Ogawa Plaza / Oakland, California 94612 USA |
| Location of Sale (hidden) | 123 Sierra Way, San Pablo, CA 87999 USA (the company's own address) |
| Shipping | no shipping address; only the link **"Add shipping info"** |
| Line 1 | Services, "ZZAUTOTEST QBUS Labor - ZZAUTOTEST labor for the QuickBooks proof - ZZAUTOTEST labor", 1 × 100.00, class QA-ShopWide-11275-Dot1030, Tax ticked, tax rate "Taxable (8%)" |
| Totals | Subtotal $100.00, Taxable subtotal $100.00, sales tax rate **California (8%)**, Sales tax **$7.25**, Invoice total **$107.25** |
| See the math | "How your sales tax is calculated: Sales tax rate / Enter sales tax manually": no split by agency |

Pictures: `p01-proof-work-order-before-invoice.png`, `q01-qa1us-invoices-list.png`, `q02-qa1us-proof-invoice-form.png`, `q03-qa1us-proof-invoice-see-the-math.png`.

## 6. A cash refund from the US location ("Issue Refund")

**In ShopView, at ZZAUTOTEST Ship To US:**
1. Customer **ZZAUTOTEST ST-QBUS Refund** (same Oakland address); unit ZZAUTOTEST QBUS R; work order **S-19874** with one $100.00 labor line, invoiced at $107.25.
2. Finance → **New Payment**: Payment Method **Cash**, Reference Number "ST-QBUS cash", **Make Payment** $107.25 (`r01-us-new-customer-payment-cash.png`).
3. Finance → the invoice's ⋮ → **Issue Credit**:
   - The window opens with "Parts are being returned" ticked and "No parts on this invoice are available for credit."
   - Untick it. An **Amount** box appears; type 107.25.
   - Outcome **Issue Refund**, Payment Method **Cash**, Reason "ZZAUTOTEST labor returned, cash refund" → **Issue Refund** (`r02-us-issue-credit-issue-refund-cash.png`).
4. The work order reads Paid, balance $0. Credit **CM-4409**, $107.25, "Closed via Refund" (`r03-us-after-refund.png`).

**QuickBooks QA 1 US**, customer ZZAUTOTEST ST-QBUS Refund → Transaction List (`q11-qa1us-refund-customer-transactions.png`):

| Type | No. | Memo | Amount | Status |
|---|---|---|---|---|
| Invoice | S-19874-13430 | | $107.25 | Paid |
| Payment | ST-QBUS cash | | $107.25 | Closed |
| Credit Memo | CM-4409-13430 | | −$107.25 | Applied |
| Credit Memo | CM-4409-TX1-13430 | Tax adjustment for CM-4409 applied to S-19874 [ref be99d5fb] | $0.00 | Applied |
| Check | | Refund of credit CM-4409 — ZZAUTOTEST labor returned, cash refund — Admin ShopView | $107.25 | Paid |
| Payment | | the same memo | $0.00 | Closed |

So a cash refund reaches QA 1 US as:
- a credit memo,
- a **Check** (not a refund receipt) and a $0.00 payment, as on staging's STAGING Canada,
- plus a $0.00 "tax adjustment" credit memo that the staging record did not show.

The credit memo and check forms themselves were not opened (the run stopped at the list).

## 7. South Dallas Service Center → QA 1 CA: does a LABOR line and a store credit reach QuickBooks?

**In ShopView, at South Dallas Service Center:**
- Customer **ZZAUTOTEST ST-QBCA Labor**, 275 Rue Notre-Dame Est, Montréal, Quebec H2Y 1C6, Canada. Contact ZZAUTOTEST QBCA Labor. Unit ZZAUTOTEST QBCA, VIN 1FTBR3U84RKA22232.
- Work order **S13430-19873**: one line "ZZAUTOTEST QBCA Labor", fixed $100.00.
- **Ship To set to a one-off address** "ZZAUTOTEST QBCA Yard", 1435 Water Street, Kelowna, British Columbia V1Y 1J4. The work order's left panel shows "Ship To ZZAUTOTEST QBCA Yard, 1435 Water Street, Kelowna".
- Mark Reviewed → Create Invoice. The location's default shop supplies added **Shop supplies $10.50**, so the invoice is labor $100.00 + shop supplies $10.50 = $110.50 + GST 5% $5.53 = **$116.03**, not exactly $100.00. Kept, because it also tries the Shop Supplies row.
- Reports → Unexported Items: **empty** after the invoice and again after the credit (`a03-…`, `a07-…`).
- Finance → ⋮ → **Issue Credit**:
  - "No parts on this invoice are available for credit" until "Parts are being returned" is unticked.
  - Amount 100, **Issue Store Credit**, reason "ZZAUTOTEST labor credit, QA 1 CA check" → **Issue Credit**.
  - This made credit **CM-4408** (`a05-…`, `a06-…`).

**QuickBooks QA 1 CA**, customer ZZAUTOTEST ST-QBCA Labor → Transaction List (`c13-…`): Invoice **S13430-19873** $116.03 "Due in 30 days" and Credit Memo **CM-4408-13430** −$100.00 "Unapplied". **Both reached QuickBooks.** No error anywhere.

| QA 1 CA invoice S13430-19873 (`c12-…`) | Shown |
|---|---|
| Billing address | ZZAUTOTEST QBCA Labor / ZZAUTOTEST ST-QBCA Labor / 275 Rue Notre-Dame Est / Montréal Quebec H2Y 1C6 |
| **Shipping to** | **1435 Water Street / Kelowna British Columbia / V1Y 1J4** (the ShopView Ship To; the name "ZZAUTOTEST QBCA Yard" is not in the box) |
| Line 1 | Product/Service **Labor**, 1 × 100, GST, class South |
| Line 2 | Product/Service **Promotional items:Misc**, "Shop supplies", 1 × 10.50, GST, class South |
| Totals | Subtotal 110.50, "GST/HST @ 5% on 110.50" 5.53, Total 116.03 |

| QA 1 CA credit memo CM-4408-13430 (`c14-…`) | Shown |
|---|---|
| Billing Address | the Montréal customer address |
| Shipping | **no shipping box on the form** |
| Line | Description "ZZAUTOTEST labor credit, QA 1 CA check — Admin ShopView", no product/service column, $100.00, GST column "Exempt (0%)", class South |
| Totals | Total / Total Credit $100.00 |

**The mapping was not the cause of anything:**
- South Dallas maps Labor to "Labor" and Shop Supplies/Sublet to "Misc".
- QA 1 CA does have them: they came through as **Labor** and **Promotional items:Misc** (a sub-item, so a search for "Misc" alone misses it).
- Nothing was changed in South Dallas's mapping; its before and after are the same.

## 8. Where a tester can SEE the shipping address and the tax split

| Company / form | Shipping address on the open form | Click path |
|---|---|---|
| QA 1 CA, invoice (classic form) | **Yes, a "Shipping to" box** (filled from ShopView's Ship To), plus Ship via / Shipping date / Tracking no. | Sales → Invoices → the row's View/Edit, or the customer's Transaction List → View/Edit |
| QA 1 CA, credit memo | **No shipping box**, only "Billing Address" (the same on a blank Create → Credit memo) | customer → Transaction List → the credit memo's View/Edit |
| QA 1 US, invoice (new layout) | **No box until you press the link "Add shipping info"** under "Location of Sale (hidden)". **Corrected in section 9.2:** that was the proof invoice, which has no Ship To. When ShopView sends a Ship To, the "Ship to" box shows at once | Sales → Invoices → View/Edit |
| QA 1 US, credit memo | **A link "+ Shipping information"** under Billing Address on the form | + Create → Credit memo (blank form seen; ShopView's CM-4409 form was not opened). **Section 9.2:** ShopView's saved credit memo CM-4411 has no Ship to box and no such link |

**Company Shipping setting** (Settings (gear) → Account and settings → **Sales** → Sales form content → **Shipping**):
- It is **Off in both QA 1 CA and QA 1 US** (`f09-qa1ca-settings-sales.png`, `f09-qa1us-settings-sales.png`).
- Even so, QA 1 CA's invoice shows the "Shipping to" box and QA 1 US offers the links.
- I did **not** turn it on, so I have not seen whether turning it on adds a box to QA 1 CA's credit memo. **Section 9.1:** turned On later and checked: it adds no box; put back Off.

**Tax split by agency for one invoice:**
- **On the invoice:** QA 1 US's "See the math" shows only "Sales tax rate / Enter sales tax manually" with California (8%). No agency split, as on staging's QA 2 US.
- **QA 1 CA:** the invoice shows one line "GST/HST @ 5% on 110.50".
- **In reports:** Sales Tax → Sales tax settings lists each agency, and Sales Tax → Sales tax returns are per agency. I did not find a screen that splits **one** invoice's tax by agency. The Reports search for "tax" did not finish loading in the time allowed, so a report such as "Sales Tax Liability" was not opened. **Not verified.** **Section 9.4:** the Sales Tax Liability Report was opened later; it splits by agency for the whole period, not per invoice.

## 9. Follow-ups (22 Dec 2026, 17:55–19:10 UTC): where a tester can see the Ship To and the tax agency in QuickBooks

Signed in to QuickBooks sandbox with the stored session only (no password typed, nobody signed out). Browser time zone America/Edmonton. ShopView qb1 v26.50.3-2d2209a.

### 9.1 Canada: the shipping address on a credit memo (CM-4408-13430, QA 1 CA)

**Short answer: ShopView did send the shipping address, and QuickBooks keeps it, but QuickBooks never shows it on a credit memo.** A tester cannot see it on the credit memo itself; they can only see it on the invoice.

What QuickBooks holds: while the credit memo form loads, QuickBooks' own page data for CM-4408-13430 (type "SALE_CREDIT") contains
`shipAddress: "1435 Water Street / Kelowna British Columbia / V1Y 1J4"`.
That is the ShopView Ship To of its invoice S13430-19873 (ZZAUTOTEST QBCA Yard). So the app did send it.

What I tried, in the order asked:

| Try | Click path in QuickBooks QA 1 CA | Result |
|---|---|---|
| (a) Print or Preview / PDF | Customers → ZZAUTOTEST ST-QBCA Labor → Transaction List → the credit memo's **View/Edit** → **Print or Preview** (bottom bar) | **Not shown.** The PDF has "CREDIT TO" (the Montréal billing address), CREDIT # CM-4408-13430, DATE 22/12/2026, one line "Customer Credit" 100.00, TOTAL CREDIT CAD 100.00. No ship-to block. (`s91-qa1ca-cm4408-print-preview.png`) |
| (b) The gear on the form | the same credit memo → the **gear** at the top right of the form | **Not offered.** The panel "Choose what you use — Changes you make here apply to all sales forms." has one choice only: **Tags**. No Shipping field. (`s92-qa1ca-cm4408-form-gear.png`) |
| (c) Company Shipping setting | Settings (gear, top right) → **Account and settings** → **Sales** → Sales form content → **Shipping** | Before: **Off**. I turned it **On** and pressed **Save**, then reopened the credit memo: **still no shipping box** (only a "Shipping" amount line near the totals, which was there before too). So it did not help, and **I turned it back Off** (read back "Shipping Off"). (`s93a-…` before, `s93-…` and `s94-…` On, `s95-qa1ca-cm4408-form-after-shipping-on.png`, `s96-qa1ca-invoice-19873-with-shipping-on.png`) |
| (d) A report column | see the line below | **Not offered.** Reports → Standard reports → **Transaction List by Date** (QA 1 CA has no "Transaction List by Customer" in its list) → **Customize** (right of the date range) → Data → **Columns** → "Select columns to add to the report": the only column with "ship" in its name is **Ship via**. There is no Ship to or Shipping address column. (`s99a-qa1ca-transaction-list-by-date-customize.png`) |

**What a tester should do instead:** check the Ship To on the **invoice** the credit belongs to. In QA 1 CA: customer → Transaction List → the invoice's **View/Edit**. The box **"Shipping to"** under "Billing address" shows the street, city with province, and postal code, each on its own line. A test case cannot ask a manual tester to read QuickBooks' page data, so a case that needs "the credit memo carries the Ship To" can only be judged by a developer or an automated check.

### 9.2 US: what a tester presses to see the address (QA 1 US)

New ShopView records at **ZZAUTOTEST Ship To US** (all synced to QA 1 US; Unexported Items shows only another session's three old credit memos):
- Customer **ZZAUTOTEST ST-QBUS Oakland ShipTo**, own address 1221 SW 4th Ave, Portland, Oregon 97204 (a state QA 1 US does not collect in).
- Work order **S-20901**, one-off Ship To **"ZZAUTOTEST QBUS Oakland Yard", 1 Frank H Ogawa Plaza, Address 2 "Suite 300", Oakland, California 94612, United States**, tax ZZAUTOTEST Ship To US CA 7.25%.
- Labor $100.00 + tax $7.25 = **$107.25**, invoiced.
- Finance → ⋮ → **Issue Credit**: "Parts are being returned" unticked, Amount 100, **Issue Store Credit**, reason "ZZAUTOTEST store credit, Ship To QuickBooks check" → **CM-4411** ($100.00, Open).

| QuickBooks QA 1 US | How to open it | What to press to see the address | How it reads |
|---|---|---|---|
| Invoice **S-20901-13430** | Sales → Invoices → the row's **View/Edit** | **Nothing.** The box **"Ship to"** (with an ⓘ) is already shown, between "Bill to" and "Ship from (hidden)", with a link "Remove shipping info" under it | `1 Frank H Ogawa Plaza` / `Suite 300` / `Oakland, California  94612 USA` |
| Credit memo **CM-4411-13430** | Sales → All sales → the row's **View/Edit** (or the customer's Transaction List) | **There is nothing to press.** The form has "Billing Address" and **"Shipping From"** (123 Sierra Way, San Pablo, CA 87999, the company address) only. No "Ship to" box and no "+ Shipping information" link on this saved credit memo | not shown. QuickBooks' page data holds `1 Frank H Ogawa Plaza / Suite 300 / Oakland, California  94612 USA`, so the app did send it |

How the US address reads (invoice and stored data alike):
- **State: the full name "California"**, not "CA".
- **Country: "USA"** at the end of the city line.
- **Address 2: its own line** ("Suite 300").
- The Ship To **name** ("ZZAUTOTEST QBUS Oakland Yard") is **not** shown.
- The company's own address in "Ship from (hidden)" and "Shipping From" uses "CA", because that one was typed in QuickBooks.

The tax on the US invoice: "Select sales tax rate" shows **California (8%)** while the Sales tax amount is ShopView's **$7.25**. "See the math" (`s103-…`) shows how QuickBooks would work it out; no agency split for this invoice. The credit memo has no tax: TAX box unticked, "Select tax rate: Automated based on location", $0.00.

Pictures: `s101-oakInv-as-opened.png`, `s103-oakInv-see-the-math.png`, `s104-oakCm-as-opened.png`.

**This corrects section 8's US rows.** Section 8 said a US invoice shows no box until "Add shipping info" is pressed. That was the proof invoice S-19872, which had **no** Ship To. When ShopView sends a Ship To, the "Ship to" box is there at once.

### 9.3 A part sale and its credit (Canada, QA 1 CA)

New ShopView records at **South Dallas Service Center**:
- Customer **ZZAUTOTEST ST-QBCA PartSale** (275 Rue Notre-Dame Est, Montréal, Quebec H2Y 1C6), contact ZZAUTOTEST QBCA PartSale.
- Part sale **P13430-438**: one-off Ship To **"ZZAUTOTEST QBCA PS Yard", 1435 Ellis Street, Address 2 "Unit 5", Kelowna, British Columbia V1Y 2A3**; one stock part 4--N66-HYD003 (#04 - #12 STEEL NPT JUMP SIZE HYD ADAPTER ASSORTMENT), qty 1, sell price $100.00 → GST $5.00 → **$105.00**.
- Path used: **Authorize** → the part's **Pick** → Finance tab → **Create Invoice** → ⋮ (next to New Payment) → **Issue Credit** → keep "Parts are being returned" ticked, **Issue Store Credit**, reason "ZZAUTOTEST part sale credit QA 1 CA ship to check" → **Issue Credit** → credit **CM-4410** ($105.00, Open).

| QuickBooks QA 1 CA | How to open it | What to press | How it reads |
|---|---|---|---|
| Invoice **P13430-438** | Customers → ZZAUTOTEST ST-QBCA PartSale → Transaction List → the invoice's **View/Edit** | **Nothing.** Box **"Shipping to"** under "Billing address" | `1435 Ellis Street` / `Unit 5` / `Kelowna British Columbia` / `V1Y 2A3` |
| Credit memo **CM-4410(P13430-438)** (QuickBooks shows the number this way) | the same Transaction List → the credit memo's **View/Edit** | nothing helps (as in 9.1) | **no shipping box**. QuickBooks' page data holds `1435 Ellis Street / Unit 5 / Kelowna British Columbia / V1Y 2A3` |

How the Canadian address reads: **province as the full name** ("British Columbia"), **no country**, **Address 2 on its own line**, no Ship To name. The invoice lines: "Labor" $0.00 ("Default - Default", the part sale's empty labor line) and "Parts" $100.00, "GST/HST @ 5% on 100.00" 5.00, total 105.00.

Pictures: `s97-qa1ca-part-sale-invoice-P13430-438.png`, `s98-qa1ca-part-sale-credit-memo-CM-4410.png`.

### 9.4 Tax split by agency (PRD S13-R4, S13-R5)

**The test record:**
- New organisation tax **ZZAUTOTEST Ship To US TX 12%** (Settings → Taxes → New Tax; one rate "Texas test tax 12%", 12%; Labor and Parts on). (`t01-new-tax-tx-12-filled.png`)
- Mapped at ZZAUTOTEST Ship To US → Settings → QuickBooks → Taxes → **"Out of scope"** → Save; read back after reload. (`m07-…`, `m08-…`, `m09-…`)
- Customer **ZZAUTOTEST ST-QBUS Austin TX12** (own address Portland, Oregon). Work order **S-20902**, one-off Ship To **"ZZAUTOTEST QBUS Austin Yard", 301 W 2nd St, Austin, Texas 78701**, tax ZZAUTOTEST Ship To US TX 12%. Labor $100.00 + **$12.00** = **$112.00**, invoiced, synced.

**On the invoice in QA 1 US** (Sales → Invoices → S-20902-13430 → View/Edit, `s106-txInv-as-opened.png`):
- "Ship to" shows `301 W 2nd St` / `Austin, Texas  78701 USA`.
- "Select sales tax rate" reads **"Automatic Calculation"**, Sales tax **$12.00**, Invoice total $112.00. The line's tax column says **"Manually overridden"**.
- **See the math** (`s108-txInv-see-the-math.png`): "You are not set up to collect sales tax for this sale. Based on the address you are shipping from and shipping to, you might need to collect sales tax for these agencies." → **Texas State Comptroller** — "Do you collect sales tax for this agency?" Yes / No (nothing chosen; I did not answer). Below: "Enter sales tax manually — $12.00 sales tax applied".
- So QuickBooks does not name "Out of scope" anywhere on the invoice.

**Screens that show the agency, with their click paths:**

| Screen | Click path | What it showed |
|---|---|---|
| Sales Tax → Overview | left menu **Sales Tax** → **Overview** | totals only: "Sales tax due $0", "Unpaid sales tax returns 0", "Registered 2". No agency per invoice (`s111-…`) |
| Sales Tax → Sales tax returns | **Sales Tax** → **Sales tax returns** | a list "1 - 2 of 2 items" with columns Status, Tax amount, Balance, Due date, Tax period, Agency, Actions, but the rows did not draw in the test browser (`s112-…`). The green **Reports** button there only offers "Standard reports / Custom reports / Management reports" (`s113-…`) |
| **Sales Tax Liability Report** (the one that shows agencies) | the search box at the top ("Navigate. Find transactions, contacts, help, reports, and more.") → type **Sales tax liability** → under "Reports" pick **Standard \| Sales Tax Liability Report** | 1 Jan–22 Dec 2026, by **Tax agency** and **Tax jurisdiction**: California Department of Tax and Fee Administration (tax collected $438.44), Arizona Department of Revenue ($38.40), and **"No Tax Agency — NO TAX SALES: Total sales $200.00, Tax collected $20.25"**. **There is no "Out of scope" row** (`s114-qa1us-sales-tax-liability-report.png`) |
| Taxable Sales Detail | top search → **Taxable sales detail** → Standard \| Taxable Sales Detail → From 12/22/2026, To 12/22/2026 → Run report | lists S-20902-13430 under "Services" as a $100.00 taxable sale. It has **no agency column** (`s116-qa1us-taxable-sales-detail-22-dec.png`) |
| Invoice history | the clock icon left of "Invoice S-20902-13430" | only a "Recent Transactions" list, not an audit of the tax. Not useful |

**What this means for the "Out of scope" agency:**
- QuickBooks QA 1 US does **not** show an "Out of scope" agency for S-20902 on any screen I found.
- The $12.00 most likely sits under **"No Tax Agency / NO TAX SALES"** in the Sales Tax Liability Report. Its $20.25 equals S-20902's $12.00 plus the $8.25 on another session's Texas invoice S-19868-13430 ($108.25), and its $200.00 equals those two $100.00 sales. The amount was not clickable, so I could **not open the list behind it to prove which invoices are in it. Not verified.**
- So a manual tester can check S13-R4/S13-R5 on the **Sales Tax Liability Report** (agency rows), but cannot see a per-invoice agency split. A Texas sale with "Out of scope" lands in "No Tax Agency", not under a California or Arizona agency.

### 9.5 Settings changed in this follow-up

| Where | Change | Left as |
|---|---|---|
| QA 1 CA → Account and settings → Sales → Shipping | Off → On → **Off** | **Off** (put back; it did not help) |
| qb1 organisation → Settings → Taxes | new tax ZZAUTOTEST Ship To US TX 12% | kept (test data) |
| ZZAUTOTEST Ship To US → Settings → QuickBooks → Taxes | ZZAUTOTEST Ship To US TX 12% → "Out of scope" | kept |
| ST-V36-2 / -4 / -5 Shop (South Dallas) own address | 3602/3604/3605 Richter Street → 1000 KLO Road, Kelowna, British Columbia V1Y 4X8 | kept; see `../seeding/BULK-SHIP-TO.md` |

Seen in passing, not mine: another session mapped "ZZ PRDVAL US TX 8.25% 9757" to "TAX" at the US location.


## 10. US vs Canada on the path of these tests (ShopView labels, look only)

Edit Customer (Customers → the customer → Edit), US customer vs Canadian customer (`l11-us-edit-customer.png`, `l12-ca-edit-customer.png`):
- **The same labels:** Name *, Phone, Address 1, Address 2, City, ZIP/Postal Code, State/Province, Country, Credit Terms, Credit Limit, Bill Invoices To, **Ship To** (a dropdown, "This customer"), Sales Representative, Default Labor Rate, Default Shop Supplies (Min/Max), Notes, Website, IBS, **Taxes** ("Default Tax Settings"), PO is required, Pin notes?
- Only the values differ: State/Province "California", Country "United States" vs "Quebec", "Canada".
- There is no separate US tax field on the customer.

Settings → Taxes is organisation-wide and lists the same taxes at both locations (`l15-…`, `l16-…`):
- Exempt 0%, GST 5%, HST BC 12%, Zero Rated 0%, Zero Tax 0%, ZZ PRDVAL QB GST 5% 42760, ZZ PRDVAL QB HST 13% 42760, ZZ PRDVAL ShipTo tax 7% 85427, ZZ PRDVAL US TX 8.25% 9757, and the new ZZAUTOTEST Ship To US CA 7.25%.
- The location's own tax decides what a new work order gets.

**What differs on the QuickBooks side (sections 5–8):**
- **US:** the invoice carries "Location of Sale" (the company address), and the tax rate comes from the US agency set-up. The sales tax amount is ShopView's ($7.25) while the rate shown is California 8%. A cash refund adds a $0.00 tax-adjustment credit memo.
- **Canada:** the tax line is GST/HST, and the credit memo has no shipping box at all.
- **Both (section 9):** the invoice shows the Ship To at once (Canada "Shipping to", US "Ship to"); the credit memo never shows it, although QuickBooks stores it. Canada writes the province in full with no country; the US writes the state in full and ends with "USA".

## Records left in place (all ZZAUTOTEST, qb1)

| Record | Where |
|---|---|
| Location ZZAUTOTEST Ship To US, tax ZZAUTOTEST Ship To US CA 7.25% | qb1, organisation |
| ZZAUTOTEST ST-QBUS Proof, work order S-19872, invoice INV-S-19872 ($107.25, unpaid) | ZZAUTOTEST Ship To US → QA 1 US S-19872-13430 |
| ZZAUTOTEST ST-QBUS Refund, work order S-19874, paid in cash, credit CM-4409 refunded in cash | ZZAUTOTEST Ship To US → QA 1 US |
| ZZAUTOTEST ST-QBCA Labor, work order S13430-19873, invoice $116.03, store credit CM-4408 $100.00 | South Dallas Service Center → QA 1 CA |
| ZZAUTOTEST ST-QBCA PartSale, part sale P13430-438 (Ship To ZZAUTOTEST QBCA PS Yard, 1435 Ellis Street, Unit 5, Kelowna), invoice $105.00, store credit CM-4410 $105.00 (part returned) | South Dallas Service Center → QA 1 CA |
| ZZAUTOTEST ST-QBUS Oakland ShipTo, work order S-20901 (Ship To 1 Frank H Ogawa Plaza, Suite 300, Oakland CA), invoice $107.25, store credit CM-4411 $100.00 | ZZAUTOTEST Ship To US → QA 1 US |
| ZZAUTOTEST ST-QBUS Austin TX12, work order S-20902 (Ship To 301 W 2nd St, Austin TX), invoice $112.00 with tax ZZAUTOTEST Ship To US TX 12% | ZZAUTOTEST Ship To US → QA 1 US |
| Tax ZZAUTOTEST Ship To US TX 12%, mapped to QuickBooks "Out of scope" at the US location | qb1, organisation |

**Settings changed and not put back** (needed for these tests):
- QA 1 US Automation, "apply credits" and "apply bill payments" both Off.
- QA 1 US sales tax centre set up.
- The US location's QuickBooks mapping (now also the 12% Texas tax → "Out of scope").
- QA 1 CA's Sales → Shipping was turned On for one check and **put back Off** (section 9.1).

No ShopView organisation setting was changed; the organisation tax list gained one tax (ZZAUTOTEST Ship To US TX 12%).

Scripts: `scripts/`. They read the sign-ins from /tmp; no secret is in them.
