# RESUME — Ship To, TMS run 70 (overwritten every step; Rule 150)

**State 24 Dec 2026, 07:45 UTC — testing is ON, unattended (his order 19:18 UTC: "Keep on creating the story defects I will review them on Jira … continue unattended … keep yourself fully unblocked").** TMS Evidence Run, General scope, no PRD comparison.
- Story Defects are filed WHATEVER the story's status (23 Dec 21:20 UTC, Rule 112.9), and ALSO when the rule is not built yet (24 Dec, Rule 112.10) and need NO per-ticket ask here: genuine_gate.py must pass, Assignee Dipesh, QA Assignee the QA lead, bare link as a bullet in Slack C0CMD090CSH thread 1798040807.304989, test Failed with the ticket, prefix sweep, `run70/DEFECTS-FILED.md`, `report/ship-to-tickets.csv`.
- Status page https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V refreshed every hour (scheduled task trig_01DCvxPupkNzPaGufmfvjcUy at :58): make_status_csv.py → upload both CSVs as assets → ArtifactData batch on datasets/tests + datasets/tickets. Page HTML = db files/index.html.
- Order: main → AccountingHub / Public API / browser-only / QuickBooks → customer portal → Design (portal is on loan, so design is being finished now).

## Left (24 Dec 08:00 UTC, build v26.52.2-901dfd2: 470 Passed, 5 Failed, 7 wait for others, 19 for Staging, 0 not run)
- Retest of the 11 defects DONE: 9 QA Complete, SV-14844 + SV-14845 moved to Ready for QA by the developer 24 Dec 09:54 UTC, but the site was still the 06:46 UTC build: wait for the new build, then `/tmp/claude-0/shipto/q6.sh` = rerun 10007895|10007914|10007915 (section 04) and 10007897|10007912 (section 19) when they move to Ready for QA.
- Waiting: Chris q57 (10005833), q58 (10007910, 10007911) · Dipesh: location without a tax (10005708, 10005906) · Snezana/portal (10005777, 10005778). Rows W23–W25 in `build/WAITING-ON-QA-LEAD.md`; a message for Dipesh was drafted for the QA lead 24 Dec 07:33.
- The four reworded tests (10007889, 10007890, 10005760, 10005915) are corrected and pass twice (W23 closed).
- Re-check of 32 passed tests on build v26.52.2: DONE 24 Dec 08:33 UTC, all 32 pass again. Nothing posted.
- 16 release-day tests + 3 address-suggestion tests wait for Staging. Sign-ins end 24 Dec 15:27 UTC.
- A posted TMS result cannot be edited or deleted: post a corrected one.

## How it runs
- `e2e/rerun.sh <section> <tag> [ids]` (ST_WORKPLACE, ST_SOLO=1), at most 4 lanes; `e2e/queue.sh` runs lanes one after another. Checker = `e2e/engine.ts` + `rules*.ts`.
- After posting: `run70_snapshot.py x.json --compare snap-70-start.json`, `tms_prefix_sweep.py --run 70`, page refresh, commit.
- Sales Tax Collected lists only PAID invoices, by the day they were PAID.
