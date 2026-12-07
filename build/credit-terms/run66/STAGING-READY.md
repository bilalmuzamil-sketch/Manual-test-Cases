# Credit Terms run 66 — STAGING-READY (Rule 126), written 7 Dec 2026

QA lead 7 Dec 2026: the QuickBooks, Accounting-module and portal tests "if that can successfully run on staging let it run on staging then" — they stay on Staging. All 43 are in run 66 (https://tms.shopview.com/runs/66) as Retest, titled "Staging - …", with their first precondition line saying why.

Run them the day the Credit Terms release (SV-11638) is on Staging. Sign in: app.staging.shopview.com (cookies in /tmp only).

| Group | Tests | What Staging must have first |
|---|---|---|
| QuickBooks | 333925, 333926, 333927, 333928, 333929, 333930, 333931, 333932, 333933, 333934, 334075, 334087, 334093, 334106 | Staging connected to its QuickBooks sandbox (Settings > QuickBooks shows the company, not "Connect"); a QuickBooks sandbox sign-in to see what arrived. |
| Pre-release customer/vendor data | 333847, 333848, 333856, 333879, 333940, 333970, 334016, 334017, 334077 | Data from before the release, as the precondition line says (on Staging, before anyone changes it). |
| AccountingHub (Accounting module) | 333922, 334074, 334094, 334095, 334096 | Accounting module on, a user on the "Admin/Accounting" role; AccountingHub pages load (not "Unable to load accounting data"). |
| Pre-release customer data | 333942, 333943, 334103 | Data from before the release, as the precondition line says (on Staging, before anyone changes it). |
| An untouched organization from before the release | 333961, 333963, 333993 | Data from before the release, as the precondition line says (on Staging, before anyone changes it). |
| Pre-release Staging records | 334090, 334091, 334092 | Data from before the release, as the precondition line says (on Staging, before anyone changes it). |
| Vendor Bill Export (Accounting module) | 333916, 334086 | Accounting module switched on for the Staging company; Reports > Export Reports > "Vendor Bill". |
| Customer portal | 333971 | Avatar (top right) > "Customer Portal" opens the portal for the signed-in user. |
| A location with no time zone | 334009 | Data from before the release, as the precondition line says (on Staging, before anyone changes it). |
| Customer status (Accounting module) | 334015 | Accounting module on (customer status lives there). |
| An organization with no settings record | 334097 | Data from before the release, as the precondition line says (on Staging, before anyone changes it). |

Scripts to reuse: QuickBooks state + a fresh invoice `p127_recheck.mjs`; AccountingHub page walk `p130_hub.mjs`; portal entry `p131_portal.mjs`–`p134_portal4.mjs` (playbook 040); data shapes `p135_data.mjs`. Point them at Staging by swapping the cookie file / host.

Count read live 7 Dec 2026: 43 tests.

## Status 7 Dec 2026 ~13:20 UTC (Staging) and what is left — read live from run 66

Done on Staging: 31 of the 43 (Passed, or Failed with SV-13889 / SV-13892, or Blocked with proof). Left, 12:

| Test(s) | State | What is needed / the plan |
|---|---|---|
| 333922, 334074 | Blocked (proved, `redate/claim.json`) | No screen changes an existing invoice's date (Staging and production code alike); SV-11676 S7-R8 calls it "existing behavior". Question to the QA lead / Chris: which screen, or retire. |
| 334097 | Blocked (proved, `neworg/claim.json`) | Every organization gets a settings record at creation (production old code, p162). Retire, or a developer removes one test org's settings record. |
| 333916 (second half) | Blocked | No vendor invoice without a stored due date exists (Staging 3,950, production 146). |
| 333940, 333942, 334103 | Retest | PRODUCTION after the release: pre-release customers made 7 Dec on production (old code) — ZZCTPRE Cod940 4090 (COD, limit 1000), ZZCTPRE Hold942 4090 (Credit Hold, 1000), ZZCTPRE Cod103 4090 (COD, 1000). Balances made 7 Dec 13:01 UTC (p163/p164, read back p165): Cod940 — invoice S-1987 unpaid $191.75, COD, limit 1000; Hold942 — invoice S-1988 unpaid $191.75 (invoiced on Net 30, then put back to Credit Hold, limit 1000 — Credit Hold blocks Create Invoice). Location Truck Hill 1. |
| 334017 | Retest | PRODUCTION after the release: vendors ZZCTPRE VendNET45 4090 ("NET 45") and ZZCTPRE VendNet45Inactive 4090. |
| 333847, 333856, 333943, 334016 | Retest | Blank-term customer/vendor: no route makes one (Staging API/import/screen apply the default; production import also turned blanks into COD, p157). Needs a developer, or retire. |
| 334097 (after release) | — | A production organization made 7 Dec before the release: "ZZ CT PreRelease Org 210422" — but it already has a settings record, so it does not fit. |

Test-location changes on Staging (left in place, Rule 107): "ZZAUTOTEST Location Empty" has its Timezone blank (334009).
