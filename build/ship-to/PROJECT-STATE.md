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
| https://sv13430.qa.shopview.com | v26.50.4-8e20e02 | yes | main; customer portal + Open API enabled (Dipesh) |
| https://qb1.qa.shopview.com | v26.50.3-2d2209a | yes | QuickBooks. **Same API and data as sv13430** (sv13430api) |
| https://app.staging.shopview.com | v26.50.4-7958ca9 | **NO** (0 of 1,114 served files) | after release only |
- Dipesh will redeploy sv13430 with PRD v34–v36 once his self-review is approved (Slack 23 Dec 14:11 +04), with a heads-up. Read app-version before every batch.

## Plan (run70/PLAN.csv — one row per test)
| Group | Tests | Where |
|---|---|---|
| A main | 312 | sv13430 |
| B design | 82 | sv13430 (pictures attached to the cases) |
| C2 AccountingHub · C3 portal · C4 Public API | 3 · 2 · 5 | sv13430 |
| D QuickBooks | 17 | qb1 |
| **can run now** | **421** | |
| E waiting (Dipesh's deploy, Chris Q44/Q45, developer data) | 17 | sv13430 |
| F after release (all 16 carry their "before" pictures) | 16 | staging |
| G held as not doable by hand (16 of 22 "one direct run in the test browser") | 22 | sv13430 / qb1 |
| Z retired | 1 | - |

Order: 00 sign-in check → A by section (seed per test: ~100 taxes, one customer per test) → B → C → D → G → E after the deploy.

## Tools
- `run70/fetch_run70.py` re-reads the run (sheets `run70/sections/*.txt`, PLAN.csv). `run70/run70_snapshot.py` + `snap-70-before-start.json` (477 tests, 12 results) = proof nothing is lost.
- `e2e/run.sh <sv13430|qb1|staging> <name> [args]` runs `e2e/tests/*` on the Bill To harness (`build/bill-to/e2e/fixtures`). `tests/00-signin.spec.ts` first.
- App calls (read from the app's served code, NOT yet used signed in): GET/POST customers/{id}/ship-to-addresses · POST …/{addr}/change · …/{addr}/delete · GET …/{addr}/open-documents · POST customers/{id}/default-ship-to · POST work-orders/{id}/ship-to (mode one_off + save_to_customer …) · GET ship-to-addresses/suggestions · …/tax-suggestion. Customer/asset saves carry ship_to_address_changes + default_ship_to_address_id / ship_to_address_id. The exact address field names: capture from the first save made on screen.
