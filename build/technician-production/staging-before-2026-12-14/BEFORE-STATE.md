# FM - Sales by Technician: staging "before" pictures for INV-02 to INV-06 (Rule 149, Rule 151 amendment)

Taken on staging **before FM - Sales by Technician is deployed to staging** (Technician Production is not in the staging Reports menu on this build).

- Build: `v26.50.1-d05a5e0` (app-version meta on https://app.staging.shopview.com/)
- When (UTC): INV-02..05 2026-12-14T15:20:29.747Z run; INV-06 2026-12-14T15:35:55.620Z run
- User: DEV MODE Admin quick-login (shown as "Admin Shopview")
- Location: Staging Heavy Duty - 9919 (workplace time zone America/Edmonton); the header was checked to read "Staging Heavy Duty - 9919" at capture and again after each capture
- Browser time zone: America/Edmonton; window 1600 px wide; light mode
- Date filter: "Last month" (November 2026) on every report; every other filter left at its default
- Every row: full-page picture + scroll parts (`-partNN.png`) of the table; CSV export saved where the report offers one

| Case | Report | Pictures | CSV | Location OK at / after capture | Last month shown |
|---|---|---|---|---|---|
| INV-02 C10006416 https://tms.shopview.com/cases/10006416 | Technician Efficiency | INV-02-before-Technician-Efficiency.png + 2 parts | — | True / True | False |
| INV-03 C10006417 https://tms.shopview.com/cases/10006417 | Sales By Customer | INV-03-before-Sales-By-Customer.png + 3 parts | INV-03-before-Sales-By-Customer.csv | True / True | False |
| INV-04 C10006418 https://tms.shopview.com/cases/10006418 | Technician Utilization | INV-04-before-Technician-Utilization.png + 2 parts | INV-04-before-Technician-Utilization.csv | True / True | False |
| INV-05 C10006419 https://tms.shopview.com/cases/10006419 | Sales By Representative | INV-05-before-Sales-By-Representative.png + 2 parts | INV-05-before-Sales-By-Representative.csv | True / True | False |
| INV-06 C10006420 https://tms.shopview.com/cases/10006420 | Timesheet Activities | INV-06-before-Timesheet-Activities.png + 3 parts | — | True / True | True |

**Trap found while taking these (recorded in the playbook):** the app takes the location from the browser's saved value `location`, not from the server's change-location call. The first two attempts at these pictures came out at "ZZAUTOTEST Location Empty" / "Staging Lethbridge - 4310" / "DVI Test" and were thrown away. Set both before opening a report, and check the header.

Next: with the QA lead's go-ahead, move INV-02..06 to the suite's "To be Run On Staging" folder, attach these pictures, and point each case at them (Rule 151 amendment). No TMS write done yet.
