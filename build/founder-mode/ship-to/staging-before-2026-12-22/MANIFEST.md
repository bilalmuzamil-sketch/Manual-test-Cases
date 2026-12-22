# Ship To (FM) — staging "before" records and pictures, 22 Dec 2026

Approved by the QA lead today: *"Yes, staging only (Recommended)"*. Staging **v26.50.3-b388dda**; Ship To **not on staging** (checked 2026-12-22T10:21:31.024Z: no "Ship To" field in New Customer). Location **Staging Heavy Duty - 9919**, app time zone America/Edmonton (Mountain Time), browser time zone America/Edmonton. Every picture carries a yellow strip naming user, location, app time zone, browser time zone, time and version.

**Settings changed and restored:** documentDesign modern → legacy at 2026-12-22T10:35:21.764Z (10005785 before picture in legacy design); documentDesign legacy → modern at 2026-12-22T10:36:08.659Z (restore after 10005785 legacy picture). Read back modern at the end. No integration touched.

**⚠ Pictures still to take:** Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.

| Case | Status | User (role) | Records (real numbers) | Pictures |
|---|---|---|---|---|
| [C10005785](https://tms.shopview.com/cases/10005785) | DONE | ST-S-10005785 Tester (ST-S-10005785 Role) | customer: ST-S-10005785 Customer (785 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada, phone 4035550785; Taxes default; shop supplies from the location, 10.5% of labor)<br>contact: ST-S-10005785 Contact<br>asset: ST-S-10005785 Unit<br>workOrder: S2-48471, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00; labor $100.00, shop supplies $10.50, GST (5%) $5.53, subtotal $110.50, total $116.03<br>invoice: INV-S2-48471, invoice date Dec 22, 2026, due Jan 21, 2027 (status read back: Invoiced) | `10005785/01-work-order-modern.png`<br>`10005785/02-invoice-pdf-modern.png`<br>`10005785/01-work-order-legacy.png`<br>`10005785/02-invoice-pdf-legacy.png` |
| [C10005786](https://tms.shopview.com/cases/10005786) | RECORDS DONE — PICTURE NOT TAKEN | ST-S-10005786 Tester (ST-S-10005786 Role) | customer: ST-S-10005786 Customer (786 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada; Taxes default = Default Tax Settings; shop supplies 0)<br>contact: ST-S-10005786 Contact<br>asset: ST-S-10005786 Unit<br>workOrder: S2-48477, status read back Estimate, one line "ST-S-10005786 Part line" with no labor (fixed price $0.00) and one part ST-S-10005786-P "ST-S-10005786 Part", quantity 1, sell $100.00 (cost $60.00); no fees or shop supplies; read back: subtotal $100.00, GST (5%) $5.00, total $105.00; left open | — |
| [C10005787](https://tms.shopview.com/cases/10005787) | RECORDS DONE — PICTURE NOT TAKEN | ST-S-10005787 Tester (ST-S-10005787 Role) | customer: ST-S-10005787 Customer<br>contact: ST-S-10005787 Contact<br>asset: ST-S-10005787 Unit<br>workOrder: S2-48472, one approved line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, left open | — |
| [C10005788](https://tms.shopview.com/cases/10005788) | DONE (record only; no picture needed) | ST-S-10005788 Tester (ST-S-10005788 Role) | customer: ST-S-10005788 Customer (788 ZZAUTOTEST Avenue SE, Calgary, Alberta T2G 0P6, Canada)<br>contact: ST-S-10005788 Contact<br>asset: ST-S-10005788 Unit | — |
| [C10005789](https://tms.shopview.com/cases/10005789) | RECORDS DONE — PICTURE AND EXPORT NOT TAKEN | ST-S-10005789 Tester (ST-S-10005789 Role) | customer: ST-S-10005789 Customer<br>contact: ST-S-10005789 Contact<br>asset: ST-S-10005789 Unit<br>invoices: INV-S2-48473 (work order S2-48473, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, GST $5.53, subtotal $110.50, total $116.03, Dec 22, 2026); INV-S2-48474 (work order S2-48474, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, GST $5.53, subtotal $110.50, total $116.03, Dec 22, 2026) | — |
| [C10005790](https://tms.shopview.com/cases/10005790) | DONE (PDF); customer Invoices tab picture not taken | ST-S-10005790 Tester (ST-S-10005790 Role) | customer: ST-S-10005790 Customer<br>contact: ST-S-10005790 Contact<br>asset: ST-S-10005790 Unit<br>invoice: INV-S2-48475 (work order S2-48475, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, subtotal $110.50, total $116.03, Dec 22, 2026) | `10005790/02-invoice-pdf-modern.png` |
| [C10005797](https://tms.shopview.com/cases/10005797) | RECORDS DONE — PICTURE NOT TAKEN | ST-S-10005797 Tester (ST-S-10005797 Role) | customer: ST-S-10005797 Customer<br>contact: ST-S-10005797 Contact<br>asset: ST-S-10005797 Unit (an asset of ST-S-10005797 Customer) | — |
| [C10005776](https://tms.shopview.com/cases/10005776) | RECORDS DONE — PICTURE NOT TAKEN | ST-S-10005776 Tester (ST-S-10005776 Role) | customer: ST-S-10005776 Customer<br>contact: ST-S-10005776 Contact<br>asset: ST-S-10005776 Unit<br>invoice: INV-S2-48476 (work order S2-48476, one line "Service - Wheels off single axle medium duty" (canned job "Wheels off Driving Force"), Line total $100.00, subtotal $110.50, total $116.03, Dec 22, 2026); AccountingHub is on for staging (organization setting read back: accountingHubEnabled true) | — |
| [C10005772](https://tms.shopview.com/cases/10005772) | LOOK ONLY | — (—) | Not re-measured (sign-in lost). Today's PO and Receiving staging job read at 10:08 UTC that Staging Heavy Duty - 9919 and QB Location (both Canada) are connected to QuickBooks, plus Las Goku (US). Playbook §T (9 Dec, proven): Heavy Duty's invoices land in the sandbox company "STAGING Canada" (sandbox.qbo.intuit.com), which only the QA lead's Intuit login opens. No integration was touched and no invoice was made for this case. | — |
| [C10005595](https://tms.shopview.com/cases/10005595) | LOOK ONLY — NOT DONE | — (—) | New Customer on staging (10:21 UTC, admin) opens with Country pre-filled "Canada" (deployment check picture 02). Whether Country can be cleared and the customer saved with a Canadian postal code was not tried before the sign-in was lost. | — |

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
[https://tms.shopview.com/cases/10005786](https://tms.shopview.com/cases/10005786) · **RECORDS DONE — PICTURE NOT TAKEN**

- **User:** ST-S-10005786 Tester (st.s.10005786.tester.zzautotest@staging.shopview.local) · role **ST-S-10005786 Role** · rights: Customers — View, Work Orders — Create & Edit, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, See Financial Data
- **notPossibleYet:** Finance tab picture. Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005786 Customer" (Taxes on "Default Tax Settings") and its Estimate work order S2-48477, with one part sold at $100.00 and no labor, fees or shop supplies, both set up on staging before Ship To reached it.

### C10005787 — On release day existing work orders read This customer
[https://tms.shopview.com/cases/10005787](https://tms.shopview.com/cases/10005787) · **RECORDS DONE — PICTURE NOT TAKEN**

- **User:** ST-S-10005787 Tester (st.s.10005787.tester.zzautotest@staging.shopview.local) · role **ST-S-10005787 Role** · rights: Customers — View, Work Orders — Create & Edit
- **notPossibleYet:** Customer card picture. Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.
- **Sentences for the case text (Rule 151):**
  - Have work order S2-48472 for "ST-S-10005787 Customer", set up on staging before Ship To reached it.

### C10005788 — On release day no customer has saved Ship To addresses
[https://tms.shopview.com/cases/10005788](https://tms.shopview.com/cases/10005788) · **DONE (record only; no picture needed)**

- **User:** ST-S-10005788 Tester (st.s.10005788.tester.zzautotest@staging.shopview.local) · role **ST-S-10005788 Role** · rights: Customers — View, Customers — Create & Edit
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005788 Customer", set up on staging before Ship To reached it.

### C10005789 — On release day the Sales Tax report's Ship To column is blank
[https://tms.shopview.com/cases/10005789](https://tms.shopview.com/cases/10005789) · **RECORDS DONE — PICTURE AND EXPORT NOT TAKEN**

- **User:** ST-S-10005789 Tester (st.s.10005789.tester.zzautotest@staging.shopview.local) · role **ST-S-10005789 Role** · rights: Customers — View, Reports — Page Access, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, See Financial Data
- **notPossibleYet:** Sales Tax report picture (date range 12/01/2026 to 12/22/2026, search "ST-S-10005789") and the export file. Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.
- **Sentences for the case text (Rule 151):**
  - Have two invoices for the customer "ST-S-10005789 Customer" (INV-S2-48473 and INV-S2-48474, both dated Dec 22, 2026), made on staging before Ship To reached it.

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
[https://tms.shopview.com/cases/10005797](https://tms.shopview.com/cases/10005797) · **RECORDS DONE — PICTURE NOT TAKEN**

- **User:** ST-S-10005797 Tester (st.s.10005797.tester.zzautotest@staging.shopview.local) · role **ST-S-10005797 Role** · rights: Customers — View, Customers — Create & Edit
- **notPossibleYet:** Edit Asset close picture and screen recording. Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005797 Customer" with an asset "ST-S-10005797 Unit", set up on staging before Ship To reached it.

### C10005776 — A This customer invoice reaches AccountingHub exactly as before Ship To
[https://tms.shopview.com/cases/10005776](https://tms.shopview.com/cases/10005776) · **RECORDS DONE — PICTURE NOT TAKEN**

- **User:** ST-S-10005776 Tester (st.s.10005776.tester.zzautotest@staging.shopview.local) · role **ST-S-10005776 Role** · rights: Customers — View, Work Orders — Create & Edit, Invoicing & Payments — View, Invoicing & Payments — Create & Edit, Accounting — Page Access, Accounting Sales — View, See Financial Data
- **finding:** Opening an invoice in AccountingHub needs 'Accounting — Page Access' and 'Accounting Sales — View'; the case's sign-in line does not name them. The role made today has them. Recommendation: add both to the sign-in line.
- **notPossibleYet:** AccountingHub invoice picture. Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.
- **Sentences for the case text (Rule 151):**
  - Have the customer "ST-S-10005776 Customer", set up on staging before Ship To reached it.
  - The attached picture shows, in AccountingHub, invoice INV-S2-48476 for "ST-S-10005776 Customer" (one line, Line total $100.00), made on staging before Ship To reached it.

### C10005772 — Invoices made before the release are not sent to QuickBooks again
[https://tms.shopview.com/cases/10005772](https://tms.shopview.com/cases/10005772) · **LOOK ONLY**

- **lookOnly:** Not re-measured (sign-in lost). Today's PO and Receiving staging job read at 10:08 UTC that Staging Heavy Duty - 9919 and QB Location (both Canada) are connected to QuickBooks, plus Las Goku (US). Playbook §T (9 Dec, proven): Heavy Duty's invoices land in the sandbox company "STAGING Canada" (sandbox.qbo.intuit.com), which only the QA lead's Intuit login opens. No integration was touched and no invoice was made for this case.
- **notPossibleYet:** A picture of the invoice in QuickBooks needs the QA lead's Intuit session. Note: every invoice made at Heavy Duty today (S2-48471, S2-48473 to S2-48476) is exported to QuickBooks by the app on its own.
- **recommendation:** Make invoice for "ST-S-10005772 Customer" at Staging Heavy Duty - 9919 (it goes to STAGING Canada) and picture it in QuickBooks with the QA lead's Intuit session, once he agrees.

### C10005595 — (look only) New Customer without Country
[https://tms.shopview.com/cases/10005595](https://tms.shopview.com/cases/10005595) · **LOOK ONLY — NOT DONE**

- **lookOnly:** New Customer on staging (10:21 UTC, admin) opens with Country pre-filled "Canada" (deployment check picture 02). Whether Country can be cleared and the customer saved with a Canadian postal code was not tried before the sign-in was lost.
- **notPossibleYet:** Not taken yet. The 21 Dec staging sign-in expired at about 10:37 UTC (every stored cookie answered 401, signin_check.mjs 10:41). The QA lead's fresh sign-in arrived about 10:50 as ONE shared session that another worker also uses, with the instruction not to sign in again. The remaining pictures need that session switched to Staging Heavy Duty - 9919 and to each case's own user (impersonation), which would switch it for the other worker too, so it was not done. A read-only check with the shared session at 10:52 UTC found every customer and per-case user still present and the document design setting still modern.

