# Technician Production / Sales By Technician — PROJECT STATE (canonical live document)

- **29 Dec 2026, 15:20 UTC: PRD v45** (switches per shop, 4,000 work order limit, no delete after finished work) and Nikola's reply: `prd-v45-2026-12-29/IMPACT.md`. Nothing written to TMS; waits for the QA lead's yes. Ready on sv13755: 10008651, 10008394, 10008395. Paused: the 7 reopened-line tests.

- **29 Dec 2026, 09:00 UTC, STATE SAVED, handed over:** all 444 tests of run 90 checked live in TMS: the 35 staging tests, 10 developer tests and 9 day-before tests are each in their own folder, none elsewhere; 121 can be run now (55 never run, 66 again). Results in the run: 335 Passed, 103 Untested, 4 Skipped, 2 Failed. Message for the build verification session: `tms-2026-12-29d/MESSAGE-FOR-BUILD-VERIFICATION.md`. Open: Nikola's reply in the thread, the staging date from Chris, SV-15130. The QA lead moved on to PO and Receiving on 29 Dec.

**29 Dec 2026, 08:45 UTC: 13 tests corrected or made ready, 6 moved back to their story folders (`tms-2026-12-29d/`).** Run 90 = 444, no result lost. Ready: 55 never run + 66 run again = 121; 9 day-before; 45 not ready (35 staging, 10 developer). List and message for build verification: `tms-2026-12-29d/`. The labor fee record of 10008596 is on sv13755 (`staging-records-2026-12-29/`).

**28 Dec 2026, evening: Chris's answers 35 to 44 are in TMS.** 3 changed, 6 new (10008647 to 10008652), run 90 = 441 tests, no result lost (`tms-2026-12-28e/result.json`); list to verify and message in `tms-2026-12-28e/`. 10008651 is held until Chris says the long dash (question 39) is on the QA site.

**28 Dec 2026, 20:40 UTC: the full source check (PRD v43, technical plan v11) is in TMS.** 338 tests updated, 68 new (10008579 to 10008646), 2 moved, run 90 = 435 tests, no result lost (`tms-2026-12-28d/result.json`). To verify: `tms-2026-12-28d/Sales-by-Technician-tests-to-verify-2026-12-28.xlsx` (70 again, 49 never run, 45 not yet). 10008402, 10008151 and 10008152 were retired by the build verification session on the QA lead's word. Questions 35 to 44 are on Chris's page; he and Ammar were asked by direct message at 20:25 UTC.

FM feature squad "FM - Sales by tech" (Release Calendar). Epic **SV-12778** "Technician Production Report", 11 stories SV-13754 to SV-13763 and
SV-14146. PO: **Chris Ward**. Built 14 Dec 2026 on the QA lead's order: "Create test cases for the following in TMS now and once you are done
creating them, give me the link."

## 25 Dec 2026, third update: PRD v33 + technical plan v1 WRITTEN TO TMS (QA lead: "Yes, do all of it for Sales by Technician")
- **Written:** 22 tests changed, 21 new (C10008069-C10008089), C10006410 removed (copy: `tms-2026-12-25b/removed-C10006410.json`; restorable). Suite **318** tests, all read back equal to `authoring/FINAL-DRAFTS.json`. Run 90: 289 -> **311** tests (new ones and C10008062, C10008063 assigned to Mudassir), all at the latest version, no result anywhere, nothing lost (`tms-2026-12-25b/`). Folder note 12/25/2026.
- **Not in run 90 (7), as before:** C10006237, C10006263, C10008058, C10008064 (covered by automated tests, Chris Ward answers 14 and 19) and C10006222, C10006320, C10006378 (large amounts of data, kept out earlier). No test is held on a PO question.
- **Questions 21-26** on Chris's page since 25 Dec (`questions-2026-12-25b/`), read back equal; the QA lead had me tell Chris in Slack the same day (from the QA lead's own account, with the saved Slack key).
- **PRD and tech plan differences sheet:** `TECH-PLAN-IMPACT-SHEET-2026-12-25.md`.
- Lifted: the "please don't run yet" list of nine tests given earlier the same day.

## 25 Dec 2026: source check and update WRITTEN TO TMS (QA lead: "Yes, do all three for PO and Receiving and Sales by Technician")
- **Written:** 53 tests changed words, 109 changed pictures, 13 new (C10008052-C10008064), none removed. Suite: 296 tests. Run 90: 278 -> 287 tests (the 9 new ones not on hold, assigned to Mudassir), no result in it. Folder note 12/25/2026. Files: `tms-2026-12-26/`.
- **On hold:** C10008062 (question 16), C10008063 (17), C10008064 (19); C10008058, C10006237 and C10006263 are covered by automated tests (answer 14).
- Questions 15-20 added to Chris's page on 25 Dec 2026.
- Two quick-click tests added the same day (QA lead: "Yes"): C10008065 and C10008066, both in run 90 (289 tests; suite 298). No question 21: PRD S8-R20 settles the double-clicked download and C10006375 tests it.
- `authoring/FINAL-DRAFTS.json` is now the library itself (298 tests); `build.py` refuses to run because it would bring back the 14 Dec wording.
- Sources read again in full: PRD **v29** (was v23), design version of 14 Dec 21:37 UTC (38 boards, `sources/design-7XW1BTKe-2026-12-14b/`), epic and 11 stories, Chris Ward's answers 1-14 (4 corrected, 14 answered 24 Dec).
- Live check: 283 tests in TMS, all as we wrote them, 278 in run 90, no result yet.
- Change list `source-check-2026-12-25/CHANGE-LIST.json` (built by `changes.py`, checked by `gate.py`: readiness 0 hard problems): **53 tests change words, 109 change pictures only, 13 new (4 on hold), none removed**. Every PRD v29 requirement is covered or listed as not testable by hand.
- No tech plan received.

