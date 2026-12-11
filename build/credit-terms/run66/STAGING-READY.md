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
| 333922, 334074 | RETIRED 7 Dec | Chris deleted S7-R8 (PRD v14); SV-13896 Obsolete; cases soft-deleted on the QA lead's yes. |
| 334097 | RETIRED 7 Dec (QA lead) | Case 724096 soft-deleted; snapshot in recheck/. |
| 333916 | PASSED + RETIRED 7 Dec (QA lead) | Blank-due half cannot occur; case 724039 soft-deleted. |
| 334094 (step 2, IBS) | Blocked — decision with the QA lead | Tested via IBS batches (no connection needed, L0753): the batch CSV has no due date and no term; the batch invoice PDF prints the own term name + due date; production the same. S8-R8 says own names never reach IBS. |
| 333940, 333942, 334103 | Retest | PRODUCTION after the release: pre-release customers made 7 Dec on production (old code) — ZZCTPRE Cod940 4090 (COD, limit 1000), ZZCTPRE Hold942 4090 (Credit Hold, 1000), ZZCTPRE Cod103 4090 (COD, 1000). Balances made 7 Dec 13:01 UTC (p163/p164, read back p165): Cod940 — invoice S-1987 unpaid $191.75, COD, limit 1000; Hold942 — invoice S-1988 unpaid $191.75 (invoiced on Net 30, then put back to Credit Hold, limit 1000 — Credit Hold blocks Create Invoice). Location Truck Hill 1. |
| 334017 | Retest | PRODUCTION after the release: vendors ZZCTPRE VendNET45 4090 ("NET 45") and ZZCTPRE VendNet45Inactive 4090. |
| 333847, 333856, 333943, 334016 | Retest | PRODUCTION after the release: customers ZZCTPRE Blank847/Blank856/Blank016 4090 (limit 0) and ZZCTPRE Blank943 4090 (limit 500) stored with a blank term (" ", old code, p167). Blank-term vendors: 3,980 on Staging (s52); production vendor ZZCTPRE VendBlank016 4090. |
| 334097 (after release) | — | A production organization made 7 Dec before the release: "ZZ CT PreRelease Org 210422" — but it already has a settings record, so it does not fit. |

Test-location changes on Staging (left in place, Rule 107): "ZZAUTOTEST Location Empty" has its Timezone blank (334009).

## 10 Dec 2026 11:47 UTC — RELEASE IS ON PRODUCTION (v26.50.0); the 8 post-release tests are POSTPONED by the QA lead
- p168 (11:47 UTC): production's credit-terms list answers 200 — the Credit Terms release is live.
- QA lead, 10 Dec: "Postpone the credit terms test and we can do them after we are done with bill to". Run 333940, 333942, 334103, 334017, 333847, 333856, 333943, 334016 on production AFTER Bill To run 62 is finished.
- Before running: read the ZZCTPRE records' state again (the release may have converted blank terms / old limits); the prepared balances ($191.75) are below the $1,000 limits the cases describe — check each precondition and top up balances if needed.

## 11 Dec 2026 ~14:40 UTC — the 8 post-release tests RUN ON PRODUCTION (QA lead Q20 A: "start them now")
Production build v26.50.1-e47bfa5, location Truck Hill 1. Scripts p170 (read back) · p171 (unpaid balance over the old limit) · p172 (screens) · p173 (Counter Sale exists, COD) · p174 (Public API) · p175 (pictures) · `ct8_post.py` (annotated pictures ev172/<item>/out + texts + posting).
| Item · case | Result | Key fact |
|---|---|---|
| 334016 · 724148 | Passed 94108 | COD 720 → 719 after the blank-term customer moved to Net 30 |
| 334017 · 724150 | Passed 94109 | Net 45 vendors 2 ("NET 45" + inactive) → 1; Net 60 0 → 1 |
| 333847 · 723966 | Passed 94110 | Move To empty, no hint; blank-term customer listed; Counter Sale (exists, COD) not listed |
| 333856 · 723975 | Passed 94111 | toast + note "Credit term changed from COD to Due on Receipt by … (Move Customers)." (Due on Receipt left as the default) |
| 333940 · 724064 | Passed 94112 | Cod940 COD, limit $1,000, owes $1,234 → no confirmation, no badge (S1-2007) |
| 333943 · 724067 | Passed 94113 | Blank943 limit $500 owes $667 → no confirmation |
| 334103 · 724084 | Passed 94114 | Public API phone-only keeps 100000 cents; credit_term COD → 0 (key /tmp/svapi/prod-key) |
| 333942 · 724066 | **Blocked 94115** | Credit Hold message shown, but Hold942 owes only $191.75 (< $1,000) and cannot be raised on the new code → QA lead asked (accept as Passed vs developer seeds a balance) |
Production trap: New Work Order requires an Asset ("Asset is a required field").
