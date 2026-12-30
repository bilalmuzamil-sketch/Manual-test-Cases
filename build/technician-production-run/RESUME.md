> **30 Dec 2026, 08:15 UTC, facts about run 90 (checked live, not taken from the message of the test-writing session):** the folder "On hold - waiting for the developer" is gone; its 47 tests are in Story 0 (new, 11), 1 (2), 4 (19), 8 (3), 9 (11), 11 (1). Texts, versions and results unchanged (44 texts compared line by line). The RUN still shows the old folder name for 44 of them: `final/make_final_csv.py` puts in today's folder (`final/folders.json`). 10008832 and 10008833 stay without a result until question 47 is answered (not answered 30 Dec 08:43 UTC). The 8 switch tests: seven in Story 0 and 10006198 in Story 1; 10008806 (Story 0) runs 31 Dec.

> **29 Dec 2026, 17:21 UTC: THE FINAL ROUND RUNS** (his green signal, 390 tests, list `final/bv.json`; goes on with `final/start.sh --lanes 3`, state `--status`). Defects: genuineness gate, Story Defect under the owning story, assignee = account id in `final/defects.json`, then the link only into Slack thread C0D0689QH8F / 1798555495.431509 with slack_as_him.py.

> **29 Dec 2026 — the final round is prepared, not started: read `final/README.md`. Start only after the QA lead's green signal: `final/start.sh --check`, then `final/start.sh`.**
>
> **The 35 tests that need Staging with the report on it: `staging/README.md`. `staging/start_staging.sh --check` says whether the report is there; the readings before the release are in `staging/before/` (taken 29 Dec). After them all test-site tests run again on Staging: `staging/all/start_all.sh --check`.**

# RESUME — Technician Production, TMS run 90, test site sv13755 (state 27 Dec 2026 02:15 UTC)

> **29 Dec 2026, 07:50 UTC: his NEW order, PAUSED before it began:** run ALL Technician Production tests and make a separate new status page, at the same time as the final Ship To run, with separate workers. This ends the earlier "wait for the build verification". Resume on his word: new sign-in for sv13755 (ended), site v26.52.3-6efa9de; own worktree and one worker for this job; tests read fresh (439 in the run, 76 new since 28 Dec without scripts: 10008579 to 10008652, 10008665, 10008666); 39 wait for Staging; at most 3 lanes beside Ship To. Own marker/round, so the old results stay. Records that must not be touched: SITE-FACTS (29 Dec).

> **29 Dec 2026, 04:10 UTC, PAUSED on the QA lead's word** ("save the state for Technician Production we will come back to that after the Ship To ticket"). Where it stands: 437 tests in the run (retired ones left out): 335 Passed, 2 Failed (SV-15130, Open), 8 waiting (5 for Nikola's change for reopened lines, 3 for the check of the tests against the new version), 37 for Staging, 55 not run (new ones another session added on 29 Dec, 10008579 to 10008652 with 19 of the Staging ones). Site now v26.52.3-6efa9de (results are from bf6f0e9 and 86f0bef).
> **To resume:** wait for his order; read the tests fresh from the library; `e2e/steps.ts` line 52 needs "Click your initials at the top right."; first the ten reworded tests from their new words (Rule 173), then the 55, then the rest. Page tests version 31, tickets version 27; hourly refresh task still on.