## Sources (Rule 31)
- **Runs and milestone, 14 Dec 2026** (QA lead: update the runs, a NEW milestone named after the features, FM suites to Mudassir): milestone 10000001 "WO/Schedule Update | FM - Sales by Technician | FM - Price/Category (Dec 2026)" holds runs 89 (WO/Schedule, Bilal, 230 tests), 90 (Sales By Technician, Mudassir, 267 tests) and 91 (Price/Category Fixed Rules, new, Mudassir, 28 tests; the 6 held and the HOLD case left out). Every test at its latest case version, 0 results, tests in 90 and 91 assigned to Mudassir (TMS cases have no assignee field). Script `founder-mode/price-category/tms-2026-12-14/runs_and_milestone.py`, result `runs-result-2026-12-14.json`. Assign body is {"case_ids": [...], "assigned_to": n}; a section moves with POST /sections/{id}/move {"parent_id": n}.
| Source | Version / date | Where |
|---|---|---|
| PRD, Confluence 1042710552 "Technician Production Report" (Chris Ward) | **v21**, 13 Dec 2026 ("Story 11 Jira key"); re-checked v21 on 14 Dec just before the TMS write (Rule 59) | `sources/CONFLUENCE-1042710552-read-2026-12-14.md` |
| Design canvas https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf | read 14 Dec 2026, every board and all 60 pictures | `sources/design-7XW1BTKe/`, `design-drive-2026-12-14/`, `DESIGN-COVERAGE-2026-12-14.md` |
| Epic, stories and 7 related tickets | read 14 Dec 2026 | `sources/jira-*.md`, `sources/JIRA-SWEEP-2026-12-14.json`, `TICKET-LEDGER.json` (sweep exit 0, 19/19) |
| Production (Rule 146, look only) | 14 Dec 2026: Reports menu, Technician Efficiency Completed tab, A/R Aging Detail Customer panel; work order list | pictures in the session scratchpad only (names on screen), published to the question page |
| ShopView repository (labels only, Rule 147) | HEAD 9bacf397 | LineDialog.vue, LabourTypes.vue, useWorkOrderFinishAction.ts, PermissionGrid.vue |
| Tech plan | Confluence 1102970919 v1, 25 Dec 2026, read in full | `sources/TECH-PLAN-1102970919-read-2026-12-25.md` |

## Intake answers (QA lead, 14 Dec 2026)
- Exact quotes and References from Design: **No** — Expected Result ends with a blank line and the AUTOMATION line; pictures attached; refs hold ticket and PRD codes.
- PO questions: **claude.ai question page** https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci — 13 questions for Chris Ward; **private until the QA lead shares it**.

## Suite
- 287 cases: S1 9 · S2 19 · S3 19 · S4 28 · S5 32 · S6 26 · S7 27 · S8 23 · S9 9 · S10 7 · S11 19 · What must not change 11 · Design 58.
- Gates: build.py problems 0 (PRD items 272: 258 covered, 14 not testable by hand with reasons); readiness check hard problems 0; text inventory
  1,204 texts, 0 unclassified; visual inventory 60/60 pictures attached; divergence register 36 rows (open only on question 1 until the page is shared).
- Rule 147 pass done: special rows in the CSV exports added (S8-23, D-50); read-only report, so no-op save / way back do not apply.

## TMS write (14 Dec 2026)
- Folder **10000216** "Sales By Technician (12/14/2026)" under Founder Mode 20434 (Rule 148), Rule 140 note (12/14/2026):
  https://tms.shopview.com/projects/1/library?section=10000216
- Subfolders: S1 10000217, S2 10000218, S3 10000219, S4 10000220, S5 10000221, S6 10000222, S7 10000223, S8 10000224, S9 10000225,
  S10 10000226, S11 10000227, What must not change 10000228, Design 10000229.
- 287 cases C10006197 to C10006483, each read back equal (`tms-2026-12-14/ops-write-2026-12-14.jsonl`); 60 pictures. Key → id: `tms-2026-12-14/state.json`.
- Run **90** "Sales By Technician - Execution": 267 cases (all except 20 held). https://tms.shopview.com/runs/90
- Held on PO questions (12): D-90..D-97 C10006476..C10006483 (Q1-Q8), S9-08 C10006387 (Q9), S4-15 C10006258 (Q11), S3-13 C10006237 and
  S4-20 C10006263 (Q13: how an invoiced work order is reopened while its invoice stays valid).
