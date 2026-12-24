# RESUME — Ship To, TMS run 70 (overwritten every step; Rule 150)

**State 24 Dec 2026, 13:00 UTC — testing is ON, unattended (he is travelling; "continue unattended", "Make sure no defect is created without running through the Genuinness pass").** TMS Evidence Run, General scope, no PRD comparison.
- Story Defects are filed WHATEVER the story's status (23 Dec 21:20 UTC, Rule 112.9), and ALSO when the rule is not built yet (24 Dec, Rule 112.10) and need NO per-ticket ask here: genuine_gate.py must pass, Assignee Dipesh, QA Assignee the QA lead, bare link as a bullet in Slack C0CMD090CSH thread 1798040807.304989, test Failed with the ticket, prefix sweep, `run70/DEFECTS-FILED.md`, `report/ship-to-tickets.csv`.
- Status page https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V refreshed every hour (scheduled task trig_01DCvxPupkNzPaGufmfvjcUy at :58): make_status_csv.py → upload both CSVs as assets → ArtifactData batch on datasets/tests + datasets/tickets. Page HTML = db files/index.html.
- Order: main → AccountingHub / Public API / browser-only / QuickBooks → customer portal → Design (portal is on loan, so design is being finished now).

## Left (24 Dec 13:00 UTC, build v26.52.2-9d4c7d0)
- All 11 Ship To defects are QA Complete. Jira comments only through `jira_comment_as_him.py` (L0946, L0947).
- Rule 171 corrections: all applied and run twice (`new-qa-audit-2026-12-24.md`); fresh results posted with checked pictures.
- **Waiting (6):** QA lead W30: also the words of 10006555 step 4 (stays Passed); 10005678 (Blocked, ticket refused by genuine_gate), 10005708 (retire?), 10005777 (`hand/10005777.json` ready; two words "PDF" to correct, then post) · Chris q57 (10005833), q58 (10007910, 10007911; script ready), q59 (10007811 stays Passed until he answers).
- 16 release-day tests + 3 address-suggestion tests wait for Staging. Sign-in for sv13430 ends 24 Dec 15:27 UTC; the QuickBooks sign-in has ended (4 credit-memo tests were not run on v26.52.2; they are Passed on v26.52.0).
- Dipesh has put the tax back on "ZZAUTOTEST Spare Location" (seen 24 Dec 13:45 UTC); GST is the company default again. 10005906 cannot run again without him.
- A posted TMS result cannot be edited or deleted: post a corrected one.

## How it runs
- `e2e/rerun.sh <section> <tag> [ids]` (ST_WORKPLACE, ST_SOLO=1), at most 4 lanes; `e2e/queue.sh` runs lanes one after another. Checker = `e2e/engine.ts` + `rules*.ts`.
- After posting: `run70_snapshot.py x.json --compare snap-70-start.json`, `tms_prefix_sweep.py --run 70`, page refresh, commit.
- Sales Tax Collected lists only PAID invoices, by the day they were PAID.
