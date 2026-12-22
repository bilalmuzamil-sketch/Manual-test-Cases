# Ship To (FM) — staging "before" records and pictures, 22 Dec 2026

Approved by the QA lead today: *"Yes, staging only (Recommended)"*. Staging **v26.50.3-b388dda**; Ship To **not on staging** (checked 2026-12-22T10:21:31.024Z: no "Ship To" field in New Customer). Location **Staging Heavy Duty - 9919**, app time zone America/Edmonton (Mountain Time), browser time zone America/Edmonton. Every picture carries a yellow strip naming user, location, app time zone, browser time zone, time and version.

**Settings changed and restored:** documentDesign modern → legacy at 2026-12-22T10:35:21.764Z (10005785 before picture in legacy design); documentDesign legacy → modern at 2026-12-22T10:36:08.659Z (restore after 10005785 legacy picture). Read back modern at the end. No integration touched.

**Pictures:** all taken (Part B 10:21-10:37 UTC, Part C 11:46-12:14 UTC). Staging moved from v26.50.3-b388dda to v26.50.4-9ad9e84 in between; Ship To is still absent on v26.50.4 (re-check 11:46 UTC, picture _deployment-check/03).

| Case | Status | User (role) | Records (real numbers) | Pictures |
|---|---|---|---|---|
| [C10005785](https://tms.shopview.com/cases/10005785) | DONE | ST-S-10005785 Tester (ST-S-10005785 Role) | customer: ST-S-10005785 Customer (785 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada, phone 4035550785; Taxes default; shop supplies from the location, 10.5% of labor)<br>contact: ST-S-10005785 Contact<br>asset: ST-S-10005785 Unit<br>workOrder: S2-48471, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00; labor $100.00, shop supplies $10.50, GST (5%) $5.53, subtotal $110.50, total $116.03<br>invoice: INV-S2-48471, invoice date Dec 22, 2026, due Jan 21, 2027 (status read back: Invoiced) | `10005785/01-work-order-modern.png`<br>`10005785/02-invoice-pdf-modern.png`<br>`10005785/01-work-order-legacy.png`<br>`10005785/02-invoice-pdf-legacy.png` |
| [C10005786](https://tms.shopview.com/cases/10005786) | DONE | ST-S-10005786 Tester (ST-S-10005786 Role) | customer: ST-S-10005786 Customer (786 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada; Taxes default = Default Tax Settings; shop supplies 0)<br>contact: ST-S-10005786 Contact<br>asset: ST-S-10005786 Unit<br>workOrder: S2-48477, Estimate, one line "ST-S-10005786 Part line" with no labor and one part ST-S-10005786-P "ST-S-10005786 Part" sold at $100.00; Finance tab read back: Labor $0.00, Parts $100.00, Subtotal $100.00, GST (5%) $5.00, Total $105.00 | `10005786/02-finance-tab.png` |
| [C10005787](https://tms.shopview.com/cases/10005787) | DONE | ST-S-10005787 Tester (ST-S-10005787 Role) | customer: ST-S-10005787 Customer<br>contact: ST-S-10005787 Contact<br>asset: ST-S-10005787 Unit<br>workOrder: S2-48472, status Approved, one approved line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, left open | `10005787/02-customer-card.png` |
| [C10005788](https://tms.shopview.com/cases/10005788) | DONE (record only; no picture needed) | ST-S-10005788 Tester (ST-S-10005788 Role) | customer: ST-S-10005788 Customer (788 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada)<br>contact: ST-S-10005788 Contact<br>asset: ST-S-10005788 Unit | — |
| [C10005789](https://tms.shopview.com/cases/10005789) | DONE | ST-S-10005789 Tester (ST-S-10005789 Role) | customer: ST-S-10005789 Customer<br>contact: ST-S-10005789 Contact<br>asset: ST-S-10005789 Unit<br>invoices: S2-48473 (work order S2-48473, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, shop supplies $10.50, GST $5.53, total $116.03, Dec 22, 2026; paid in full in cash 12:01 UTC by ST-S-10005789 Tester); S2-48474 (work order S2-48474, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, shop supplies $10.50, GST $5.53, total $116.03, Dec 22, 2026; paid in full in cash 12:01 UTC by ST-S-10005789 Tester) | `10005789/02-sales-tax-report.png`<br>`10005789/03-sales-tax-export-sales_tax_report.csv` |
| [C10005790](https://tms.shopview.com/cases/10005790) | DONE (PDF); customer Invoices tab picture not taken | ST-S-10005790 Tester (ST-S-10005790 Role) | customer: ST-S-10005790 Customer<br>contact: ST-S-10005790 Contact<br>asset: ST-S-10005790 Unit<br>invoice: INV-S2-48475 (work order S2-48475, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, subtotal $110.50, total $116.03, Dec 22, 2026) | `10005790/02-invoice-pdf-modern.png` |
| [C10005797](https://tms.shopview.com/cases/10005797) | DONE | ST-S-10005797 Tester (ST-S-10005797 Role) | customer: ST-S-10005797 Customer<br>contact: ST-S-10005797 Contact<br>asset: ST-S-10005797 Unit (an asset of ST-S-10005797 Customer)<br>beforeBehaviour: Clicking the close X of Edit Asset with "ST-S-10005797 change" typed in Notes closed the window at once, with no question; Save was never clicked, so nothing was saved. | `10005797/01-asset-page.png`<br>`10005797/01b-edit-asset-notes-typed.png`<br>`10005797/02-edit-asset-after-close.png` |
| [C10005776](https://tms.shopview.com/cases/10005776) | DONE | ST-S-10005776 Tester (ST-S-10005776 Role) | customer: ST-S-10005776 Customer<br>contact: ST-S-10005776 Contact<br>asset: ST-S-10005776 Unit<br>invoice: work order S2-48476, AccountingHub shows it as invoice S-48476, Posted, Location Staging Heavy Duty - 9919, invoice date 12/22/2026, due 01/21/2027, lines: Labor · Service - Wheels off single axle medium duty $100.00 and Shop Supplies $10.50, Subtotal $110.50, GST 5% $5.53, Total $116.03, journal entry #26832 | `10005776/02-accountinghub-invoice.png` |
| [C10005772](https://tms.shopview.com/cases/10005772) | DONE | ST-S-10005772 Tester (ST-S-10005772 Role) | customer: ST-S-10005772 Customer (772 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada)<br>contact: ST-S-10005772 Contact<br>asset: ST-S-10005772 Unit<br>invoice: S2-48482 (work order S2-48482, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, shop supplies $10.50, GST $5.53, subtotal $110.50, total $116.03), made 2026-12-22 11:22:43 UTC at Staging Heavy Duty - 9919 by the staging admin<br>sentToQuickBooks: ShopView: not in Reports → QB Unexported at Heavy Duty (all 3,995 Customers rows checked at 11:24 UTC and pictured 12:11 UTC). QuickBooks STAGING Canada (12:14 UTC): one invoice S2-48482, 22/12/2026, $116.03, billing address only, status 'Due in 30 days (Not sent)' = not e-mailed to the customer. Nothing saved in QuickBooks. | `10005772/01-unexported-items.png`<br>`10005772/02-quickbooks-invoice.png`<br>`10005772/02a-quickbooks-customer.png` |
| [C10005595](https://tms.shopview.com/cases/10005595) | LOOK DONE — a customer CAN be saved with no Country | ST-S-10005797 Tester (ST-S-10005797 Role) | customer: ST-S-10005595 Shop (id 1a21ae69-9039-4e9d-84f4-fe90d8efeaba), no Country, ZIP/Postal Code T2G 0P6 — KEPT on staging | `10005595/01-new-customer-no-country.png`<br>`10005595/02-after-save.png` |

## Per case

### C10005785 — Without a Ship To an invoice prints as it did before Ship To, on staging
[https://tms.shopview.com/cases/10005785](https://tms.shopview.com/cases/10005785) · **DONE**

- **User:** ST-S-10005785 Tester (st.s.10005785.tester.zzautotest@staging.shopview.local) · role **ST-S-10005785 Role** · rights: Customers — View, Work Orders — Create & Edit, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, Settings — App, See Financial Data
- **finding:** The case changes the organization's document design setting, which needs 'Settings — App' (Settings › Invoice tab). The case's sign-in line does not name it; the role made today has it. Recommendation: add 'Settings — App' to the sign-in line.
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005785 Customer" (785 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada), set up on staging before Ship To reached it.
  - The attached pictures show the invoice PDF of work order S2-48471 for "ST-S-10005785 Customer" (one line, Line total $100.00), opened on staging before Ship To reached it, in the modern and the legacy design.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005785/01-work-order-modern.png` | Work order S2-48471 for ST-S-10005785 Customer (Invoiced), opened by ST-S-10005785 Tester; document design setting: modern | ST-S-10005785 Tester | 2026-12-22 10:35:01 UTC |
| `10005785/02-invoice-pdf-modern.png` | Invoice PDF of work order S2-48471 (ST-S-10005785 Customer), document design setting modern, page 1 | ST-S-10005785 Tester | 2026-12-22 10:35:05 UTC |
| `10005785/01-work-order-legacy.png` | Work order S2-48471 for ST-S-10005785 Customer (Invoiced), opened by ST-S-10005785 Tester; document design setting: legacy | ST-S-10005785 Tester | 2026-12-22 10:36:05 UTC |
| `10005785/02-invoice-pdf-legacy.png` | Invoice PDF of work order S2-48471 (ST-S-10005785 Customer), document design setting legacy, page 1 | ST-S-10005785 Tester | 2026-12-22 10:36:06 UTC |

### C10005786 — Without a Ship To a work order's tax and total stay as before Ship To
[https://tms.shopview.com/cases/10005786](https://tms.shopview.com/cases/10005786) · **DONE**

- **User:** ST-S-10005786 Tester (st.s.10005786.tester.zzautotest@staging.shopview.local) · role **ST-S-10005786 Role** · rights: Customers — View, Work Orders — Create & Edit, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, See Financial Data
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005786 Customer" (Taxes on "Default Tax Settings") and its Estimate work order S2-48477, with one part sold at $100.00 and no labor, fees or shop supplies, both set up on staging before Ship To reached it.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005786/02-finance-tab.png` | Work order S2-48477 Finance tab scrolled to the estimate SUMMARY: tax name (GST), tax amount and total | ST-S-10005786 Tester | 2026-12-22 11:48:03 UTC |

### C10005787 — On release day existing work orders read This customer
[https://tms.shopview.com/cases/10005787](https://tms.shopview.com/cases/10005787) · **DONE**

- **User:** ST-S-10005787 Tester (st.s.10005787.tester.zzautotest@staging.shopview.local) · role **ST-S-10005787 Role** · rights: Customers — View, Work Orders — Create & Edit
- **finding:** Before Ship To the work order's Customer card (left side: Customer, Contact, Phone, Authorizer, Bill To "This Customer") is always shown open; it has no expand control today. The case's step 'Expand the Customer card' comes from the PRD/design for after the release; if the card has no expand control after the release either, the tester skips that click. Picture taken of the card as it shows.
- **Sentences for the case text (Rule 151):**
  - Have work order S2-48472 for "ST-S-10005787 Customer", set up on staging before Ship To reached it.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005787/02-customer-card.png` | Work order S2-48472 for ST-S-10005787 Customer: the customer card at the left (Customer, Contact, Phone, Authorizer, Bill To) as it shows before Ship To; today it has no expand control | ST-S-10005787 Tester | 2026-12-22 11:55:32 UTC |

### C10005788 — On release day no customer has saved Ship To addresses
[https://tms.shopview.com/cases/10005788](https://tms.shopview.com/cases/10005788) · **DONE (record only; no picture needed)**

- **User:** ST-S-10005788 Tester (st.s.10005788.tester.zzautotest@staging.shopview.local) · role **ST-S-10005788 Role** · rights: Customers — View, Customers — Create & Edit
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005788 Customer", set up on staging before Ship To reached it.

### C10005789 — On release day the Sales Tax report's Ship To column is blank
[https://tms.shopview.com/cases/10005789](https://tms.shopview.com/cases/10005789) · **DONE**

- **User:** ST-S-10005789 Tester (st.s.10005789.tester.zzautotest@staging.shopview.local) · role **ST-S-10005789 Role** · rights: Customers — View, Reports — Page Access, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, See Financial Data
- **finding:** The report is named "Sales Tax Collected" in Reports and lists only Paid and Partially Paid invoices, so both invoices were paid in cash (payments 12:01:55 and 12:01:58 UTC). A date range typed into the address bar as range=custom&from=…&to=… is ignored (the report then shows nothing); the tester sets the range with the Date Range filter. The export file of the same view is kept beside the picture (not attachable in TMS, which takes images only).
- **Sentences for the case text (Rule 151):**
  - Have two invoices for the customer "ST-S-10005789 Customer", S2-48473 and S2-48474 ($116.03 each), dated Dec 22, 2026 and paid in full the same day, made on staging before Ship To reached it.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005789/02-sales-tax-report.png` | Reports → Sales Tax Collected, Invoices view, date range 12/01/2026 to 12/22/2026, searched for ST-S-10005789: the two paid invoices of ST-S-10005789 Customer (S2-48473 and S2-48474, $116.03 each, paid in cash 12:01 UTC), before Ship To | ST-S-10005789 Tester | 2026-12-22 12:05:05 UTC |
| `10005789/03-sales-tax-export-sales_tax_report.csv` | Export file of the same Sales Tax Collected view (12/01/2026 to 12/22/2026, search ST-S-10005789): the two rows S2-48473 and S2-48474 | ST-S-10005789 Tester | 2026-12-22 12:05:07 UTC |

### C10005790 — Invoices made before the release never print a Ship To
[https://tms.shopview.com/cases/10005790](https://tms.shopview.com/cases/10005790) · **DONE (PDF); customer Invoices tab picture not taken**

- **User:** ST-S-10005790 Tester (st.s.10005790.tester.zzautotest@staging.shopview.local) · role **ST-S-10005790 Role** · rights: Customers — View, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, See Financial Data
- **finding:** The case's user has no Work orders rights; opening the work order sends them to the Customers list. They reach the invoice from the customer page's Invoices tab. Recommendation: the step says 'Open "ST-S-10005790 Customer", open its Invoices tab, open invoice INV-… and open its PDF'.
- **notPossibleYet:** Optional picture of the customer's Invoices tab. Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.
- **Sentences for the case text (Rule 151):**
  - Have invoice INV-S2-48475 for "ST-S-10005790 Customer", made on staging before Ship To reached it.
  - The attached picture is invoice INV-S2-48475's PDF, opened on staging before Ship To reached it (the PDF file is attached too).

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005790/02-invoice-pdf-modern.png` | Invoice PDF of work order S2-48475 (ST-S-10005790 Customer), document design setting modern, page 1 | ST-S-10005790 Tester | 2026-12-22 10:37:06 UTC |

### C10005797 — Windows outside Ship To keep today's closing behavior
[https://tms.shopview.com/cases/10005797](https://tms.shopview.com/cases/10005797) · **DONE**

- **User:** ST-S-10005797 Tester (st.s.10005797.tester.zzautotest@staging.shopview.local) · role **ST-S-10005797 Role** · rights: Customers — View, Customers — Create & Edit
- **finding:** The asset is reached from the customer page: Customers → ST-S-10005797 Customer → Assets tab → ST-S-10005797 Unit (it opens on the asset's Work Orders tab; Edit Asset is the edit icon on the asset card).
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005797 Customer" with an asset "ST-S-10005797 Unit", set up on staging before Ship To reached it.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005797/01-asset-page.png` | Asset ST-S-10005797 Unit page for ST-S-10005797 Customer | ST-S-10005797 Tester | 2026-12-22 12:08:47 UTC |
| `10005797/01b-edit-asset-notes-typed.png` | Edit Asset window with "ST-S-10005797 change" typed in Notes, not saved | ST-S-10005797 Tester | 2026-12-22 12:08:52 UTC |
| `10005797/02-edit-asset-after-close.png` | What happens right after clicking the close X of Edit Asset with unsaved Notes, before Ship To | ST-S-10005797 Tester | 2026-12-22 12:08:55 UTC |

### C10005776 — A This customer invoice reaches AccountingHub exactly as before Ship To
[https://tms.shopview.com/cases/10005776](https://tms.shopview.com/cases/10005776) · **DONE**

- **User:** ST-S-10005776 Tester (st.s.10005776.tester.zzautotest@staging.shopview.local) · role **ST-S-10005776 Role** · rights: Customers — View, Work Orders — Create & Edit, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, Accounting — Page Access, Accounting Sales — View, See Financial Data
- **finding:** Opening an invoice in AccountingHub needs 'Accounting — Page Access' and 'Accounting Sales — View'; the role made today has them and the draft's sign-in line now names them.
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005776 Customer", set up on staging before Ship To reached it.
  - The attached picture shows, in AccountingHub, invoice S-48476 (from work order S2-48476) for "ST-S-10005776 Customer", made on staging before Ship To reached it.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005776/02-accountinghub-invoice.png` | AccountingHub → Sales → Invoices: invoice S-48476 (from work order S2-48476) for ST-S-10005776 Customer, Posted, lines Labor $100.00 and Shop Supplies $10.50, GST $5.53, total $116.03, before Ship To | ST-S-10005776 Tester | 2026-12-22 12:12:26 UTC |

### C10005772 — Invoices made before the release are not sent to QuickBooks again
[https://tms.shopview.com/cases/10005772](https://tms.shopview.com/cases/10005772) · **DONE**

- **User:** ST-S-10005772 Tester (st.s.10005772.tester.zzautotest@staging.shopview.local) · role **ST-S-10005772 Role** · rights: Customers — View, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, See Financial Data
- **Sentences for the case text (Rule 151):**
  - Have invoice S2-48482 for "ST-S-10005772 Customer" ($116.03, dated Dec 22, 2026), made at Staging Heavy Duty - 9919 and sent to QuickBooks before Ship To reached staging.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005772/01-unexported-items.png` | Reports → QB Unexported at Staging Heavy Duty - 9919, as the staging admin, about 45 minutes after invoice S2-48482 was made (11:22:43 UTC): S2-48482 is not listed | Admin Shopview (staging admin) | 2026-12-22 12:11:40 UTC |
| `10005772/02-quickbooks-invoice.png` | QuickBooks STAGING Canada: invoice S2-48482 for ST-S-10005772 Customer, dated 22/12/2026, total $116.03, one copy, billing address only (no shipping address); nothing saved | the QA lead's QuickBooks sandbox login (name hidden in the picture) | 2026-12-22 12:14:20 UTC |
| `10005772/02a-quickbooks-customer.png` | QuickBooks STAGING Canada: customer ST-S-10005772 Customer, Transaction List with the one invoice S2-48482 ($116.03, due in 30 days) | the QA lead's QuickBooks sandbox login (name hidden in the picture) | 2026-12-22 12:14 UTC |

### C10005595 — An address saved without a country opens in Canada or United States (look only)
[https://tms.shopview.com/cases/10005595](https://tms.shopview.com/cases/10005595) · **LOOK DONE — a customer CAN be saved with no Country**

- **User:** ST-S-10005797 Tester (st.s.10005797.tester.zzautotest@staging.shopview.local) · role **ST-S-10005797 Role** · rights: Customers — View, Customers — Create & Edit
- **lookOnly:** New Customer opens with Country pre-filled "Canada". Its Clear icon empties it; with Name "ST-S-10005595 Shop" and ZIP/Postal Code "T2G 0P6" Save worked (12:09 UTC): the customer was saved with no country (country empty, postal code T2G 0P6, no province) and a New Contact window opened next.
- **recommendation:** Keep "ST-S-10005595 Shop": after Ship To reaches staging, copying its main address into Add Address gives the 'address with no country' this case needs, so the case could move to the To be Run On Staging folder. It is not in this write (its own currency change).
- **decision:** KEPT on staging (coordinator, 22 Dec 2026 12:25 UTC: "Keeping 'ST-S-10005595 Shop' is fine"). Why: this case needs a customer address saved without a country, and this customer, made on staging before Ship To, is exactly that record; keeping it means the case can run on staging after deployment without making one again (Rule 151). It holds no documents, money or settings and touches nothing else.

| Picture | What it shows | User | Taken (UTC) |
|---|---|---|---|
| `10005595/01-new-customer-no-country.png` | New Customer window as ST-S-10005797 Tester (Customers → View and Customers → Create & Edit): name ST-S-10005595 Shop, ZIP/Postal Code T2G 0P6, Country cleared with its Clear icon, before Save | Admin Shopview (staging admin) | 2026-12-22 12:10:32 UTC |
| `10005595/02-after-save.png` | Right after clicking Save in New Customer with Country cleared | Admin Shopview (staging admin) | 2026-12-22 12:10:37 UTC |

