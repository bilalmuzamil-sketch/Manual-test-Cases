# Ship To on Staging — ready list (24 Dec 2026)
**25 Dec 2026, QA lead: check every hour, start by itself and unattended when Ship To is there, stop the hourly check then.** (scheduled task "Is Ship To on Staging yet? (hourly)", trig_01PBi2dwoCKqLwCeuXUCFWEX)

**Is it there yet?** `bash build/ship-to/stg/shipto_on_staging.sh` (20 s, last line SHIP TO: YES|NO). 24 Dec 14:42 UTC, v26.52.3-236367c: **0 of 1,117 files, not there**.

## BEFORE the deploy (cannot be done afterwards)
1. **No setting to switch off for Ship To.** QA lead, 24 Dec: the one he remembered was "Require Review Before Completion", and it was for another feature. It is off on Staging already.
2. **DONE 24 Dec 15:03-15:13 UTC:** every "before" record of the 16 tests re-read, all there, same numbers, states and totals (Staging v26.52.3-236367c): ShopView 16 customers, 14 work orders, 1 part sale · AccountingHub S-48476 $116.03 Posted · QuickBooks STAGING Canada and QA 2 US: 8 invoices, 4 credit memos, cheque and check. Repeat right before the deploy if days pass: specs 63 and 64, `testing-tools/qbo/names.mjs`.
3. **25 Dec 15:07 UTC: both sign-ins fresh and proved (Staging ends about 26 Dec 15:00 UTC: ask for a new one from ~13:00; QuickBooks browser kept alive on STAGING Canada). `stg/shipto_on_staging.sh` shows both.** QuickBooks sign-in (STAGING Canada, and the US company for 10007842, 10007844-10007846); Las Goku needs four matches (Labor, Shop Supplies, Part, Tax GST) before the US tests, emptied after.

## RUN PLAN (25 Dec 2026): quick, without losing quality
All commands from `build/ship-to/e2e` unless said. Result folders on Staging start with `st-g…`, on the test site with `st-s…`; they never mix. Location: Staging Heavy Duty - 9919 (GST 5%, America/Edmonton, supplies 10.5%, pays to Lethbridge, so Remit Payment To prints) stands for BOTH test-site locations "South Dallas" and "ZZAUTOTEST Remit Elsewhere".
0. **Minute 0:** delete the hourly check task · `./run.sh staging signin tests/00-signin.spec.ts`, read the build · `run70/run70_snapshot.py` before · tell him it has started · hourly refresh task for the Staging page https://claude.ai/artifact/1uXpkum6MbzW27kXfEXkQJ (`report/make_staging_csv.py`, both CSVs as assets, datasets/tests + datasets/tickets) · delete the test-site page's refresh task trig_01DCvxPupkNzPaGufmfvjcUy (its testing is finished).
1. **Release day first (~5 min), before anything touches old records:** `MODE=check ST_WORKPLACE="Heavy Duty" ./run.sh staging rd<n> tests/82-release-day.spec.ts -g <case>` (8 checks; one lane per case, 10005785 alone because it switches the invoice layout). It compares with `stg/release-day-before.json` (saved 25 Dec 11:20-11:35 UTC with the same reader); pictures in /tmp/claude-0/shipto/rd/after, the 22 Dec pictures with `python3 ../tools/fetch_design_pics.py <ids>`. DIFF lines are looked at one by one: a Ship To field or column the test names is expected, anything else is a finding.
2. **Main tests (365), 6 lanes:** `WHY_NOW="the Staging run" ST_LITERAL=1 SITE=staging LANES=6 ./lanes_new_tester.sh main "$(python3 -c "import json;print(' '.join(json.load(open('../stg/run-lists.json'))['main']))")"`. Watch the answer time in the logs ("pace: Staging answers in"); above ~4 s take a lane away (kill -USR2 on xargs). A miss is repeated alone once; twice the same = look at the picture, then the genuineness gate.
3. **At the same time, one person-like lane:** address suggestions 10005589-10005591 (work only on Staging), AccountingHub, portal, public API, browser-only.
4. **Tests that switch a company setting (10, run-lists "solo"), alone,** when the main lanes are done; the setting is put back and read back.
5. **Design (75):** same lanes; every "look" line is judged from the Staging picture beside the design picture. `run70/judged-staging.json` starts empty: nothing seen on the test site counts.
6. **QuickBooks (19 + 8):** needs the QuickBooks sign-in. Canada = Heavy Duty (STAGING Canada), US = Las Goku (QA 2 US; four matches first: Labor, Shop Supplies, Part, Tax GST, emptied after).
7. **Posting, section by section as they finish:** `ST_SITE=staging ST_BUILD=<build> python3 ../run70/post_run70.py <section>` (own ledger results/posted-staging.json; first line "Passed - Staging (app.staging.shopview.com), build …"). Misses: Story Defect after the genuineness gate, row in `report/staging-tickets.csv`, Slack thread, test Failed; then `python3 build/testing-tools/tms_prefix_sweep.py --run 70` (ticket number in the title: allowed without asking).
8. **End:** snapshot compare, `failed_have_tickets.py 70` = 0, pages, report.

