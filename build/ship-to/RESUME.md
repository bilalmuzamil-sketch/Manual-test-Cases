# RESUME — Ship To, TMS run 70 (overwritten every step; Rule 150)

**State 24 Dec 2026, 04:15 UTC — testing is ON, unattended (his order 19:18 UTC: "Keep on creating the story defects I will review them on Jira … continue unattended … keep yourself fully unblocked").** TMS Evidence Run, General scope, no PRD comparison.
- Story Defects are filed WHATEVER the story's status (23 Dec 21:20 UTC, Rule 112.9) and need NO per-ticket ask here: genuine_gate.py must pass, Assignee Dipesh, QA Assignee the QA lead, bare link as a bullet in Slack C0CMD090CSH thread 1798040807.304989, test Failed with the ticket, prefix sweep, `run70/DEFECTS-FILED.md`, `report/ship-to-tickets.csv`.
- Status page https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V refreshed every hour (scheduled task trig_01DCvxPupkNzPaGufmfvjcUy at :58): make_status_csv.py → upload both CSVs as assets → ArtifactData batch on datasets/tests + datasets/tickets. Page HTML = db files/index.html.
- Order: main → AccountingHub / Public API / browser-only / QuickBooks → customer portal → Design (portal is on loan, so design is being finished now).

## Left (444 Passed, 14 Failed on 8 defects; 22 wait for others, 19 for Staging, 2 not run until 07:00 UTC)
- QuickBooks: DONE, 21 tests posted 24 Dec 04:12 UTC (`run70/qb_fill.py`, kit `build/testing-tools/qbo/`, L0934 + L0938). The kept QuickBooks browser is no longer needed.
- Dipesh: NO Slack message to him; the QA lead spoke to him in person.
- After 07:00 UTC 24 Dec: 10005760, 10005915 (`run70/overnight.json`: S13430-21729, S13430-21725).
- 14 tests wait for Dipesh's new build (10007889-99, 827, 910, 911): `curl -s https://sv13430.qa.shopview.com | grep app-version`, today v26.52.0-4188232.
- Portal 10005777/78/79: on loan to SV-14396 (check: OPTIONS https://shopview-portal-feature-branch-2-hcmjtm.laravel.cloud/sso-login with Origin https://sv13430.qa.shopview.com).
- Nothing is held for his decision any more; `run70/hold.json` names who each waiting test waits for (10005833 = Chris, question 57). Questions 53-57 on Chris's page: if he answers differently from the corrected tests, change them (`run70/edit_tests.py` holds what was changed) and run them again. Wording gaps and findings: `run70/FINDINGS.md`.
- 16 release-day tests wait for the feature on Staging. Sign-ins end 24 Dec 15:27 UTC.
- A posted TMS comment cannot be edited (PATCH /results/<id> = 404): post a corrected result.

## How it runs
- `e2e/rerun.sh <section> <tag> [ids]` (ST_WORKPLACE, ST_SOLO=1), at most 4 lanes; `e2e/queue.sh` runs lanes one after another. Checker = `e2e/engine.ts` + `rules*.ts`.
- After posting: `run70_snapshot.py x.json --compare snap-70-start.json`, `tms_prefix_sweep.py --run 70`, page refresh, commit.
- Sales Tax Collected lists only PAID invoices, by the day they were PAID.