- Other HOLD (8): release-day screenshot cases INV-02..INV-06 C10006416..C10006420; S2-17 C10006222 and S8-22 C10006378 (need very large data
  sets); S6-17 C10006320 (a one-second timing a person cannot judge by eye).
- Rule 142: before-snapshot of 20434 (3,833 cases, 80 runs, 8,728 results) `tms-2026-12-14/snapshot-before-20434.json.gz`; after-snapshot (4,120 cases, 81 runs, 8,743 results) `tms-2026-12-14/snapshot-after-20434.json.gz`; compare `tms-2026-12-14/compare-2026-12-14.txt`: results lost 0, run items lost 0, cases lost 0; added = our 287 cases and run 90's 267 items. The 37 lines the compare flags are all one other activity: 12 Bill To cases (C10005358, C10005363, C10005364, C10005366, C10005370, C10005405, C10005406, C10005408, C10005409, C10005423, C10005426, C10005522) retested Failed → Passed in run 62 "Bill To - Execution" and their case versions raised, at 09:00:31–09:01:00 and 09:08:58 UTC, by the same TMS account in the app. Our op log (09:01:47–09:03:59 UTC) holds only create_section 14, create_case 287, verify 287, upload_case_image 60, create_run 1, and touches none of those cases or run 62. Nothing to restore.

## TMS update (14 Dec 2026, named set, QA lead's "Case fixes: Named set")
- 7 cases updated in place, each read back equal (`tms-2026-12-14/ops-update-2026-12-14.jsonl`, script `tms-2026-12-14/update_tms_tp.py`):
  INV-02..INV-06 C10006416..C10006420 now name **staging on both sides** (Rule 149: "before" on staging before the feature is deployed
  to staging, "after" on staging once it is deployed); D-90 C10006476 pictures corrected to the wrench pictures; D-95 C10006481 now says the
  no-fill chip shows only when no record matches.
- None of the 7 is in run 90, so no run item had to be moved to a new version.
- Rule 142: before `tms-2026-12-14/snapshot-before-upd-10000216.json` (287 cases, run 90 267 items, 0 results), after
  `tms-2026-12-14/snapshot-after-upd-10000216.json` (same counts); compare: results lost 0, run items changed 0; the only differences are
  the 7 cases above (version 1 → 2, updated by our account at 11:03 UTC, all in the op log). Nothing to restore.
- 🔴 Rule 149 timing: the "before" pictures for INV-02..INV-06 must be taken on staging BEFORE this feature reaches staging. Flagged to the QA lead.

## Outstanding
- Share the question page with Chris Ward; then register rows become QUESTION-SENT.
- Tech plan not received.
- INV-02..INV-06: someone must take the staging "before" pictures before the feature is deployed to staging (Rule 149).

