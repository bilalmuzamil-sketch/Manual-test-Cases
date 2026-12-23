# Ship To — PROJECT-STATE (canonical live document)

**Status 23 Dec 2026: READY, waiting for the QA lead's green flag (W17); his decisions are in RESUME.md. No Ship To test has been run by this session.**

## Inputs (all read live 23 Dec 2026, ~10:15 UTC)
- **TMS run 70 "Ship To - Execution"** https://tms.shopview.com/runs/70 — 477 tests, all ours (created_by 4): 465 Untested · 11 Retest · 1 Skipped. Also in Mudassir's run 102 "Demo Day Regression - Bill To / Ship To (Dec 21)" (his; not ours to fill).
- **Epic SV-13430** Ready for Development; stories **SV-13627 … SV-13641 and SV-14691 all "Code Review"** ⇒ Rule 112: a failure cannot become a story defect yet (Blocked + story status in the comment). Re-read statuses before every ask.
- **PRD** Confluence 1044676610 (Chris Ward) **v36**, 22 Dec 15:43 UTC. Only its outline was read here (Rule 81: source check needs his yes). Tech plan: Dipesh's Slack DM 23 Dec (Phase 11 = PRD v34–v36).
- **PR** ShopView/shopview#5170. Slack: #fs-bill-to-ship-to (C0CMD090CSH).
- The cases are maintained by the "0.0 - PRD review" session; read its case text as delivered, never its rules (119).

## Sites
| Site | Version 23 Dec | Ship To | Use |
|---|---|---|---|
| https://sv13430.qa.shopview.com | v26.52.0-4188232 (12:02 UTC; 8e20e02 in the morning) | yes | main; customer portal + Open API enabled (Dipesh) |
| https://qb1.qa.shopview.com | v26.52.0-4188232 (12:02 UTC) | yes | QuickBooks. **Same API and data as sv13430** (sv13430api) |
| https://app.staging.shopview.com | v26.52.0-d84343c (12:02 UTC) | **NO** (0 of 1,114 served files) | after release only |
- Dipesh will redeploy sv13430 with PRD v34–v36 once his self-review is approved (Slack 23 Dec 14:11 +04), with a heads-up. Read app-version before every batch.

## QuickBooks (QA lead's order 23 Dec: "Anything related to QB for this feature needs to be tested here: https://qb1.qa.shopview.com/ … The rest including the customer portal … and accounting hub related things can be tested here: https://sv13430.qa.shopview.com/")
- Connected PER LOCATION (read myself 23 Dec 10:46 UTC, `e2e/tests/01-quickbooks-connected.spec.ts`): **South Dallas Service Center → company QA 1 CA (Canada)** · **ZZAUTOTEST Ship To US → QA 1 US** · Fort Worth Fleet Center NOT connected (that is what case 10005769 needs). Companies named by the QA lead to the build verification session; the company names are not yet seen by me.
- The page is Settings → QuickBooks. It warned that the mapping of the tax "HST BC" points to a QuickBooks item that no longer exists: pick another tax for the Canadian tests or re-map it first.
- **One QuickBooks login is shared by all sessions: a sign-in in one signs the other out.** Agree the turn with the QA lead; open it from the newest saved session, block only sign-OUT requests, save the session again at the end (their pattern `probe/qb.mjs`, ours `build/bill-to/stg/r16_qb.mjs`).
- I land on Fort Worth: set ST_WORKPLACE="South Dallas" or "ZZAUTOTEST Ship To US" for run.sh.

## Facts from the build verification session (branch claude/build-verification-setup-aieu36, build/ship-to-bv; facts only, Rule 119)
- "Create Invoice" opens "New Customer Payment"; closing it with the X REMOVES the invoice; customers with credit terms also get "Charge Account".
- "Issue Refund" stays grey until the invoice has a payment. The credit memo prints from the customer's Invoices tab (needs 'View and Manage AP/AR Data').
- "Legacy invoice layout" (Settings → Invoice) is one switch for the WHOLE organization: flipping it changes invoices for every session on the site. Put it back at once.
- Several invoices print together only in AccountingHub → Invoices. Counter Sale is listed as "Bowline Energy Services". Internal Work Orders are off.
- Customer portal: staff side = initials menu → "Customer Portal New"; a contact gets the invitation as soon as "Customer Portal Access" is saved; an estimate goes with "Send to Portal".
- After Dipesh's update re-check the waiting tests and the 32 on the same screens: 10005538 10005539 10005714–10005719 10005723 10005724 10005726 10007816 10007849 10007851 10005827 10005828 10005600 10005601 10005880 10007815 10005817 10005623 10005624 10007803 10007813 10005604 10005700 10006538 10007805 10007806 10007819 10007821.
- That session was RUNNING on this site at 10:24 UTC and passed 14 of the 16 on-hold tests at 10:47 UTC without pictures; the QA lead chose that I run all 16.

## Plan (run70/PLAN.csv — one row per test)
| Group (re-counted 23 Dec 11:05 UTC) | Tests | Where |
|---|---|---|
| A main | 313 | sv13430 |
| B design | 82 | sv13430 (pictures attached to the cases) |
| C2 AccountingHub · C3 portal · C4 Public API | 3 · 2 · 7 | sv13430 |
| D QuickBooks | 17 | qb1 |
| G2 in my test browser (his yes) | 16 | 13 sv13430 · 3 qb1 |
| **can run now** | **440** | |
| E waiting (Dipesh, Chris, developer data) + 2 held (10007827, 10005594) | 19 | sv13430 |
| F after release (all 16 carry their "before" pictures) | 16 | staging |
| Z retired | 2 | - |

Order: 00 sign-in check → A by section (seed per test: ~100 taxes, one customer per test) → B → C → D → G → E after the deploy.

## Tools
- `run70/fetch_run70.py` re-reads the run (sheets `run70/sections/*.txt`, PLAN.csv). `run70/run70_snapshot.py` + `snap-70-before-start.json` (477 tests, 12 results) = proof nothing is lost.
- `e2e/run.sh <sv13430|qb1|staging> <name> [args]` runs `e2e/tests/*` on the Bill To harness (`build/bill-to/e2e/fixtures`). `tests/00-signin.spec.ts` first.
- App calls (read from the app's served code, NOT yet used signed in): GET/POST customers/{id}/ship-to-addresses · POST …/{addr}/change · …/{addr}/delete · GET …/{addr}/open-documents · POST customers/{id}/default-ship-to · POST work-orders/{id}/ship-to (mode one_off + save_to_customer …) · GET ship-to-addresses/suggestions · …/tax-suggestion. Customer/asset saves carry ship_to_address_changes + default_ship_to_address_id / ship_to_address_id. The exact address field names: capture from the first save made on screen.