**Texts (QA lead 25 Dec, 14:16 and 14:25 UTC):** the tests run exactly as they are in the library (put back to 25 Dec 10:53 UTC). **No test is edited, on Staging either, without his yes to the exact words (Rule 176), and only after the check against the writing and build sessions' live rules (Rule 177).** A test that cannot be passed as written: result with what happened, proposed words to him.

**Rehearsed on Staging 25 Dec (without Ship To):** 135 tests that between them use every kind of set-up sentence were run up to their first step (`ST_NOSHIP=1 ST_PREONLY=1`); see the result at the end of this file. **Known to need a person or another way on Staging:** 10005906 (a location without a tax: a developer made one on the test site) · 10005698 and 10006539 (work orders a developer prepared) · 10005659 (second organization; the test-site one is not on Staging).

## The 19 tests that only run on Staging
- 3 address suggestions while typing a street: 10005589, 10005590, 10005591.
- 7 release day: 10005785, 10005786, 10005787, 10005788, 10005789, 10005790, 10005797.
- 1 AccountingHub: 10005776.
- 8 QuickBooks: 10005772, 10007840, 10007841, 10007842, 10007843, 10007844, 10007845, 10007846.

## AFTER the deploy, in this order
1. `run.sh staging signin tests/00-signin.spec.ts`; read the build from the log; ship the version into every result.
2. The 7 release-day tests first (nobody has touched the old records yet), then AccountingHub, QuickBooks, address suggestions.
3. If he wants the whole run on Staging too (as with Bill To): `lanes_new_tester.sh` with the Staging sign-in; seeds must be made there first (taxes, customers); `ST_WORKPLACE="Staging Heavy Duty"`.
4. Dark spots on Staging: address suggestions work there (test site's address key is revoked); QuickBooks sits only at Heavy Duty, QB Location, Las Goku.

**25 Dec 14:16 — ALL TESTS ARE BACK TO THE TEXT OF 25 DEC 10:53:35 UTC (when C10005833, the last remaining test, passed), on the QA lead's word: "I want all the test cases to be reverted into the state where you ended up testing and passing the last remaining test case."** This OVERRULES every note above that says to load or write proposed-b, -c, -d or -e: they are withdrawn. `e2e/cases` = the library text. 3 tests that already had the "New Line" sentence then still have it.
**On Staging:** a wording problem is sent to the QA lead as one list, per change: test + links, section (preconditions / step n / expected n), the words there now, the words I propose, why (Rule 171 cl. 8); nothing is changed before his yes. Things seen on the screen that such words can use: `newcomer/words-check.md`, L0974.
**First hour after Ship To is there, for Dipesh (draft W43):** make two paid work orders (10005698; 10006539 with its tax already deleted while Paid) and a customer for "Old Canada Texas" (10005594), give the QA lead the two numbers + the customer name as a draft. 10005906: `ST_WORKPLACE="ZZAUTOTEST Spare Location"` once its tax is emptied; the default tax is changed and put back by `rules09.ts`. 10005659: DONE, second organization "ZZAUTOTEST Second Org 356208"; sign-in state /tmp/qa-cookies/stg-st-orgb-state.json (run `tests/11-second-org.spec.ts` without PHASE to sign in again).
**His question 25 Dec ~14:10 (can another session run these tests on a new build without seeded data?):** answered: not proved. The facts are in the chat answer; no extra proof run is planned, the rules that asked for it were removed.
