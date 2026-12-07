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
