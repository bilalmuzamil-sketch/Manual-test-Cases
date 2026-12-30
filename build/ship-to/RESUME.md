# RESUME — Ship To, TMS run 70 (overwritten every step; Rule 150)


## 30 Dec 2026, 02:05 UTC: REPEAT ON STAGING'S NEWEST VERSION DONE (rounds r32 + r33), nothing open
- Staging was e27884c from about 22:45 UTC and 16c3ca9 from 00:45 UTC (30 Dec), page and server (L1027). r32: the 277 tests of `stg/round-r30..r32/lists.json` again; r33: the tests that 16c3ca9 touches (credits, closed work orders, log, public interface) again on 16c3ca9.
- All 549 tests of run 70 Passed; snapshot compare: no test and no older result lost. No new defect. Open: only SV-15283.
- Quirks: `10005780` took a small answer of another request (now `/api/v1/` only); QuickBooks tax code names appear late (10005762 pictured again); `qb_read_all.sh` skipped a credit whose number stood by chance in an old file (now also the file's time).
- **The YES for the release holds for v26.52.5-16c3ca9.** If Staging gets another version before the release: compare the two versions, `next_round.py 33 34 <version>`, run only what it touches.

## 29 Dec 2026, 15:54 UTC: FINAL RUN r30 FINISHED (green signal 12:03 UTC)
- **549 of 549 Passed today on Staging** (4 more items are retired), nothing failed, every item has a new result, none lost (`run70_snapshot.py --compare`). 70 tests have two results of today: repeated after a new Staging version, or posted again with a better picture.
- Versions: v26.52.5-c02580c until 13:42 UTC, -5537b2e (SV-15114) from 13:43, -c960de8 (accounting command-line tools, no Ship To) from about 15:14; each result names its own.
- After SV-15114 the 81 tests it can touch ran again; after c960de8 the four AccountingHub tests. SV-15114: 34 checks passed on its site and on Staging, Ready for Production.
- **Left:** 10005583, 10005584, 10005822, 10005884 expect the question SV-15114 took away; 14 tests drafted by the build verification session, to be run when they are in run 70. Fixed values list on 30 Dec (IN-FLIGHT 24). **SV-15283** (rare list fault, Open, parent SV-13632; `run70/tickets/list-leaves-out-address/`, made at will with one console line: `e2e/tests/185-list-short-console.spec.ts`). Two tabs (W100): QA lead 29 Dec, A = leave it as it is, no question to Chris, no ticket.
- **The YES for the release is for v26.52.5-c960de8.** Not on Staging yet at 16:10 UTC: 197 changed files on develop (invoices, work orders, QuickBooks; none of Ship To itself). If they come to Staging before the release: repeat the invoice, print, credit, QuickBooks and AccountingHub tests.
- Settings read back (`e2e/tests/184-settings-after-run.spec.ts`, `101-qb-us-map` MODE=read): Internal Work Orders on, Require Review off, modern layout, Las Goku matches empty and its own tax HST.
- Page: https://claude.ai/artifact/PFhmkCPxh5ZbeaNkSKCvAc (upload needs shared_live "org"). Traps: L1022.

## 29 Dec 2026, 08:10 UTC: FINAL RUN PREPARED (round r30), testing PAUSED until the QA lead's green signal
**His words (07:47 UTC):** "Keep the testing paused and wait for my green signal but be ready to do it at fastest speed without missing or skipping anything". Order (07:35): run ALL Ship To tests again, new page "Ship To, final tests before release", at the same time as all Technician Production tests, each with its own workers.
**Start (after the signal only):** `bash build/ship-to/stg/start_round.sh r30 4` (`--check` = only the checks: sign-ins, QuickBooks, 549 of 549 tests in the plan). It saves the state of run 70, brings the run to the newest wording, then runs a.sh, qb.sh, b.sh, post_round_r30.sh, save_round_r30.sh. 3 lanes when Technician Production runs beside it (`xargs -P`: SIGUSR2 = one lane fewer).
**Who does what, minute by minute:** `stg/RUN-SHEET-R30.md`.
**Watch:** `stg/round-r30/tick.sh`; pictures `eye.py`, design `run70/judge_design_r30.py`, QuickBooks `qb_fill_r30.py`, release day `release_day_r30.py`; by hand `r30_pairs.py`/`r30_hand.py` (ST_ROUND=r30); sections 13 and 20 by hand (`ST_SITE=staging ST_ROUND=r30 python3 post_run70.py 13`). Never post by hand what the poster posts (L1017).
**Page:** https://claude.ai/artifact/PFhmkCPxh5ZbeaNkSKCvAc (slug b43696f0-658f-46a2-9ffa-d1b5e0ec7659); refresh: `report/final/refresh.sh`, upload both CSVs, update datasets/tests + datasets/tickets with if_version. Documents: `report/final/docs`.
**New in this round:** the four new tests 10008661 to 10008664 have scripts (`e2e/rules42.ts`), reworded tests are in line with the scripts (`gaps.sh`), `stg/make_round.py` makes the files of a new round from the last one, `stg/plan_check.py` proves that no test is missing.
**Sign-ins:** sent 07:47 UTC, last about a day; QuickBooks is kept open (`testing-tools/qbo/alive.sh`).
**Before this:** second run 545 of 545 Passed (page Bk8f1iJd…, shared with the company: uploads need shared_live "org").

## 28 Dec 2026, 23:59 UTC: SECOND FULL RUN on Staging v26.52.4-8ce4030 FINISHED (his order 28 Dec 19:57)
- 545 tests in the run (4 more are taken out): 542 Passed tonight, nothing failed. 3 ran and match but have no result of tonight, they wait for his answer: 10005698 + 10006539 (W90), 10007902 (W91; ready: `cd run70; ST_SITE=staging ST_ROUND=r29 python3 post_run70.py 13 --only 10007902`). Their older results stay Passed.
- 29 tests carry the same Passed result twice (24 design, 5 from the moved ledger), 4 were posted again with better pictures. No result was lost (snapshot compared).
- Settings read back: modern invoice layout, Internal Work Orders on, spare location has HST again, Las Goku put back.
- Page https://claude.ai/artifact/Bk8f1iJdVUrwEAFgQUAMmB; method and traps: L1017.

## 28 Dec 2026, 04:50 UTC: repeat run on Staging v26.52.3-b750e6c before the release of 29 Dec (his question: ready to ship tomorrow?)
- Main list (365): 350 as on 26 Dec; the other 15 run again: site slow under 6 lanes, credits of 26 Dec used up, special methods (ST_OLDWAY, spare location, second organization signed in again with tests/11 without PHASE).
- 05:40 UTC: main 365 + solo 10 complete, nothing new. SV-15020 on Staging (v26.52.3-3745d95): 10005732 Passed (123301), 10005730 waits for W79. QuickBooks sign-in 05:07, Canada read, US being read.
- **FINISHED 28 Dec 08:15 UTC.** Run 70: 521 Passed, 4 Skipped (retired), nothing else. Repeat run on v26.52.3-3745d95 complete: main 365 + solo 10, design 75, late tests 21, address suggestions, portal, eight before/after checks, QuickBooks records of both companies, and the tax report before/after for 10005767 (+12 California), 10005768 (+12 No Tax Agency), 10007835 (+5 California), 10007902 (+12 California, needs ST_USRATE="California Dept rate"). Las Goku settings, "Internal Work Orders" and the invoice layout put back.
- 16 tickets have a Staging comment (L1000) and are Ready for Production (his yes, 28 Dec 07:15 UTC); all stories Ready for Production. Hourly page refresh deleted (trig_01MCN87AceRn4uh6SCwyT9pZ).
- Open: Wed 30 Dec, the list of ~105 tests with fixed values (IN-FLIGHT row 24).

## 26 Dec 2026, 22:20 UTC: PAUSED for Technician Production (QA lead: "Ok save the state. We. An come back but in the meantime we need to start running the test cases for the Technician production")

**Where Ship To stands:** Staging run 70: 519 of 521 Passed; 2 Failed (10005730, 10005732) wait for the fix of SV-15020 (QA Complete, commit 6583bf618, branch SV-15020-keep-ship-to-phone-together, NOT merged; Staging v26.52.3-752692a at 22:12 UTC without it). Regression check Production against Staging: done, no regression (`regression/RESULTS.md`; words of every screen `regression/words/*.tgz`). Ordinary bug SV-15043 filed.
**What goes on by itself:** hourly task trig_012xRHxRpCNJcN6Yeaufvzv4 (`bash build/ship-to/stg/fix_15020_on_staging.sh`), weekday page refresh trig_01MCN87AceRn4uh6SCwyT9pZ, reminder trig_016MCc1PYH1Jbj4q4CTUGxEd (30 Dec, fixed values in about 105 tests).
**To resume:** when the script says ON STAGING: yes → IN-FLIGHT row 23 (run the two tests: `cd build/ship-to/e2e; SECT=<section> ST_LITERAL=1 ./run.sh staging fix1 tests/run.spec.ts -g @c10005730`, the same for 10005732; post, sweep, snapshot, page, delete the two hourly tasks). After the release of 29 Dec → row 24.
**Nothing is half-done:** Production settings put back (Require Review on), Las Goku tax and matches put back, no test open for editing.

## 26 Dec 2026, 17:32 UTC: SV-15020 retested on https://sv15020.qa.shopview.com, all 6 checks pass (IN-FLIGHT row 28); comment 84916 posted, QA Complete + label; hourly ticket check ended (his stop condition); on Staging the 2 tests stay Failed until the fix is merged there

## 26 Dec 2026, 16:50 UTC: the four "developer" tests done without a developer (rules30.ts ST_OLDWAY=1, tests/117-120); all 4 posted; 10005594 reworded with his yes (edit_5594.py), run again from its new text, result 122960. Open: only SV-15020 (10005730, 10005732)

## 26 Dec 2026, 16:00 UTC — NEWEST: nine wordings changed (edit_nine_1226.py), 8 run again and posted; 10005790 too (his yes to 'Work orders → View', posted 26 Dec): all nine done

- 16:20 UTC: fixed values in about 105 other tests: sorted AFTER the release (his answer); reminder Wed 30 Dec 09:10 his time; no edit before his yes.

## 26 Dec 2026, 15:45 UTC: Staging pass nearly closed
- 506 of 521 Passed on Staging, 2 Failed (10005730, 10005732 → SV-15020, Code Review 15:21 UTC). Reply to Stefan posted: SV-13430 comment 84915 (`run70/reply_stefan.py fix 84915` rewrites it).
- Wait for his yes (W57): `run70/edit_nine_1226.py --apply`, remove the ids from `run70/hold.json` and `staging-waiting.json`, then post: 10005812/860/867/898 from the prop runs, 10007841/42/43/46 with `release_day_staging.py`, 10005790 by hand (pictures shipto/rd/after/10005790-*.png; give the role "ST-S-10005790 Role" the permission 'View and Manage AP/AR Data' first and open it once as that user).
- When all is posted: delete the hourly task trig_01MCN87AceRn4uh6SCwyT9pZ. Status page data: `report/make_staging_csv.py`, two assets, ArtifactData versions tests 7, tickets 3.

## 26 Dec 12:03 UTC (newest)
- His answers: (1) the new tests are the 18 of section 10000265 "Stefan's check list" (10008127-10008144, all in run 70): run them with `ST_NEW18=1 SECT=93` (rules26.ts, cases/93.json); running as st-g93a..d. 10008127/28/30 (US, 0% tax) must run again: my reader had dropped the tax, fixed. 10008139 step 9 shows "Error creating/updating customer", the test wants words about the missing address, the PRD (Story 1 Error Handling) only "the app's standard error toast": repeat, then ask him about the test's words. (2) "Accept": 86 tests changed (edits-1226/, edit_newline_1226.py), `stg/nl_again.sh` repeats them after the solo lane, then post. (3) other feature later; audit of the Passed results done, nothing wrong (L0979).
- 153 posted. QuickBooks: Canada read (all 7), US records made and all sent; next: `company.mjs "QA 2 US"`, `qb_read_all.sh "Las Goku"`, a Staging copy of qb_fill.py, then the report tests 10005767/68, 10007835, 10007902.

## 26 Dec 11:36 UTC (newest) - STAGING RUN + STEFAN'S LIST (release Tue 29 Dec)
- **Stefan Mitrovic, SV-13430 comment 84906 (26 Dec):** Ship To goes out Tuesday 29 Dec, test this weekend, QuickBooks first; his list = `stg/STEFAN-LIST.md` (each point -> our tests / extra checks spec 100).
- Both sign-ins fresh (Staging and QuickBooks, 11:23 UTC). QuickBooks browser kept on port 9333; `testing-tools/qbo/alive.sh`. 12% tax "ST Ship To 12%" added in STAGING Canada.
- **PUT BACK AFTER THE US TESTS (Las Goku):** four matches (`MODE=empty ST_WORKPLACE="Las Goku" ./run.sh staging usmap2 tests/101-qb-us-map.spec.ts`) and the location's own tax, GST for the tests, HST before (`MODE=back ST_WORKPLACE="Las Goku" ./run.sh staging loctax3 tests/102-location-tax.spec.ts`; earlier record /tmp/claude-0/shipto/loc-tax-<id>.json, HST id 0c45fe63-6d8b-4540-9d81-2b4ccad68b8d).
- Lanes: `main` (6), `qbca` (Heavy Duty), `qbus` (Las Goku); then after_main.sh, after_design.sh. Prepared QuickBooks records: stg/qb-prepared-staging.json; read them with qbo/read.mjs.

## 26 Dec 10:52 UTC (newest) - STAGING RUN IS ON
- Site https://app.staging.shopview.com v26.52.3-96e24f7. RUN PLAN in STAGING-READY.md. Step 1 done (8 release-day checks as before; not posted yet). Step 2 running: `lanes_new_tester.sh main` 6 lanes, log /tmp/claude-0/shipto/main-lanes.log, results /tmp/claude-0/out/st-g*, end line "LANES main DONE". To resume after a restart: the same command with the ids that have no result yet.
- Snapshot before: run70/snap-70-staging-start.json. The test site sv13430 no longer answers.
- Sign-in ends about 15:00 UTC. QuickBooks sign-in asked.

## 25 Dec 10:20 UTC
- SV-14859 (comment 84820), SV-14861 (84823), SV-14862 (84821), SV-14863 (84822): retested on v26.52.3-b97a067, all QA Complete + label. 15 of 15 Ship To defects are QA Complete. Posted Passed: 10006555, 10007811, 10007917, 10007918. **10005833 NOT posted (still Failed):** the fix works, but step 4 ("the card looks as it did in step 1") is not literally true right after Escape: the name stays highlighted until a click elsewhere. `hand/10005833.json` is ready; post after his yes to the wording (W38).
- Requirements are version 42 (24 Dec 15:35 UTC, S5-E3: every Create Invoice click while waiting for a connection shows the message again). Built and seen on work order and part sale (`tests/74-offline-every-click.spec.ts`); no test covers it yet.
- **Asked (W38), his yes needed:** (1) 10005833 + 10005873 step 4: "Press Escape, then click an empty place on the page."; (2) 10007827 + 10007898: a second Create Invoice click while still offline, PRD v42 quoted; (3) "If a "New Line" window opens by itself, close it with its X." in the open-work-order step of the 80 tests whose work order has no line (list `run70/new-line-tests.txt`; wording as in 10007807); (4) the "Last checked against build" line of tests re-run on the new version.
- Re-run on the new version: part A (153) done, part B (183) running with 3-4 lanes, `xargs` can be paused with kill -STOP / -CONT. Differences so far were all the script's or the slow site's, none the product's: 10005932 (rule), 10007830 (read the invoice text), 10005597 (long tax list, whole list proved by test 76), 10007817/10006550/10006551/10007910 (site ~20 s per save under load), 10007898/10007911 (missing rule, added). Still to repeat when part B is done: 10007817, 10006551, 10007898, 10007911, 10007903, 10005597 (script), then section 09 tax-delete tests and 10007908/09, whose rules were missing after the 24 Dec rewording (`gaps.sh <sections>` lists steps without a rule: run it after EVERY rewording, Rule 169).

## 25 Dec 09:05 UTC
- New version on sv13430: v26.52.3-b97a067 (head of ShopView/shopview branch SV-13430-ship-to-feature, PR 5170). It holds the fixes of all four open defects (75d94d566, 42b99c6cf, c53169da3), but the tickets are still in Code Review: NOT retested, commented or moved until Ready for QA (Rule 170). Asked the QA lead (W37).
- Running since 09:01 UTC: 336 Passed tests of the areas this version changed (customer card, New/Edit Customer, asset, default Ship To, address window, list, taxes, saved-address edit/delete, new document, print, log/report). `e2e/lanes_new_tester.sh rgA|rgB "$(cat /tmp/claude-0/shipto/reg-A.txt|reg-B.txt)"`, LANES=4; end line "REGRESSION b97a067 ALL DONE" in /tmp/claude-0/shipto.status. Results: /tmp/claude-0/out/st-s*rg*/**/result.json. Nothing is posted unless a result differs.
- Not included: QuickBooks tests (sign-in ended), design (82), portal, public API, browser-only.

## 25 Dec 07:15 UTC
- All four open defects are in Code Review (06:21 UTC); no new build on sv13430 yet (still v26.52.2-9d4c7d0). SV-14862 is held by Nikola Milosevic since 02:10 UTC (he took it himself), the other three by Dipesh.
- SV-14862 retest = 10007811 + `e2e/tests/67-asset-refusal-table.spec.ts` (run both tests in parallel with -g "edit asset" / -g "new asset", ~95 s): BEFORE on v26.52.2-9d4c7d0 = 2 pop-ups in Edit Asset AND New Asset for name clash, other 400, 409, 429, 500 and no connection; 1 for 422. AFTER must be 1 everywhere, 422 still 1 (the window's own message must not be lost). 401 not simulated (it signs the tester out).
- His comment also says Edit Customer still shows two messages on a 429 (existing behaviour, outside this ticket): not ours to file for Ship To; mention only if asked.

## 24 Dec 14:45 UTC (newest)
- Chris's answers 53-59 applied. Filed: SV-14859 (10005833 Failed), SV-14861 (new test 10007917, Failed), SV-14862 (10007811 Failed), SV-14863 (10006555 stays Passed).
- His yes 14:46 UTC done: 10007910, 10007911 reworded and Passed; 10007917 added to run 70, Failed (SV-14861). Same-street test 10007918 added 15:34 UTC, Failed (SV-14861, widened); 10005833 reworded to PRD v41, Failed at steps 1 and 2 (hover too, SV-14859). 16:02 UTC: review of 28 tests done (`run70/edit_review28.py`: 12 reworded, 16 moved to their normal folders, move = POST /cases/{id}/move); 10006555 Failed (SV-14863). 502 counted: 478 Passed, 5 Failed (all with an open Story Defect), 19 wait for Staging. sv13430 uses the Staging sign-in value since 15:32 UTC.
- When a ticket is Ready for QA: specs 58/60 (long name), 62 (rename), 65 (same street), 66 (hover), 10007811, 57 (leave while saving).
- Staging: STAGING-READY.md; sign-ins of 24 Dec 15:01 UTC (sv13430, Staging, QuickBooks) work, last about 12 h; before records all there; no setting to switch off for Ship To (his answer); waits for his word on the deploy.

**State 24 Dec 2026, 13:00 UTC — testing is ON, unattended (he is travelling; "continue unattended", "Make sure no defect is created without running through the Genuinness pass").** TMS Evidence Run, General scope, no PRD comparison.
- Story Defects are filed WHATEVER the story's status (23 Dec 21:20 UTC, Rule 112.9), and ALSO when the rule is not built yet (24 Dec, Rule 112.10) and need NO per-ticket ask here: genuine_gate.py must pass, Assignee Dipesh, QA Assignee the QA lead, bare link as a bullet in Slack C0CMD090CSH thread 1798040807.304989, test Failed with the ticket, prefix sweep, `run70/DEFECTS-FILED.md`, `report/ship-to-tickets.csv`.
- Status page https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V refreshed every hour (scheduled task trig_01DCvxPupkNzPaGufmfvjcUy at :58): make_status_csv.py → upload both CSVs as assets → ArtifactData batch on datasets/tests + datasets/tickets. Page HTML = db files/index.html.
- Order: main → AccountingHub / Public API / browser-only / QuickBooks → customer portal → Design (portal is on loan, so design is being finished now).

## Left (24 Dec 13:00 UTC, build v26.52.2-9d4c7d0)
- All 11 Ship To defects are QA Complete. Jira comments only through `jira_comment_as_him.py` (L0946, L0947).
- Rule 171 corrections: all applied and run twice (`new-qa-audit-2026-12-24.md`); fresh results posted with checked pictures.
- **Waiting (3), all Chris:** q57 (10005833), q58 (10007910, 10007911; script ready). q59: 10007811 stays Passed until he answers. W30 answered A ×4 and done (`edit_w30.py`): 10005678 and 10005777 Passed, 10005708 retired, 10006555 reworded.
- 16 release-day tests + 3 address-suggestion tests wait for Staging. Sign-in for sv13430 ends 24 Dec 15:27 UTC; the QuickBooks sign-in has ended (4 credit-memo tests were not run on v26.52.2; they are Passed on v26.52.0).
- Dipesh has put the tax back on "ZZAUTOTEST Spare Location" (seen 24 Dec 13:45 UTC); GST is the company default again. 10005906 cannot run again without him.
- A posted TMS result cannot be edited or deleted: post a corrected one.

## How it runs
- `e2e/rerun.sh <section> <tag> [ids]` (ST_WORKPLACE, ST_SOLO=1), at most 4 lanes; `e2e/queue.sh` runs lanes one after another. Checker = `e2e/engine.ts` + `rules*.ts`.
- After posting: `run70_snapshot.py x.json --compare snap-70-start.json`, `tms_prefix_sweep.py --run 70`, page refresh, commit.
- Sales Tax Collected lists only PAID invoices, by the day they were PAID.
