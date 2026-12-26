# Ship To — PROJECT-STATE (canonical live document)

**26 Dec 2026, regression check Production against Staging: no regression found.** Plan, results and compare tool: `regression/PLAN.md`, `regression/RESULTS.md`, `regression/regdiff.py`; steps `e2e/tests/130..142-reg-*.spec.ts`; answers on the watch list page (https://claude.ai/code/artifact/3a1f5f6f-29b5-4337-9c76-86c008a27050).

**Status 23 Dec 2026: TESTING since 15:40 UTC (his go in chat); live state in RESUME.md.**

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

## Chris Ward's answers (read 23 Dec 2026, 17:13 UTC, from the two question pages; Slack DM "Answered my man" 16:59 UTC) — PRD now v38
Pages: https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR (questions 1-51, all answered) · https://claude.ai/artifact/LBx2vbYk8jbWT5DFmtd8EK (12, 13, 15, 16, 18, 19, 20, all A).
**Asked of Dipesh today, NOT on sv13430 v26.52.0-4188232 (Slack #fs-bill-to-ship-to 23 Dec 13:31 UTC, and v38 16:59 UTC) — a mismatch here was a wait until 24 Dec; since then (Rule 112.10) it is a Failed test with a Story Defect: SV-14843, SV-14844, SV-14845:**
1. S5-E3 both "Invoice not created…" messages also from Create Invoice (Q40); v38 (Q50): "The message shows once. The next Create Invoice click creates the invoice with the Ship To the field shows."
2. S4-R2/S4-R3 the gray "Used before in [ZIP/Postal]: [tax]" line: also for the same street in Edit Address (Q46); shows once the user picks another tax (Q49); v38 (page 2, Q18): "Hide the gray line only while it names the tax that is picked now, in Add Address and Edit Address."
3. Same-address check also compares Address 2 (page 2, Q13) — "so both suites can be saved".
4. S10-N5 the 500-limit message as soon as Update All is clicked in Edit Address, also from Edit Customer (Q42).
**24 Dec 2026: requirements now version 40** (read live 02:24 UTC): Q52 answered a — "Add To Customer" while completing a work order merges the two assets (S7-R10); the customer's own other asset ("Yes") still does not. Questions 53-57 added 24 Dec 02:40 UTC (delete title · + and "!" marks · browser Back · double-click · long name on the card); the 11 tests were corrected first on the QA lead's order (`run70/edit_tests.py`): if Chris answers differently, change those tests again and re-run.
**No build change:** Q41 refund: credit memo carries the Ship To, cheque none · Q43 US out-of-state tax · Q44 invoiced document has no Change Customer · Q45 no Merge button · Q47/Q48 the 500 limit counts only documents Update All would change, per address · Q51 "Changing the VIN on a work order" is taken out of S7-R10: "assets merge only when a VIN is changed in Edit Asset" · page 2 Q19, Q20 ("Add To Customer" follows the same rule).
**Tests touched:** 10007895, 10007896 (gray line; failed here = waiting for the build), 10007894, 10007815, 10005600 (check wording against v38) · 10007889, 10007890, 10007891, 10007892, 10007893 (suites) · 10007897, 10007826, 10007827, 10007898 (messages) · 10007899 (500 limit from Edit Customer) · **10005890, 10007903 are out of date after Q51** (they expect a merge from a work order): not run until their wording follows the answer. The tests are kept by the "0.0 - PRD review" session: re-pull (`run70/fetch_run70.py`, `e2e/make_cases.py`) before running any of these.
