# Bill To — PROJECT STATE

- **PO:** Chris Ward. **Epic:** SV-12289 (19 stories SV-12303..SV-12321). **TestRail:** section 132467 (suite 1, Founder Mode).
- **PRD:** Confluence 1003585538, v0.5 (pending approval from Mat and Amani, 6 Nov; last modified 7 Nov). **Design:** https://claude.ai/artifact/2prSHgwt2tWCz96QD2DWkd (8 pages).
- **Tech plan:** not available yet (QA lead, 9 Nov); update the cases when it comes.

## 9 Nov 2026 — intake
- PRD, all 20 tickets and the design package (8 boards, 124 screenshots) saved. `INTAKE-2026-11-09.md`.

## 9 Nov 2026 — round 1 case library (case worker; no TestRail/Jira/Slack/Google writes, no commit)
- 271 cases in `authoring/` (S1–S19, API, DATA, REL, INV; "Design — how it looks" empty until the design round). `python3 authoring/build.py` → 0 PROBLEM lines; tester-readiness 0 hard. 235 runnable on a build (Rule 69 marker), 36 held: 6 on PO questions 1–3 (`PO-QUESTIONS-DRAFT.md`, not sent), 6 on the SV-11665 release, 4 on the portal app release, 9 production around the release, 11 a tester cannot set up (`NO-MANUAL-PROPOSAL.md`).
- PRD codes 176/178 covered (S15-N1, S18-R2 not testable, reasons in `REPORT.md`); stories identical to PRD v0.5; epic's "AccountingHub change" superseded by the PRD (latest wins).
- `TICKET-LEDGER.json` / `TICKET-SWEEP.json` (prd_version_handled "0.5"): `ticket_sweep.py` 0 unhandled (the tool now reads decimal versions). Setup file for Claude sessions: `BILL-TO-SETUP-FILE.md`. Proposed subsections: `sections.json` (ids null).

