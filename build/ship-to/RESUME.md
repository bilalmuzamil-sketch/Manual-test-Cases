# RESUME — Ship To, TMS run 70 (overwritten every step; Rule 150)

**State 23 Dec 2026, 17:02 UTC — testing is ON (his go: 15:38 UTC; "Continue unattended as I am going to sleep" 15:55 UTC).** TMS Evidence Run, General scope, no PRD comparison.
Order: main tests → AccountingHub / Public API / browser-only / QuickBooks (qb1) → DESIGN (section 18, 82) → CUSTOMER PORTAL (section 15, 2) last.

## How it runs
- Checker: `e2e/engine.ts` + `rules*.ts` read each test's own steps and expected lines; `jobs.ts` makes the records. `e2e/gaps.sh 01,02` = what it cannot follow yet.
- One lane: `/tmp/claude-0/shipto/lanes.sh <tag> "05 06" "08 09"` (recreate from `e2e/lane.sh` if /tmp is gone). **At most 4 lanes: 7 slowed the site to 60-second answers and made false misses.**
- What is left: `python3 /tmp/claude-0/shipto/bad.py 01 03 …` (newest result per test) — or `e2e/rerun.sh <section> <tag>` which runs only what is not fully verified.
- Post: `cd run70 && python3 post_run70.py <section>` (only fully verified tests; ledger `results/posted.json`). Hand-looked lines go in `run70/judged.json`.
- After posting: `run70_snapshot.py x.json --compare snap-70-start.json`, `tms_prefix_sweep.py --run 70`, status page refresh.

## Special ones
- `run70/overnight.json`: S13430-21725 (invoice+payment 23 Dec) and S13430-21729 (with credit CM13430-4424) → after **07:00 UTC 24 Dec** (midnight at the shop): 10005760 (issue a credit today, report rows) and 10005915 (reverse the credit today, report rows).
- Run ALONE with `ST_SOLO=1`: 10005890, 10007903 (switch the organization's review setting off and back on).
- Need a developer: 10005708, 10005906 (a location cannot be saved without a tax; no screen or address sets an organization-wide default tax). 10005698 / 10006539 use S13430-20950 / S13430-21557, once each.
- Sales Tax Collected lists only PAID invoices, by the day they were PAID.
- Sign-ins end 24 Dec 15:27 UTC.

**Slack thread for approved Ship To defects (bare link as a bullet, nothing else): channel C0CMD090CSH, thread 1798040807.304989 ("Ship-To – Story Defects Thread", made by him 23 Dec 15:46 UTC). NOT 1796847075.296729: that one is Bill To's.**

## Possible real differences (stories were Code Review at 12:03 UTC 23 Dec → Blocked, ticket prepared, nothing filed)
- 10005604: a tax deleted in another tab is not refused by "Save" in Add Address inside Edit Customer.
- 10007811: Edit Asset save refused (nothing saved) but "Name already used" did not show in the window.