> **28 Dec 2026, 20:20 UTC, QA lead: do NOT run run 90 again now** ("SKip runnning the tests for Technician Production because its tests are going to be first Build verified again."). Start only on a new order, and read every test fresh from the library then.
- **Sign-ins:** new ones for the QA site, Staging and QuickBooks given 27 Dec 22:38 UTC, all three alive 22:45 UTC (last about a day). Files in /tmp/qa-cookies; QuickBooks also /tmp/intuit/qb-shipto-1228.json (qbread.mjs takes the newest; the tools in testing-tools/qbo read qb-shipto-live.json: refresh that one first).
- **State 28 Dec 00:10 UTC:** site version v26.52.3-bf6f0e9; 353 tests in the run: 335 Passed, 1 retired, 17 open: Nikola 10006205; 16 Staging (10008165 to 10008168: records S2-54998 to S2-55004 on Staging, do not touch). Everything that can run on the QA site has been run. SV-15044 QA Complete. PRD is version 41. Next: when the report reaches Staging, the 16 Staging tests; when Nikola answers, 10006205. Status page: tests version 11, tickets version 7.
- **State before:** 298 Passed, 27 waiting (report/waiting.json, hold.json), 3 on another day, 9 for Staging. Report with five questions sent 27 Dec morning (W64-W69 in WAITING-ON-QA-LEAD.md; exact words in QUESTIONS-2026-12-27.md). After his yes: approve in case_edit_guard, change the tests, run each from its new text, post, refresh the page.
- **Next by itself:** 27 Dec 08:06 UTC a scheduled message starts 10006388 + 10006424 at TP S3; 28 Dec after 00:00 UTC 10006309 at TP Two Days with TP_TZ=Europe/London (needs a new sign-in).
- **Second look at all results:** `python3 audit90.py`. Snapshot: `python3 run90_snapshot.py out.json --compare snap-90-start.json`.
- **Status page (Rule 167):** https://claude.ai/artifact/TmK1j8fM7MsaWmkDCwwogP (slug d8bd6e80-c3a5-43b4-b408-206c7ceed994, Dashboard type). Refresh: `report/make_status_csv.py` → upload both CSVs as assets → ArtifactData batch datasets/tests + datasets/tickets. Scheduled task trig_01KwnYyxMaLFwh8YstnePE7W (hourly, Mon-Fri 07-22 his time). Tests held on purpose with the plain reason: `report/waiting.json`.
- **Resume the run:** `nohup e2e/sched.sh &` (reads /tmp/claude-0/tp/queue: name|location|ids|extra env), judge what is left (`looks.py`; a list of all: the script in this file's history, todo), write judged.json, `python3 post_run90.py`. Sign-in cookie ends ~11:20 UTC 27 Dec.
- **Data that lives across days:** prep files for 10006388, 10006424 (work of 26 Dec at TP S3; run after 08:00 UTC 27 Dec with TP_NOW=0: 05-prep again with `TP_PREP=<id>:0`, copy to made/), 10006309 (TP Two Days, run on 28 Dec).
- **Questions F1-F12 are in FINDINGS.md** (nothing posted for those tests, hold.json). No defect filed so far.

# RESUME: Technician Production, TMS run 90, on https://sv13755.qa.shopview.com
Way 1 (TMS evidence run). Order of the QA lead 27 Dec 03:19 (his time), "Continue unattended" 27 Dec. Tests stay assigned to Mudassir (user 6).
Defects: genuineness gate, then Story Defect under the owning story, Chris Ward mentioned, link posted in the DM thread to Chris (slack_as_him.py).
Step in flight: reading the tests, first look at the report on the site.
Resume: `python3 show.py <section>` for the tests; runner specs in e2e (see below).
Snapshot before any result: snap-90-start.json (338 tests, 2 with a result).
## How it runs (27 Dec, 23:15 UTC)
- `e2e/data.ts` makes a test's own data from its preconditions, `steps.ts` follows the steps, `engine.ts` + `rules.ts` check each expected line, `special.ts` = tests with their own set-up, `users.ts` = other users in their own browser.
- Start lanes: `cd e2e; TP_LOC="TP S4" ./lanes.sh s4 1 id,id,…` (at most 5 lanes at once, the site gets slow); state: `/tmp/claude-0/tp.status`, `python3 summary.py 'tp-s4' -l`.
- Post: `python3 post_run90.py --dry`, then without `--dry`. Ledger `results/posted.json`. Held tests with the reason: `hold.json`. Findings: `FINDINGS.md`.
- Two-day tests: data of 26 Dec is made at "TP Two Days" (London time); after 00:00 UTC finish and run them (`tests/05-prep.spec.ts`, /tmp/claude-0/tp/prep-*.json); 10006309 needs 28 Dec.