**14 Dec 2026 — QA lead decisions:** Rule 128 ticket footers (test-case and run links at the bottom of the epic's tickets) are SKIPPED for this suite, by his acceptance of my recommendation. Vlad has already been told about the changes (QA lead, 14 Dec 2026). Staging before-pictures (Rule 149): nothing is waited on from him; the cases tell the tester to take the "before" screenshot on staging before the feature is deployed there.

**14 Dec 2026 (afternoon) — PRD v23 named set DONE (QA lead: "1. Yes 2. Yes 3. ...staging...").**
- Updated in TMS (top to bottom): D-02 C10006427 and D-32 C10006459 (chip look follows every report's chips, Q6), D-93 C10006479 (Q4: "All
  technicians" + grey count, no Clear selection), D-94 C10006480 (Q5), D-95 C10006481 (Q6: compared with Sales By Customer's chip), D-97
  C10006483 (Q8: bold name, no figures), S4-15 C10006258 (Q11: Line A $260.00, Line B $100.00; S4-R15/S4-R17/S4-E9), S9-08 C10006387 (Q9).
- Deleted (soft, restorable): D-90 C10006476, D-91 C10006477, D-92 C10006478, D-96 C10006482 (Chris ruled for the PRD; in no run).
- Run 90: 6 released cases added and assigned to Mudassir (user 6); D-02 and D-32 re-pinned; 273 entries, 0 results, nothing lost
  (tms-2026-12-14/v23-result-2026-12-14.json; Rule 142 compare tms-2026-12-14/compare-v23-2026-12-14.txt).
- S6-23 (Q10) and the S5-R7 note (Q12) needed no change.
- **Rule 151 (new, QA lead):** folder 10000232 "To be Run On Staging" created under 10000216; S3-13 C10006237 and S4-20 C10006263 moved
  there (still held, not in run 90). New case for S4-E8 to be written there once its record exists.
- Staging records: none exist (9 locations, ~9,100 invoices read) and the server refuses every route to make them (reopen, second invoice,
  line after invoicing) — `staging-records-2026-12-14/FINDINGS.md`. Recommendation to the QA lead: a developer sets one staging work order
  into each state; then the three cases get the real numbers, are verified and join run 90.
- PRD v23 + the four stories updated with it read in full; ticket_sweep rc 0 (19 tickets, PRD 23 handled).

**14 Dec 2026 (evening) — INV-02..INV-06 moved to staging with their "before" pictures (QA lead: "1. Yes").**
- Rewritten top to bottom around the pictures taken on staging today before the feature reached it (`staging-before-2026-12-14/BEFORE-STATE.md`):
  12 pictures uploaded (attachments 9095–9106) and attached; INV-02..INV-06 C10006416–C10006420 each read back equal, moved to
  10000232 "To be Run On Staging", added to run 90 and assigned to Mudassir (user 6). Script `tms-2026-12-14/update_stg_inv.py`.
- Rule 142: before `snapshot-before-stg-10000216.json` (283 cases, run 90 273 items, 0 results), after `snapshot-after-stg-10000216.json`;
  compare `compare-stg-2026-12-14.txt`: 0 results added or lost; the only changes are the 5 cases above (v2 → v3, our account, moved) and
  run 90 273 → 278 items. Nothing to restore.
- Two-invoice question (QA lead, 14 Dec): the idea comes from PRD v23 S3-R11 / S4-R20 / S4-E8 (Chris Ward), a safety net for records the
  app cannot make today (Chris's Q13 answer). His route (delete the payment) was tried on staging: the work order goes back to Invoiced,
  not Approved; only reversing the invoice too (which deletes it) gives Complete → reopen a line → Approved. Proof
  `staging-records-2026-12-14/probe3*-out.json`, `ui2/`. Facts in `build/APP-ACTIONS-PLAYBOOK.md`.

**15 Dec 2026 — question 14 added for Chris (QA lead: make the two-invoice cases a question for Chris, with his PRD quotes, what the app can and
cannot do, and whether he really wants them tested this way).** Double-checked first: PRD v23 S4-R20 itself says "(today's app does not
reopen an invoiced work order; this covers records already in that state)"; Chris's question 13 note says don't write click steps, mark both
cases as needing an existing record and skip them if none exists; staging probes (`staging-records-2026-12-14/FINDINGS.md`, probe3*,
ui1/ui2) confirm no route and no existing record. The developer-record idea was ours (Rule 151), not Chris's.
- Question page https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci version 3 (1797319917-9d44): question 14 (seed/q14.json, read back equal),
  options (a) a developer sets one staging work order per state [suggested], (b) safety net only, skip where none exists, (c) remove the
  rules, (d) other; two staging pictures labelled as staging, not design (the page now shows a picture's own label).
- Waiting on it: S3-13 C10006237, S4-20 C10006263 (both in 10000232, not in run 90) and the S4-E8 case (not written). No TMS change made.
  Their AUTOMATION line still says "waiting on the PO (question 13)": to be corrected to question 14 when the answer is acted on (TMS write
  needs the QA lead's go-ahead).

## 25 Dec 2026 (second pass): change list for PRD v33 + technical plan v1, written the same day, see the top
- `source-check-2026-12-25b/changes.py` -> `CHANGE-LIST.json`: 22 changed, 21 new (S4 to S11, D-102..D-104), 1 removed (S11-15, C10006410). `gate.py` merges and checks (readiness exit 0; 5 known word-match notices on example values). After the write: 318 tests.
- `PRD-VALIDATION-ANSWER-LEDGER.md` (Rule 156). `source-check-2026-12-25b/QUESTIONS-21-25-DRAFT.md`: PRD vs plan differences for Chris, not on his page yet.
- `authoring/tp_lib.py` now reads PRD v33 (230 rules, 11 messages; the link-location message is MSG-9). Live tests matched FINAL-DRAFTS.json before the list was made; last editor of all 298 is us.
- After the write: add the C-ids, the "PRD and tech plan differences" Google Sheet (Skill 23), currency note, picture upload.

## 25 Dec 2026 (third pass): Chris answered 21-26; PRD v35, technical plan v2 - WRITTEN TO TMS
- Answers `po-answers-2026-12-25/`. Diffs `sources/prd-diff-v33-to-v35-2026-12-25.txt`, `sources/tech-plan-diff-v1-to-v2-2026-12-25.txt`. Design unchanged.
- `source-check-2026-12-25c/changes.py` -> `CHANGE-LIST.json`: 8 changed (S4-07, S4-16, S4-20, S4-23, S4-29, S5-30, S9-09 get a 30-second wait; S6-32 rewritten), 9 new (S4-33, S5-47, S6-35, S6-36, S7-28, S7-29, S8-28, S11-24, S11-25), none removed. `gate.py`: readiness exit 0; timing check PASS. Written 25 Dec 2026 with the QA lead's yes (`tms-2026-12-25c/`): run 90 is 320 tests, all untested, assigned to user 6 (S4-20 stays out: automated tests only); suite 327, live = FINAL-DRAFTS (0 different). New: C10008090 to C10008098. Before/after photo: 0 results lost, only our 8 tests changed.
- Not testable on new data, need an old staging record (Rule 151): a clock entry of 24 hours or more closed before the mark existed (S4-E2), and a work order or invoice saved without a prefix (S6-R9a). The saved staging sign-in has expired (25 Dec).
- Not makeable on screen: a clock record with no location or another organization's (S4-R8).
- The QA lead asked to "create the test run" on 25 Dec: run 90 is that run (made 14 Dec); no second one was made. Its description still says PRD v21 and 20 held cases: out of date.
- Differences sheet updated the same day.

## 25 Dec 2026 (fourth pass): the two rules that needed old records - 6 NEW TESTS WRITTEN TO TMS
- Run 90 description corrected with the QA lead's yes (PRD v35, none on hold, the 7 tests not in it); only the description changed.
- Staging searched read-only (v26.52.3, 12 locations, clock entries Jan 2025 to Dec 2026, all invoices). Three entries of 24 hours or more without the "Forgotten" mark and never edited, all Admin Shopview at Staging Heavy Duty - 9919: S2-15119 "Diagnose - Engine" 54.43 h (18-20 Sep 2026, line Authorized, only record on the line), S2-33016 line "1" 94.79 h (10-14 Sep 2026), S2-33043 (17-18 Sep; not used, its line has other forgotten entries). Seen on My Timesheets (last quarter).
- Corrects the third pass: a number without a prefix does NOT need an old record. A location with an empty "Shop Id" gives them (staging: S-48008, S-44466 at BT-S8-22 Coast; do not touch those Bill To records).
- Drafts `source-check-2026-12-25d/CHANGE-LIST.json`: S4-34, S11-26 (folder To be Run On Staging), S6-37, S6-38, S8-29, S8-30. Readiness and timing checks pass. Run 90 would go 320 -> 326, suite 327 -> 333.
- Written 25 Dec 2026 with the QA lead's yes (`tms-2026-12-25d/`): S4-34 C10008099, S11-26 C10008100 (both in "To be Run On Staging"), S6-37 C10008101, S6-38 C10008102, S8-29 C10008103, S8-30 C10008104. Run 90 is 326 tests, 0 results, assigned to user 6; suite 333; library `authoring/FINAL-DRAFTS.json` = 333.
- **PRD is at version 37 and the tech plan at version 3 (both 25 Dec 15:50 UTC, saved in `sources/`).** Both say it is a wording pass with no change in behaviour. All differences read (57 PRD sentences) and the 54 tests on the reworded rules compared: no test is wrong. One clearer sentence has no test yet: S7-R7 now says only labor, parts and Subtotal columns are pinned at the right, so Billed Labor Rate never is.

## 26 Dec 2026: source check after Chris Ward's message about v26.52.3-c7d8395 - DONE
- PRD v37, plan v3, design, tickets and question page unchanged. What is new comes from his Slack message (the version merges Nikola Mitrovic's rebuild).
- `source-check-2026-12-27/`: `SOURCE-CHECK.md` (every point against the tests), `CHANGE-LIST.json` (9 new: S4-35, S4-36, S6-39 to S6-42, S9-11, S9-12, S11-27; S6-42 and S9-11 for staging), `QUESTIONS-27-30-DRAFT.md`. Readiness exit 0.
- QA lead's yes 26 Dec 2026. Written: S6-39 C10008146, S6-40 C10008147, S6-41 C10008148, S6-42 C10008149, S9-11 C10008150, S9-12 C10008151, S11-27 C10008152, S4-35 C10008153, S4-36 C10008154; run 90 now 338, all nine assigned to user 6; C10006198 and C10006351 got one set-up line (switch on for the new organization), run on their latest version; folder note 12/26/2026; photographs compared, nothing lost (`tms-2026-12-26-switch/`).
- Questions 27-30 on Chris's page, read back equal (`questions-2026-12-26/`); Chris told by Slack direct message the same day on the QA lead's order. C10006205 waits for 27, C10006320 for 29 (both stay in the run).
- `authoring/FINAL-DRAFTS.json` is behind the live wording (the build verification session changed set-ups on 25 and 26 Dec): base any update of an existing test on the live text.

## 26 Dec 2026, evening: Chris answered 28-30 (27 open); PRD v38, plan v4 - DRAFTS READY, WAITING FOR THE QA LEAD'S YES
- Answers `po-answers-2026-12-26/`, check and drafts `source-check-2026-12-26b/` (3 changed, 6 new, 3 of the new held until Chris says the build has the change). `authoring/tp_lib.py` reads PRD v38.
- The hourly check trig_01NwuUJz974nHUmkTpdiBpqA stays until question 27 is answered; watch also for Chris saying the two build changes are on QA.
- **27 Dec 2026:** QA site is now v26.52.3-5a5b6fa. Read in the code: it contains both changes Chris asked to hold for (Expand all above 10,000 lines; deleted lead technician), commit 1b9dd1c4ea7. Chris has not said so yet. QA lead said yes to the staging record and its test (`source-check-2026-12-26b/S4-40-STAGING-DRAFT.md`); waits for a new staging sign-in. The three wording corrections: wait, the build verification session may be doing them; compare with `wording-watch-2026-12-27/live-start.json`, change nothing without his yes.
- **27 Dec 2026 (write):** QA lead: "Yes, correct the three tests and add the six new ones". Done (`tms-2026-12-27/result.json`): C10006320, C10008149, C10008150 corrected; new C10008155 to C10008160 (S4-37, S4-38, S4-39, S6-43, S6-44, S6-45). Run 90 has 344 tests, 309 results before and after. PRD is v40, plan v8 (copies in `sources/`). Chris answered 32 and 33 and changed 29: the 10-second limits are checked on staging only, so S6-43 is in "To be Run On Staging" and S6-44 has no time limit. S4-38 and S4-39 are not held: plan v8 says the lead technician change is on the branch, and the QA site runs that version. Only question 27 is open. Next: `source-check-2026-12-27b/PROPOSALS-NEXT.md`.
- **27 Dec 2026 (second write):** four new tests in TMS and run 90 (348 tests, 309 results kept): C10008161 (S11-28), C10008162 (S5-48, waits for the app change), C10008163 (S5-49, waits for the app change), C10008164 (S6-46, staging). C10008084 was already corrected by the other session at 06:14 UTC and matches PRD v40: not touched. Left: S4-40 (needs a staging sign-in), question 27.
- **27 Dec 2026 (staging records for S4-E5b):** made before the feature reached staging: S2-54998/54999 (Ana + deleted Dan), S2-55000/55001 (deleted Dan only). Found: on staging today a delete also removes the person from the line's technician list, so S4-E5b cannot be met for a shared line. Question 34 and tests S4-40, S4-41 drafted, wait for the QA lead's yes: `staging-records-2026-12-27/S4-E5b-DRAFTS-AND-QUESTION-34.md`. Next free key S4-42.
- **27 Dec 2026 (third write):** QA lead: "Yes, add question 34 and the two staging tests and send a short dm to chris". Done: question 34 on Chris's page; C10008165 (S4-40) and C10008166 (S4-41) in "To be Run On Staging", run 90 (350 tests, no result lost), before and after pictures attached, HOLD for question 34; message to Chris sent with the QA lead's key (`questions-2026-12-27b/message-to-chris.txt`). The four work orders got a VIN on 27 Dec, so Complete opens one window only. When 34 is answered: (a) S4-40 becomes Ana 2.00 / $200.00 and no "Deleted technician" share; (b) nothing changes; (c) S4-40 as in (a), S4-41 under Unassigned; then HOLD comes off (ask before the TMS write). C10006320 passed 27 Dec 06:49 UTC.
- **27 Dec 2026, 15:34 UTC:** Chris answered 34: (a), PRD v41 corrects S4-E5b, plan v9. QA site v26.52.3-bf6f0e9 has his Technician filter change and the fix for SV-15044 (long labor rate list). Proposals, not in TMS: `source-check-2026-12-27e/PROPOSALS.md`. Only question 27 is open. The records for S4-42/S4-43 must be made before the feature reaches staging.
- **27 Dec 2026, 15:50 UTC (fourth write):** QA lead: "Yes, do all of it for Sales by Technician". Updated C10008165 (Ana gets the whole shared line) and C10008166 (HOLD off). New: C10008167 (S4-42) and C10008168 (S4-43), lines finished before the release, staging records S2-55003 and S2-55004 (read only); C10008169 (S5-50), one labor rate of a long list (SV-15044). Run 90: 353 tests, no result lost. C10008079, C10008162, C10008163 were passed by the other session at 15:45 UTC, before this write: not edited, their HOLD line is still in the text. Staging v26.52.3-1bf66b8 did not have the feature. Next free keys S4-44, S5-51. Only question 27 is open.

- **28 Dec 2026:** PRD v42 and tech plan v10 read and compared (copies in `sources/`): only design links and "after a server error, the app's standard error toast shows too" when a technician's lines fail to load. No test changes: C10008149, C10008150 and C10008160 switch the internet off, which is not a server error, and a tester cannot cause a server error by hand. The PRD Review page got new open items on 28 Dec: questions 13 and 14, wording points T12 to T16. When answered: 13 may touch C10008155, C10008156, C10008165, C10008167; 14 needs a My Timesheets test; T14, T16 check C10008157 and the Unassigned/Deleted technician tests.

- **28 Dec 2026, 14:29 UTC:** Chris answered question 27 (no switch at all, Nikola removes it; every shop has the report from release day) and PRD Review 13 (deleted technician keeps a reopened line's share until a manager takes them off) and 14 (own message at the limit). Answers `po-answers-2026-12-28/`, change list `source-check-2026-12-28/CHANGE-LIST.md`, waits for the QA lead's yes. New defect SV-15130 read. Open: T12 to T16 on the PRD Review page. Next free keys S4-44, S5-51.

- **28 Dec 2026 (after the QA lead's "Yes, do all of it for Sales by Technician"):** ten untested tests corrected (nine lost "switched on for that shop", 10006205 now waits for the version without the switch). New: C10008394 and C10008395 (SV-15130, marked READY - EXPECT FAIL (SV-15130): take the marker and its note off when the ticket is fixed), C10008396 (My Timesheets cannot load Completed and Invoiced Hours, staging folder). Run 90: 356 tests, all 342 results unchanged (photographs in `tms-2026-12-28/`). Staging is v26.52.4-8ce4030 and does not have the feature (main script searched, QA site as control). Next free keys S4-46, S5-51, S11-30.

- **28 Dec 2026, 15:40 UTC:** PRD v43 read against v42 (`sources/prd-diff-v42-to-v43-2026-12-28.txt`); T12 to T16 answered (`po-answers-2026-12-28/`). No open PO question. No existing test wrong. Ten new tests proposed (CHANGE-LIST section 4), wait for the QA lead's yes. The library still reads the v42 copy: make the v43 markdown copy when writing them.

- **28 Dec 2026 (sixth write):** QA lead: "Yes, do all of it for Sales by Technician". Staging record S2-69830 made before the feature reached staging (`staging-records-2026-12-28/`: technician only on the line through a Schedule shift, line completed, technician deleted; do not touch). New C10008397 to C10008406 (S4-46 to S4-52, S5-51, S5-52, S8-31), run 90 now 366 tests. Library reads PRD v43 (242 codes, 15 messages). Next free keys S4-53, S5-53, S8-32, S11-30.

- **28 Dec 2026, 16:40 UTC:** the QA site sv13755 shows v26.52.3-86f0bef. Its front end has the report route without the on/off switch check (Nikola's commits of 28 Dec on SV-13755-technician-production-hardening, PR 5336). The change for reopened lines (S4-E5c) is not in that branch yet; SV-15130 still Open. So 10006205 can be run and 10008151/10008152 can be retired (ask first); 10008397 to 10008402 stay on HOLD.
- **28 Dec 2026, 16:42 UTC (seventh write):** QA lead: "Yes, do all of it for Sales by Technician". 10008151 and 10008152 retired (soft delete; copies `tms-2026-12-28c/retired-copy-*.json`, their Passed results stay in run 90). New 10008407 (S11-30, new shop sees the My Timesheets card). 10006205 set to AUTOMATION: READY. Run 90: 367 entries, 342 results before and after (snap-before/after).

- **28 Dec 2026 (full source verification, QA lead's order; NOTHING WRITTEN TO TMS YET):** all 372 live tests read against PRD v43, plan v11, the design, 13 tickets and all PO answers by seven readers, drafted by four, reviewed by two independent ones. List: `source-check-2026-12-28d/Sales-by-Technician-change-list-2026-12-28.xlsx` (from `MERGED.json`, made by `merge.py` + `fixes.py`): 78 tests to run again, 85 with clearer words, 176 with one line added, 68 new, 2 moved, none removed; 10 questions for Chris Ward (35 to 44, `questions-2026-12-28/`). Write script ready: `tms-2026-12-28d/write_tp.py` (dry run clean). Staging "before" pictures of 16 other reports: `staging-before-2026-12-28/`.
- **28 Dec 2026, evening:** requirements version 44 (Chris, 20:39 UTC) compared: `prd-v44-2026-12-28/VERDICT.md`. Drafted, NOT IN TMS, waiting for the QA lead: 10008651 changed (both fixed prices), new INV-31 (Edit Line and print) and INV-32 (Schedule) for staging, "before" pictures in `staging-records-2026-12-28b/` (taken look-only on v26.52.4-8ce4030).
- **29 Dec 2026, 01:35 UTC:** the QA site sv13755 shows v26.52.3-6efa9de (was 86f0bef). The number is the develop commit the site is built on, not the feature's own commit; read the feature from branch SV-13755-technician-production-hardening (last commit 758473feac2, 28 Dec 18:53 UTC; `git fetch` in /home/user/shopview works). New there since 28 Dec 15:48: three speed commits (Completed tab, exports, line pages), no new message on screen; Technician filter order Unassigned, Deleted technician, A to Z = S5-R8. NOT in the branch: reopened lines (S4-E5c), SV-15130, long dash without a labor rate. The holds stay.

- **29 Dec 2026, 05:50 UTC (currency check, read-only, QA lead's order; last full check 28 Dec):** nothing newer than what the tests were compared with: requirements v44, tech plan v11, both pages (44 questions and the PRD Review all answered), design 1798386128-dd01 (110 files, same hashes as 28 Dec 18:11), branch 758473feac2, no new message from Chris, SV-15130 Open. SV-15044 is QA Complete; SV-15155 (Technician Utilization) read, no test for us. All 242 rule codes are in a test, in an automated-only test or in NOT_TESTABLE. Live: 446 tests; run 90 has 441 entries (335 Passed, 100 Untested, 2 Failed = SV-15130, 4 Skipped). Not in the run: 4 automated-only and 10008171 to 10008173 (made by the build verification side). NOT current: only 10008651 (written before v44) and INV-31/INV-32 are missing (`prd-v44-2026-12-28/`), and run 90's description (says v35). 70 tests that changed in content on 28 Dec still carry the Passed of the older text; 52 READY tests have no result yet. No TMS write.

- **29 Dec 2026 (write, QA lead: "Yes, do all of it for Technician Production"):** 10008651 changed (both fixed prices), new 10008665 (INV-31) and 10008666 (INV-32) in "To be Run On Staging"; run 90 now 443 entries, its description rewritten for v44; folder note 12/29/2026; photographs compared, 349 results unchanged. Every requirement of v44 is now in TMS. For build verification: `tms-2026-12-29/` (Excel and message): 54 never run, 70 to run again, 48 not yet (39 staging, 7 reopened lines, 1 long dash, 1 record). `compare_versions.py` compared the text each result was given on with today's text: 70 changed in content; the others only have clearer words or one line in the preconditions. Next free keys INV-33, S6-48.
- **29 Dec 2026 (staging tests looked over; developer thread):** "To be Run On Staging" holds exactly 39 tests, all in run 90, none run yet; their 80 pictures open. Staging (v26.52.4-487fd3d) does not have the report yet and the code is not in develop. Looked on staging (nothing changed): S2-54998, S2-54999, S2-55000, S2-55001 are still Approved, S2-55003, S2-55004, S2-69830 still Complete with their dates; S2-15119, S2-33016 and S3-11305 not opened again. Developer asks: `DEVELOPER-ASKS.md`.
- **29 Dec 2026, 08:00 UTC (folders):** QA lead: "for those test cases which need to wait till midnight move them to the separate folder and any test case on which we are waiting for nikla move it to on hold". Two new folders under 10000216: 10000266 "Prepare the day before - needs a wait past midnight" (9: 10008609, 10008623, 10008625, 10008627, 10008629, 10006230, 10006458, 10008085, 10008089) and 10000267 "On hold - waiting for the developer" (11: 10008397 to 10008401, 10008592, 10008593, 10008651, 10008596, 10008394, 10008395). Only moves; run 90 still 443 entries, no entry or text changed (`tms-2026-12-29b/`: snap-before, snap-after, moved.json). Two-day tests that already passed and need no new run stayed in their story folders; 10008626 and 10008094 need no wait (times are typed in). New list and message for build verification: `tms-2026-12-29b/` (49 never run, 66 run again, 9 the day before, 11 on hold, 39 staging).
- **29 Dec 2026, 08:00 UTC (staging "before"):** QA lead: "Also prepare everything from staging which requires staging BEFORE snapshot for running those tests on staging." Every staging test that compares before and after already has its pictures (21 reports, the two links, the seeded work orders, the Schedule). Staging moved from v26.52.4-8ce4030 (pictures of 28 Dec) to v26.52.4-487fd3d, so a fresh set was started: scripts ready in `staging-before-2026-12-29/` (`run_all.sh`, four browsers at a time; `shoot6.mjs` adds Parts -> Part Sales, My Timesheets and the Reports menu). STOPPED: every saved staging sign-in is refused (401, Google sign-in asked). Next: new sign-in from the QA lead, run, compare with the old pictures, attach where a figure changed (ask before the write). Found on the way: the pull request changes the code that prices the Part Sales list (DoctrinePartSaleListPricingPreloader), and no test compares that list before and after: propose one new staging test.

- **29 Dec 2026 (readiness check and Part Sales test):** all 444 live tests of run 90 checked for build verification: 121 can be prepared (48 never run, 64 run again, 9 a day before), 54 not ready (11 developer, 40 staging, 2 set-up wording, 1 waits for Bilal's word: 10006378). List and message: `tms-2026-12-29c/`. New staging test INV-33 = 10008667 (Part Sales list prices; QA lead's yes), in 10000232 and run 90 (444); photographs: no other entry changed. Staging "before" retaken, same figures: `staging-before-2026-12-29/BEFORE-STATE.md`. The test site (deployed 01:22 UTC, v26.52.3-6efa9de) has the version without the on/off switch. Proposed wording fixes waiting for a yes: `tms-2026-12-29c/PROPOSED-FIXES.md`. Next free key INV-34.

- **29 Dec 2026, 15:50 UTC (drafts for requirements version 45; NOTHING WRITTEN TO TMS, waits for the QA lead's yes):** list `source-check-2026-12-29-v45/Technician-Production-change-list-2026-12-29.xlsx` (from `edits.py` + `new.py` → `LIST.json`; checked by `gate3.py`: 0 problems, readiness 0 hard problems). 10 removed (10008397 to 10008402, 10008592, 10008593 never run or out of use; 10006271, 10008153 passed, rule S4-E6 gone: soft delete with a copy, results stay). 35 changed (13 setups now use records of already deleted technicians on sv13755; 10006205 and 10008407 now test the switch being off; 10006198 needs the switch on; 10006378 Jan 13 to Dec 28, 2026 = 3,971 work orders; 12 staging tests need the switch on; 3 lose a dead reference; 10008394, 10008395, 10008651 ready). 43 new: 13 switches (new folder "Story 0", keys S0-01 to S0-13, two in staging), 14 limit (S9-13 to S9-23, S8-43 to S8-45), 16 delete (S4-63 to S4-78); all to "On hold - waiting for the developer" until Nikola posts, except the two staging ones. After the write also: one line about the switches in the folder note and in run 90's description. Not testable by hand: My Timesheets having no limit, the pilot step (S0-R5). Limit data on sv13755 is exact; never add data at South Dallas or Fort Worth. Nikola, 29 Dec: both switches stay on for Iron Ridge on the QA site.