## 9 Nov 2026 — round 2 (design cases and references; no TestRail/Jira/Slack/Google writes, no commit)
- 345 cases: + 70 design cases D-01..D-70 (`authoring/make_cases_design.py` from `design-2026-11-09/DESIGN-CASE-PLAN.md`; changes listed in `authoring/design_changes.json`) and 4 new held PRD cases (S3-32, S7-24, S7-25, S14-13). 135 PRD cases carry References from Design. build.py 0 PROBLEM; readiness 0 hard.
- 59 held: 29 on PO questions 1–15 (`PO-QUESTIONS-DRAFT.md`: ours 1–3, the design's 4–15; design question 13 dropped as settled), 6 SV-11665, 4 portal release, 9 production, 11 cannot be set up. `create.py` (dry run) now attaches 412 pictures (113 files).

## 10 Nov 2026 — written to TestRail (QA lead: "Go ahead")
- Sources re-checked before the writes (Rule 59): PRD page last modified 7 Nov (v0.5); no ticket under the epic or its stories updated since 9 Nov.
- The 11 cases a tester cannot set up are NOT in TestRail (QA lead: "If a tester can not set it up then they should not be in testrail."); kept in the library only (`create.py` NO_MANUAL).
- 24 subsections under 132467 (ids in `sections.json`, 133491-133514). 334 cases added, every one read back equal (`applied/create-log.jsonl`, `applied/C<id>-after.json`, `testrail-id-map.csv`); 409 pictures attached and read back. Live count in the 24 subsections: 334.
- Run **558 "Bill To - Execution"** (https://shopview.testrail.io/index.php?/runs/view/558): 286 tests, all assigned to Mudassir, description "Owner: Mudassir.", no milestone. 48 held out of the run: `applied/HELD-CASES-2026-11-10.md` (31 on PO questions, 6 SV-11665, 4 portal release, 9 production around the release).
- Question sheet for Chris Ward built (QA lead: "Yes please"): https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (15 questions); the QA lead shares it. Listed in `build/PO-QUESTIONS-OPEN.md`.
- When an answer arrives: apply it to the held cases named in the open list, release them into run 558 (union only), delete the losing design-version case.
- 10 Nov 2026, QA lead: question sheet shared with Chris Ward ("Done"). Rule 128 ticket footers: "Skip again" (not added to SV-12303..SV-12321). TestRail API key: "Never delete it" (do not remind him to revoke it again).
- 10 Nov 2026, QA lead: cases waiting on Chris's answers get their own folder, design cases stay in "Design — how it looks". Folder
  "Waiting on Chris Ward's answers" 133626: 16 cases moved (read back). Held on PO questions = 29 (16 + 13 design), not 31 as first
  reported (miscount, corrected).

## 14 Nov 2026 — Story 8 named set WRITTEN (QA lead: "Named set only (Recommended)"; S8-09 "Delete it (Recommended)")
- Rule 59 re-check: Confluence 1003585538 last modified about 22:30 UTC 13 Nov (before our 04:49 UTC read); design still 1794608112-d8a1.
- 32 live cases rewritten (update_story8.py --keys, locked on the live text; 0 edited outside; read-back 32/32). New page 4 pictures attached.
  The old page 4 pictures could not be deleted (TestRail: attached to a closed run; 92 refusals logged), so 28 cases now name them and say to
  ignore them (bt_lib OLD_PICTURES_LEFT, D-68 precedent); written, read-back 28/28.
- 8 new cases: S8-16..S8-20 C1145300-C1145304, D-82..D-84 C1145305-C1145307; run 558 315 -> 323, union only, assigned to Mudassir.
- S8-09 C1062367 deleted (copy applied/C1062367-S8-09-before-delete.json); removed from the library and map; run 558 now 322 tests.
- Folder 132467 note "Test cases are current as of 11/14/2026 ...". NOT written: the other 332 cases keep their earlier From line date.
- Test links: story8-2026-11-14/TESTS-TO-RUN-2026-11-14.md.

## 1 Dec 2026 — Bill To moved to TMS, brought to PRD v21 and written (QA lead: "All of it (Recommended)", "New run, assign to me (Recommended)")
- **Home is now TMS** (Rule 142): folder 10000025 "Bill To" (25 folders incl. new "Design — how it looks" 10000165), **353 live cases**. TestRail
  section 132467 is no longer worked.
- Sources: PRD Confluence 1003585538 **v21** (30 Nov), tech plan rev 4 (27 Nov), design 1796113750-b233, epic + 19 stories + 10 verification
  tasks (`sources/`, `currency-2026-12-01/`). Vladimir Tomovic's 231 cases (27 Nov, PRD v18) reviewed: 6 kept, 224 corrected, 1 retired
  (10000703, soft delete), 123 new (44 behaviour + 80 design, of which 38 held on PO questions or the release). `tms-2026-12-01/REVIEW-*.json`,
  `FINAL-DRAFTS.json`, `REVIEW-SUMMARY-2026-12-01.md`.
- Gates before writing: readiness 0 hard problems, Rule 141 0 failing (45 cases reworded, `merge-scripts/fix_rule141.py`), all 115
  "does not / never" results read, sample of 4 read (`FINAL-GATES.txt`). Edit lock: nothing edited since the morning export.
- Rule 142: snapshot before (231 cases, 20 runs, 4,062 run items, 0 results) and after: all 231 changes and 123 creations are ours (user 4),
  0 run items changed (runs keep their pinned versions), 0 results anywhere; the only run items removed are the 20 untested items of the
  retired case 10000703. Write: 229 updated + 1 trial, 123 created, 1 deleted, 1 move (10000881), 0 read-back mismatches
  (`ops-write-2026-12-01.jsonl`, `write-result-2026-12-01.json`).
- **Run 62 "Bill To - Execution"** (milestone 10000000, assigned to Bilal, 353 items, all current case versions). **Run 36 closed** (0 results).
  Folder note: "Test cases are current as of 12/01/2026 ...".
- Doc for Vladimir (what was wrong, what changed, based on what, plus what we adopted from him):
  https://docs.google.com/document/d/130SV_HSoyhKXYFpqrsMAwxz5dA9h48nfq1If8swYTJQ/edit (source `tms-2026-12-01/VLADIMIR-DOC-2026-12-01.html`).
- Adopted permanently (Rule 117, 17th amendment): per-case record names and exact permissions in the sign-in line.
- Ticket sweep 1 Dec 16:30 UTC: 30 tickets, 0 unhandled; the only change after our read is Chris Ward reassigning 29 tickets to Nikola
  Milosevic (no content change). PRD handled version 21.
- Waiting on Chris Ward: sheet questions 1-7, 9, 10, 12, 13, 19, 21-27 (`build/PO-QUESTIONS-OPEN.md`).

## 2 Dec 2026 — Chris Ward answered every question; PRD v22 (QA lead: "Named set + new cases (Recommended)")
- Answers: `po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md`; PRD v22 (Confluence 1003585538, 2 Dec 13:46 UTC, "v22: Bilal QA answers") saved,
  diff `sources/PRD-DIFF-v21-to-v22-2026-12-02.txt`. Q10 and Q12 are on the sheet only.
- Named set of 111 cases re-read: 75 confirmed, 32 updated (14 held cases released, 10005347's internal "Q1 reason" replaced by the message words),
  4 removed (design-version cases whose design lost: 10005420, 10005421, 10005424, 10005433), 13 new (10005472-10005484).
  NEW-D2-06 held on a new question 28 (S7-R5b "otherwise the prompt reads as today" vs tech plan Phase 4), not yet on the sheet (QA lead to decide).
- Written to TMS: 0 mismatches, edit lock clean. Run 62: 13 added, 32 items moved to latest versions (no results anywhere), 4 removed -> 362 items.
  Rule 142 compare: every case change ours, 0 results before and after; the removed cases' items also left nightly run 63 (untested).
- Bill To now: 362 live cases. Held: release-day items, Internal Work Orders (Story 15), Public API, the recorded-run case, and NEW-D2-06.
- Question 28 added to the Bill To sheet (row 28, teal; QA lead "Add question 28 (Recommended)"); NEW-D2-06 held on it.
- 2 Dec 2026, later: Chris answered question 28 ("Please drop this test") and published PRD v23 (lock toasts show their action button and "Close";
  without the permissions "Close" only, as built) and v24 (S7-R5b and N3 removed: no Edit Work Order screen). QA lead: "Named set (Recommended)".
  20 toast cases updated, 10005421 restored and rewritten (design version won after all), 10005327 and 10005477 removed. 0 mismatches; run 62 kept
  in step (restored case added, 20 items moved to latest, 2 removed). No open Bill To question remains. Bill To: 361 live cases.

## 7 Dec 2026: currency check and named set (QA lead: "Named set (Recommended)")
Sources: PRD v24 unchanged; SV-13232 and SV-13498 updated 2 Dec (read in full); design now 1796330709-a76b (2 Dec: long Bill To names,
current Bill To's A to Z place, M7 picture, province/postal code row); tech plan copy still rev 4 (SV-13498 records D22 decided 2 Dec, no
prep PR; the PowerTools copy needs a login). Details: `currency-2026-12-07/CURRENCY-CHECK-2026-12-07.md`.
Written (`currency-2026-12-07/apply_2026_12_07.py`, ops log, write-result, before/after run snapshots: 0 results anywhere, only our edits):
- New: 10005521 (D21: a deposit from the old payer stays unused when invoiced again), 10005522-10005525 ("Design:" locked long name tooltip,
  highlighted current Bill To, legacy and modern province/postal code format).
- Pictures added (and "Last checked 12/7/2026"): 10005473, 10005474, 10005313, 10000792, 10005478, 10005479.
- Run 62 "Bill To - Execution": 366 entries (5 added, 6 moved to the latest version). Live folder: 366 cases.
- 7 Dec 2026 (QA lead): a newer Bill To tech plan copy is "Not needed"; rev 4 stays our copy.

## 8 Dec 2026: Nikola Milosevic's 5 questions answered by Chris Ward in Slack, PRD v26 (QA lead: "Named set (Recommended)")
- Thread recorded in `slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md` (read-only). PRD v26 (7 Dec 20:35Z) writes in D8 (first three
  names A to Z, then "and N more") and M7 ("Reverse the payment that applied it before reversing." + "Open Payments"); the internal-payer
  refusal, no Credit Hold warning and the Change link are Slack-only (Change link already S1-R2).
- Written (`slack-2026-12-08/apply_slack.py`): 10000792, 10005480 rewritten (new M7; old design picture labelled out of date);
  new 10005909 (deposit stays when its payment is deleted), 10005910 (D8 with four dependents), 10005911 and 10005912 (internal-payer
  refusal; HOLD until Internal Work Orders ships, like Story 15), 10005913 and 10005914 (Credit Hold shows no warning). Vladimir's 25
  cases unchanged. Live folder: 372. Run 62: 370 (4 added, 2 moved to the latest version).
- Question sheet: questions 29 (D8 name order for 2-3 customers) and 30 (which Bill To uses block making a customer internal) added
  8 Dec in pink, rows 31-32 (QA lead: "Add both (Recommended)").

## 8 Dec 2026 (afternoon): sheet answers 29, 30 and PRD v27 (QA lead: "Named set + 4 fixes (Recommended)")
- Written (`answers-2026-12-08/bill-to/apply.py`; snapshots: 0 results; only our edits): 10000795, 10001739 (D8 A to Z), 10005911,
  10005912 (message I1, S15-R6; still HOLD with Story 15) rewritten; new 10005922 (D8 three customers A to Z) and two internal-payer cases
  (open part sale refused; invoiced work order allowed; HOLD with Story 15). 375 cases. Run 62: 371.
- Questions 29 and 30 answered and acted on; nothing open on the Bill To sheet.

## 9 Dec 2026: run 62 checked against the library (QA lead: "check if in TMS the run for Bill to have all the test cases from the Bill to library")
- Library (folder 10000025, whole subtree) 375 cases; run 62 had 371; nothing in the run outside the library.
- Missing: 10005911, 10005912, 10005923, 10005924 (Story 15 internal-payer cases, HOLD until Internal Work Orders ships). The 8 Dec
  scripts left HOLD cases out of the run, unlike every earlier Bill To pass (21 HOLD cases, 7 of them Story 15, were already in run 62).
- Fixed: the 4 added (run62-fix-2026-12-09/; snapshots before/after: 0 results anywhere, only run 62's total changed). Run 62 = 375 = library.
- 9 Dec 2026 (QA lead: held cases held on another feature go in "Held on {Feature Name - Release}"): new folder 10000190 "Held on
  Internal Work Orders - 26.50.0" (Internal Work Orders ships in 26.50.0 on 10 Dec, #release-comms-26-50-0); 11 cases moved: 10000826-831,
  10005911, 10005912, 10005923, 10005924 and Vladimir's 10005187 (QA lead: "Yes, move it"). Snapshots: 0 results; only the moves.
  TMS limit: run entries show the folder of the saved case version, and a move makes no new version (re-adding and refreshing did not help),
  so run 62 shows these 11 under the old folder until each case's next real edit (their hold line is being rechecked in the full pass).
- 9 Dec 2026: QA lead "Full pass (Recommended)" Bill To source verification (V1: we update the cases). Inputs in verify-2026-12-09/; four
  read-only workers (A customer side, B invoicing side, C design cases + gates, D tech plan rev 4 vs PRD v27). Every change goes into run 62.

## 9 Dec 2026: full source verification pass done (PRD v27, tech plan rev 4, design 1796737277-68ef, 30 tickets)
- Reading coverage: PRD v27 in full; tech plan rev 4 in full (identical to the uploaded file); all 30 tickets in full
  (`sources/JIRA-SV-12289-tickets-2026-12-09.md`); design re-driven, 8 boards, text and visual inventories, zero unclassified
  (`verify-2026-12-09/DESIGN-GATES.md`). Every one of the 375 live cases got a verdict (`verify-2026-12-09/VERDICTS-A..D.json`).
- Written (record: `verify-2026-12-09/WRITE-RECORD-2026-12-09.md`; snapshots: 0 results, only our edits): 29 rewritten, 11 new
  (10005937-10005947; 10005947 HOLD on question 31); the 10 Internal Work Orders cases released into folder 10000049 (QA lead
  "Release now"); 10005187 left held (QA lead "No, leave it"); 10005351 removed as a duplicate of 10005332 (QA lead "Remove").
- Run 62: 385 = library. Folder 10000025 currency note: 12/09/2026.
- Questions 31-35 added to the Bill To sheet (rows 34-38, tan; QA lead "Add all 5"); in `build/PO-QUESTIONS-OPEN.md`.
  Held: 10005947 on 31; 10000869 (already held) on 33.
- PRD and tech plan differences sheet (Rule 144, skill 23): https://docs.google.com/spreadsheets/d/1HC8SYjbSGHTqBeLKRlhmIhRFfmFEJh26nbuZgTwrfiE
  (50 findings; High 8, Medium 17, Low 25).
- Rule 129: `ticket_sweep.py` 0 unhandled (SV-12314 and SV-13498 re-read; prd_version_handled 27).
- Rule 130: `DESIGN-DIVERGENCE-REGISTER.json` up to date: BT-D01..D13 closed; BT-N1..N7 added; N2 and N3 SENT as questions 34 and 35;
  unsent 0.

## 9 Dec 2026 (evening): questions 31-35 answered by Chris Ward, PRD v28 (QA lead: "Named set of 3 (Recommended)")
- 31 (a), 32 (a), 33 (a), 34 (c), 35 (a); PRD v28 published the same day (6 changed lines, all from the answers). Record:
  `answers-2026-12-09/CHRIS-ANSWERS-31-35-2026-12-09.md`; all 385 live cases scanned (`scan-v28-q34.json`).
- 10005947 released; 10005419 rewritten to the app's tooltip (under the field, no arrow); 10000869 dropped from this release:
  out of run 62, in new folder 10000191 "Not in this release - Public API invoice create switched off" (a delete was tried first and
  undone: it dropped an assignee from 4 closed runs; see the answers record). TMS lesson: deleting a case removes its entries from
  EVERY run, closed ones too, so read the before-snapshot for assigned entries before any delete.
- Run 62: 384 = library minus the dropped folder. Sheets updated (differences sheet TP-20, TP-39, TP-41, totals, summary).
- Nothing is open on the Bill To question sheet. Chris will correct SV-13229 ("after Country"); the ticket sweep flags it when it changes.

## 15 Dec 2026: currency check and PRD v35 named set (QA lead: "Named set as you suggested but first see if the other session has already updated the test cases")
- Last done 9 Dec (PRD v27/v28). Now: PRD v35 (15 Dec 16:04Z), design 1796917338-dc76 (10 Dec, one caption on page 4, no case impact), tech plan rev 4 (QA lead 7 Dec: newer copy not needed), 19 stories QA Complete, 11 new defect stories (all QA Complete or Obsolete).
- Coverage: 198/200 PRD v35 codes named in cases (S3-N3 and S15-N1 justified, as before); SV-12304 covered (11/11 codes, 21 cases). Report: currency-2026-12-15/REPORT-2026-12-15.md.
- The test-execution lane had kept the cases current to PRD v34 (facts only, Rule 118). Not current to v35: S16-E1 (automatic refund emails only the shop).
- TMS writes (Rule 142 snapshots before/after of folder 10000040): 10006520 and 10006521 v4 → v5, only the S16-E1 quote and "From" version (v34 → v35) and one "because" clause (run 62 entries keep their pinned versions: both have results); new case 10006526 "An online deposit refunded after the Bill To changed emails only the shop" (card-authentication route, because the test site's checkout offers Card and Apple Pay only), added to run 62; folder 10000025 currency note re-stamped 12/15/2026.
- TICKET-LEDGER (41 rows) and TICKET-SWEEP (PRD 35) updated; ticket_sweep.py exit 0.
- Later 15 Dec: 10006520 was Passed by the test-execution lane (run 62, version 4), so per the QA lead it was reverted to version 4 exactly (now v6) and the v35 change went into new case 10006527 (BT-S16-15, card reader, run 62). 10006526 run on sv12289 (v26.50.2-ab9ad31): steps 1-12 work; rewritten to 13 one-action steps with the labels "Create Deposit", "3D Secure 2 Test Page", "COMPLETE" and the G3 message quoted from the PRD. Scripts: currency-2026-12-15/revert_and_split_10006520.py, relabel_10006526.py.
- Staging before/after check (QA lead 15 Dec): the 16 before/after cases in "Staging - run after the release" all hold before values written down on staging on 9 Dec (build v26.48.3), before the release reached staging; the before files they name (3 send-window pictures, 1 invoice CSV) are on branch claude/build-verification-setup-aieu36, build/bill-to-bv/staging-before, and are not attached to cases 10005354, 10000860, 10005193.
- Later 15 Dec (QA lead: no change to a case another session passed or edited in the last 5 days; the change goes in a new case): 5-day audit of 60 cases changed by this session; only 10006520/10006521 affected. 10006521 reverted to v4 content (v6), change moved to new case 10006528 (BT-S16-16, run 62). Not yet checked against a build: 10006518, 10006519, 10006521, 10006522, 10006527, 10006528 (+10006526 step 13).
- 15 Dec (QA lead: "Attach to the 3"): before files (staging 9 Dec, from branch claude/build-verification-setup-aieu36 build/bill-to-bv/staging-before, commit 10c66c008) added at the end of the Preconditions of C10005354 (3 email-window pictures, v7), C10000860 (invoice CSV as a table, v9), C10005193 (same CSV, v5); nothing else changed; run 62 entries (no results) repointed. Rule 142 compare: results added 0. Files and script: staging-before-files-2026-12-15/.
- Naming: this squad is "Bill To", not "FM - Bill To" (QA lead 15 Dec); its TMS folder sits under Founder Mode (September 2026).

## 18 Dec 2026: SV-14445 (discount warning + Bill To save) — why it was missed, Rule 147 amendment, 5 new cases
- Analysis: `SV-14445-MISS-ANALYSIS-2026-12-18.md`. QA lead: "Record all, PERMANENT (Recommended)", "Named set, both suites (Recommended)",
  state check "Requirements only (Recommended)", live build "No, case creation only (Recommended)".
- New (folder 10000032 unless noted, run 62 395 -> 400, union only, each read back equal): C10006545 (SV-14445 itself, AUTOMATION READY -
  EXPECT FAIL), C10006546 Create Invoice right after a Bill To change, C10006547 Add Deposit right after a change (folder 10000030),
  C10006548 Credit Hold payer then Create Invoice, C10006549 double-click Create Invoice. `PATH-MAP.md`, `TECH-PLAN-RISK-MAP.json` (27 lines
  mapped); `timing_coverage_check.py` PASS. SV-14445 footer added (Rule 128), read back.
- PRD moved to **v37** (17 Dec; v36 S8-R5 Remit Payment To box, v37 S1-R2 "Change" under the name; Bilal questions 46/47 from staging testing).
  Diff `sources/PRD-DIFF-v35-to-v37-2026-12-18.txt`. 15 cases cite those rules (S1-R2: 10001726, 10000904, 10000626, 10005361, 10005363,
  10005369; S8-R5: 10000753, 10000755, 10000762, 10000763, 10000766, 10000926, 10005388, 10005390, 10005397) — not changed; put to the QA lead.
