# RESUME — Ship To, TMS run 70 (overwritten every step; Rule 150)

**State 23 Dec 2026, 20:25 UTC — testing is ON, unattended (his order 19:18 UTC: "Keep on creating the story defects I will review them on Jira … continue unattended … keep yourself fully unblocked").** TMS Evidence Run, General scope, no PRD comparison.
- Story Defects need NO per-ticket ask here: genuine_gate.py must pass, Assignee Dipesh, QA Assignee the QA lead, bare link as a bullet in Slack C0CMD090CSH thread 1798040807.304989, test Failed with the ticket, prefix sweep, `run70/DEFECTS-FILED.md`, `report/ship-to-tickets.csv`.
- Status page https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V refreshed every hour (scheduled task trig_01DCvxPupkNzPaGufmfvjcUy at :58): make_status_csv.py → upload both CSVs as assets → ArtifactData batch on datasets/tests + datasets/tickets. Page HTML = db files/index.html.
- Order: main → AccountingHub / Public API / browser-only / QuickBooks → customer portal → Design (portal is on loan, so design is being finished now).

## Left
- Design (section 18): `python3 /tmp/claude-0/shipto/show.py <id>`, judge with `tools/multi.py` + `tools/j.py`, post `post_run70.py 18 --only …`. Open: 10005862 (alone, no legacy lane), 10005866, 10005868, 10005871, 10005875, 10005900.
- Leftovers: 10007824, 10005723, 10007900; alone (`e2e/queue.sh … "SOLO …"`): 10007818, 10007828 (section 05), 10007903, 10007907 (section 07); one-use work orders 10005698 = S13430-20950, 10006539 = S13430-21557.
- After 07:00 UTC 24 Dec: 10005760, 10005915 (`run70/overnight.json`).
- Wait for his new QuickBooks sign-in: section 13 (18), 10007838, 10007839, 10007905, 10007906, 10005771, 10005779.
- Portal 10005777/78: on loan to SV-14396 (check: OPTIONS https://shopview-portal-feature-branch-2-hcmjtm.laravel.cloud/sso-login with Origin https://sv13430.qa.shopview.com).
- Held for his decision: `run70/hold.json`; wording gaps and findings: `run70/FINDINGS.md`.
- Sign-ins end 24 Dec 15:27 UTC.

## How it runs
- `e2e/rerun.sh <section> <tag> [ids]` (ST_WORKPLACE, ST_SOLO=1), at most 4 lanes; `e2e/queue.sh` runs lanes one after another. Checker = `e2e/engine.ts` + `rules*.ts`.
- After posting: `run70_snapshot.py x.json --compare snap-70-start.json`, `tms_prefix_sweep.py --run 70`, page refresh, commit.
- Sales Tax Collected lists only PAID invoices, by the day they were PAID.
