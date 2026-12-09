# Credit terms — PROJECT STATE

## 🟢 CURRENT STATE — 28 Oct 2026 (PRD v5 + engineering plan, named set WRITTEN) — read this first
- Sources: PRD **v5** (26 Oct; `sources/CONFLUENCE-963346440-v5-2026-10-28.md`; v3 -> v5: new S1-R17; S7-R9, S10-R7, S10-E3 extended; two Story 2
  messages), the engineering plan (26 Oct, approved 27 Oct; `sources/tech-plan-Credit-Terms-2026-10-28.md`, read in full, 1,026 lines), and the
  Jira tickets read 28 Oct (`sources/JIRA-SV-11638-tickets-2026-10-28.md`): the 12 stories are unchanged, plus 8 new verification tasks
  SV-11840..SV-11847 and follow-ups SV-11848, SV-11849, all in TICKET-LEDGER.json. Ticket sweep: 0 unhandled; PRD v5 handled.
- QA lead 28 Oct: "Named set"; add the plan-vs-page questions to Chris's sheet.
- **Written 28 Oct:** 9 rewritten (S2-30..S2-34, S2-36 released from question 3, S10-08, S10-12, S10-16); 8 new C847735-C847742 (S2-37, S2-38,
  S7-11, S7-12, S10-17, S10-18, S10-19, S10-20). S1-R17 = no manual case (performance). Live 340 = map 340; readiness 0. Run 551 = 332 (the 8
  still-held cases stay out: questions 4-7 and the design questions 8-11).
- **Sheet:** questions 13-18 added at the bottom (light green, Chris tagged; 18 added after the worker's review: Make Default / Delete after a
  rename, page vs plan). Question 3 is settled by PRD v5. Open: 1, 2, 4-18.
- Tool fix: `authoring/render_outputs.py` rewrote TICKET-LEDGER.json, TICKET-SWEEP.json and PO-QUESTIONS-DRAFT.md from its 23 Oct data on every
  run (it dropped the 28 Oct ledger rows); those writes now need `--write-records` (L-19 class). Before-copies of 28 Oct: `applied/before-update-2026-10-28/`.
- No build: the plan's status is "Not started" (no QA environment yet).


## 23 Oct 2026 — intake
- QA lead, 23 Oct 2026: new testing suite "Credit terms". "NO Technical Plan as yet which I will share with you once I get it."
- PRD: Confluence 963346440 (https://shopview.atlassian.net/wiki/spaces/~7120207b6068952672480db1a06bd810e23ba1/pages/963346440/Credit+terms).
- Epic: SV-11638. Design: https://claude.ai/artifact/2erYxWz2ffDNcoXzEfu6wf (share key given; start page page-d2a1c944fabb).
- TestRail group 91454 (suite 1).
- Prior facts (not rules, not cases): build/sv9087-credit-term-2026-08-27/FINDINGS.md (today's credit-term behaviour verified on the
  SV-9087 branch: Net 30 due dates, Due on receipt, Credit Hold banner, Charge Account withheld from COD, vendor due dates) and
  build/sv8815-customer-credit-2026-08-20/.

## 23 Oct 2026 — intake done
- PRD v3 (2026-10-22T17:25:54Z, "Renamed to Credit terms", owner and design authority Chris Ward, status "Ready for tech plan -
  2026-10-22") saved: `sources/CONFLUENCE-963346440-v3-2026-10-23.md` (pandoc from the HTML body; the two legacy-content tables, S2-R1
  row menu and S12-R3 log rows, converted from the macro) and the raw `.html`. Read in full: 1,056 lines, sections 1–9, 211 requirement
  codes (S1–S12). Note: Story 11 has no S11-R15 (numbering goes R14 → R16).
- Stories SV-11670 (Story 1) … SV-11681 (Story 12), all Open, created 22 Oct, no comments: `sources/JIRA-SV-11638-stories-2026-10-23.md`.
  Every one of the 211 requirement lines is word-for-word the PRD's (7 differ only in bullet/table formatting). Stories add Context and
  Acceptance Criteria; their PRD link points at the draft URL (resumedraft.action?draftId=963346440).
- Design "Default Credit Terms" (artifact 2erYxWz2ffDNcoXzEfu6wf, version 1792722751-b285, created 2026-10-22T17:07Z): 9 pages, one
  HTML board each (Main, Default, NewTerm, Empty, NewCustomer, Inactive, Vendor, OverCredit, Invoice), 25 screenshots, ShopView design
  system copy. Saved in `design-2026-10-23/files/` (viewer runtime and fonts kept out of git by `.gitignore`).
- Project type: V2 / upgrade of an existing feature (credit terms exist today: twelve fixed terms). Baseline facts:
  `build/sv9087-credit-term-2026-08-27/FINDINGS.md`. To confirm with the QA lead.
- TestRail sections under group 91454 (`sections.json`): S1 91455 … S12 91466, DATA 91467 "Counts and due dates — exact numbers",
  DESIGN 91468 "Design — how it looks".
- QA lead, 23 Oct 2026: "It is an updgrade" — project type (ii) V2 / upgrade CONFIRMED (Rule 96 invariants apply).
- 23 Oct: PRD draft done by worker — 291 cases (S1 36, S2 36, S3 28, S4 36, S5 26, S6 8, S7 12, S8 13, S9 10, S10 16, S11 20, S12 21,
  DATA 29), build gate 0 PROBLEM lines, 211/211 PRD codes covered; 7 PO questions drafted (PO-QUESTIONS-DRAFT.md). Design drive done:
  62 figures, 962-row text inventory (0 unclassified), 10 differences (CT-D01..D10), 5 design questions, 53 planned design cases.

## 23 Oct 2026 — suite created in TestRail (QA lead: "Get Done with all the test cases creation")
- 344 cases created under group 91454 (291 from PRD v3 + 53 design cases), every read-back equal; 218 design pictures attached
  and read back (170 cases). Map: `testrail-id-map.csv`; log: `applied/create-log.jsonl`. C723865…C724209.
- A container restart stopped the first creation run after 283 cases; C724148 (DATA-21) had been created but not logged — found by
  the section check, compared field by field with the proposal (equal) and adopted, so no duplicate was made.
- Run 551 "Credit terms - Execution" (milestone 5, assigned to Bilal): 335 tests = every case except the 9 held on Chris Ward's
  answers (C723936, C723999, C724000, C724046, C724105, C724206–C724209). https://shopview.testrail.io/index.php?/runs/view/551
- Question sheet for Chris (Editor): https://docs.google.com/spreadsheets/d/15S4Giqs10rQZ69CSK4RgqoYalryaSqxHM0iWBv7fdVw —
  questions 1–7 PRD, 8–12 design (design questions 1–5 renumbered; held markers say "question 8"…"question 11").
- Independent checks before creation: 887 PRD quotes and 237 design quotes verbatim; every term-name example ≤ 31 characters (11
  were 32–35 and were shortened); every picture present; one AUTOMATION line, last, on every case.
- Sweep 23 Oct (after creation): epic SV-11638 has the same 12 stories, nothing new; PRD still v3.
- Waiting on the QA lead: tech plan (then a full Rule 134 pass); a test organization holding only ZZAUTOTEST records (S1-23, S1-25,
  S11-04, S12-16); a post-release organization (S11-10) and a way to recognise one with no settings record (S11-11); Public API
  documentation (S10-11…S10-16); AccountingHub/IBS access (S8-11, S8-12); records captured before release (S7-05, S11-02, S11-07,
  S11-14); a QA branch for SV-11638.
- Rule 128 ticket footers were not added to the 12 stories (as with the A/R and A/P suite); offered to the QA lead.

## 26 Oct 2026 — QA lead's answers to the outstanding list
1. Chris's 12 questions: wait for his answers. 2. Tech plan: shared when the QA lead gets it. 3. Test organizations (clean org for
C723887, C723889, C724089, C724123; post-release org for C724095, C724096): created after the QA environment exists — WHEN THE QA LEAD
GIVES THE QA ENVIRONMENT, REMIND HIM TO GIVE A NEW ORGANIZATION. 4. Public API docs and 5. AccountingHub/IBS access: shared when he gets
them. 6. "This you can take from production environment if you need the BEFORE screenshots." — done: C724041, C724087, C724092,
C724099 now run on production (before values taken there shortly before the release reaches production; run there after);
P-OLD recipe updated; applied 26 Oct, read back clean. 7. QA branch: given when he gets it. 8. Rule 128 story footers: "NO".

- 26 Oct 2026, QA lead: "Why do you need this when you are supposed to create the test cases and you are supposed to ask the Manual QA
  tester to get them as the preconditions." Done: 13 cases (C723887, C723889, C724089, C724123, C724095, C724080-C724085, C724058,
  C724059) no longer held; each states what the tester needs in its preconditions (set-aside or new organization, API documentation,
  AccountingHub/IBS access — "ask your QA lead"). The QA-environment reminders are withdrawn. Still held for honest reasons: 4
  release-day cases (production before/after), C724096 (an organization with no settings record cannot be made or recognised by a
  tester), 10 cases a tester cannot trigger by hand, and the 9 held on Chris's answers.
- 26 Oct 2026, QA lead: "DOnt say "ask your QA lead" JUst mention what is needed". Removed from the 7 cases that had it (C723887,
  C723889, C724058, C724059, C724089, C724095, C724123); applied and read back. Lesson L-10.
- 26 Oct 2026, QA lead: "Simply say what is needed." The generic set-aside-organization line was removed from C723887, C723889, C724089, C724123 (each already states the state it needs; C723889 now adds "and no other terms of its own"). Applied, read back.
- 26 Oct 2026, QA lead: "Preconditions should be like a scenario, easier for a manual QA tester to understand  to create in the account."
  (Rule 117 thirteenth amendment, permanent, all suites). DRAFTED, not applied to TestRail: every one of the 344 cases now opens its
  Preconditions with one "Scenario:" line (`authoring/scenarios.py`, rendered first by `ct_lib.render`; gate in `authoring/build.py`);
  "You are an Admin user working at {Location-A}."; design cases end with the starting screen; S1-25 matches the worked example;
  examples fixed in S4-10, S10-11 to S10-16, S12-09, DATA-05/06b/10/16; D-17's contradictory default line made one line. Every other
  field byte-identical; setup file regenerated. Evidence: `scenario-preconditions-2026-10-26/PASS-REPORT.md`. Needs the QA lead's
  go-ahead before any TestRail update (Rule 6).
- 26 Oct 2026: Rule 117 thirteenth amendment (QA lead: "Preconditions should be like a scenario") applied to every case of this suite: one "Scenario:" line first, then what must exist in setup order; only custom_preconds changed (script-checked), every case updated in TestRail with an edit lock and read back clean.
- 26 Oct 2026: Rule 117 fourteenth amendment (the QA lead's own pattern, "Yes, permanent, all suites") DRAFTED for all 344 cases, not
  applied to TestRail: plain precondition bullets in setup order (no Scenario line, no {placeholder}, no "For example", no setup-file
  link), Blocked line "If you cannot set up any of the above, mark this test Blocked: "setup not done"." last; steps with plain record
  names (term A, customer B, work order 1, "the test location"); "Expected Result" with "Step N:" and one bullet per sentence; a blank
  paragraph; quotes, From lines, References from Design and AUTOMATION line byte-identical (344/344). Converter `authoring/pattern.py`
  (rules + hand-written forms), rendered by `ct_lib.render`; old layout kept as `ct_lib.render_scenario`; pattern gate in
  `authoring/build.py` (0 PROBLEM lines). The authoring data keeps placeholders and examples for the setup file, which now also lists each
  case's plain names. Evidence: `pattern-format-2026-10-26/PASS-REPORT.md`. Needs the QA lead's go-ahead before any TestRail update (Rule 6).
- 26 Oct 2026: relevance and independence pass DRAFTED (coordinator review; QA lead: "they must make sense and relate to the steps and
  expected results below" and "if one test case fails that does not block the other test case"), not applied to TestRail: 210 cases'
  preconditions (and 11 notes) changed; steps, titles, quotes, design blocks and AUTOMATION lines identical to the applied version (one
  result bullet in S12-10 now says "the test location" for location A). `authoring/relevance.py` (applied in `ct_lib.C()`): records no
  step or result uses are dropped or left unnamed, records a case changes are "(made for this test)", standard Net terms a case needs are
  stated active, notes no longer name other cases, "(from other tests)" removed. Two permanent gates added to `authoring/build.py`
  (relevance; independence: no case key or C-id in tester text, changed records made for this test) plus a stale hand-written-form check;
  0 PROBLEM lines. Evidence: `pattern-format-2026-10-26/RELEVANCE-PASS.md`. Needs the QA lead's go-ahead before any TestRail update.

## 26 Oct 2026 — tester read-through (DRAFT, not applied to TestRail)
- QA lead, 26 Oct 2026: "GO" to a read-through of every case ("Make sure that your work does not bite me"); brief
  `build/tester-readthrough-2026-10-26/WORKER-BRIEF.md`. Nothing written to TestRail, Jira, Slack or Google; nothing committed.
- The 10 Credit terms cases deleted from TestRail today on the QA lead's order (S1-27 C723891, S1-28 C723892, S2-35 C723935, S3-27 C723963,
  S3-28 C723964, S4-30 C723994, S4-34 C723998, S5-23 C724023, S5-25 C724025, S12-19 C724126) are out of the library (case modules,
  scenarios.py, relevance.py, design_refs.py, render_outputs.py) and of proposals.json, the setup file and the outputs. 12 PRD items covered
  only by them (S1-E3, S5-E3, EH-S1, EH-S4c, EH-S5b, EH-S12, UFS-1, -21, -26, -31, -38, -45) read "No manual case: deleted 26 Oct 2026 on the
  QA lead's order (a manual tester cannot set it up); left to the developers' own checks" in REPORT.md §2 (`ct_lib.NO_MANUAL`, accepted by
  the coverage gate). 334 cases remain.
- Every one of the 334 cases read as a tester; fixes in `authoring/readthrough.py` (applied by `ct_lib.render` after `pattern.py`):
  the "mark this test Blocked" line removed from all 334 (Rule 117 fifteenth amendment; new build.py gate, and render_setup.py refuses to
  write it); 186 cases with further fixes (setup said as what to create and in setup order, bundled bullets split, vague wording made
  concrete, unnamed windows/pages/"It" named, S1-22/S1-32-34/S4-02/S11-03 steps made runnable, S8-07/S8-02/D-18 one action per step,
  S10-11/12 results no longer speak of a window for an API request). Check 3: S8-08 now proves a sync ran (term B on a synced invoice
  appears; PRD S8-R1 quote added, the only quote change), S8-06 syncs an invoice of customer A before checking QuickBooks (S8-R6 already
  quoted). Quotes block onward byte-identical to applied/C<id>-after.json for 333/334 (S8-08 differs only by the added quote); titles,
  markers and the 9 held cases' markers and notes unchanged.
- Gates: `python3 authoring/build.py` PROBLEM lines: 0. Identity check and report:
  `build/tester-readthrough-2026-10-26/credit-terms/verify_and_report.py` → `READTHROUGH-REPORT.md` (old vs new for every changed case,
  per-part CHANGED/CONFIRMED record, "could not make concrete" and "negative check without a control" lists).
- For the QA lead: S12-18 (C724125) and D-38 (C724185) cannot be set up by a manual tester for the same reason as the deleted cases (a
  request outside the page; a log that fails to load on demand). Not deleted; listed in the report.
- Setup file and outputs regenerated (the setup file now also lists each case's preconditions as the TestRail case states them).
  Needs the QA lead's go-ahead before any TestRail update (Rule 6).

## 3 Nov 2026 — second engineering plan (scheduled run)
- `sources/tech-plan-Credit-Terms-v2-2026-10-29.md` is byte-identical to the 28 Oct plan (1,026 lines, 116,000 bytes, same sha256 51a937ce…), which was read in full and applied on 28 Oct: nothing new.
- PRD 963346440 still version 5 (last modified 26 Oct 2026). Ticket sweep (21 tickets under SV-11638, `sources/jira-sweep-2026-11-03.json`): no new ticket; the epic's 27 Oct edit read (What/Why/Scope, "Ships after SV-11414"), no testable change; sweep 0 unhandled.
- No case touched by the plan; no new plan-versus-page point beyond sheet questions 13-18. Asked the QA lead named set / full pass (recommended: no change).
- QA lead, 3 Nov 2026: "No change (Recommended)". All 340 cases and the question sheet left as they are.
- 4 Nov 2026: QA lead ordered the project's execution run (in milestone 5) deleted: run deleted (record build/milestone-5-2026-11-03/). The cases are unchanged.

## 3 Dec 2026 — Credit Terms in TMS brought up to date (QA lead: "Named set + TMS repairs (Recommended)")
- Sources now: PRD Confluence 963346440 **v10** (1 Dec 2026, Chris Ward; v5 -> v10 changed S4-R11, S5-R8, S7-R8, S8-R6, S10-R7 and "In use";
  `sources/CONFLUENCE-963346440-v10-read-2026-12-03.md`, `sources/PRD-DIFF-v5-to-v10-2026-12-03.txt`). Stories updated 2 Dec only to copy v10's
  wording; 26 Nov assignee changes. Epic SV-11638 "Dev Complete" 3 Dec (Parth); QA branch https://sv-11638-credit-te-fedc26.qa.shopview.com/.
  New linked ticket SV-13646 (AccountingHub, another epic). A newer engineering tech plan (Parth, 27 Nov) exists: the QA lead will share it
  ("I'll share the link/file"); nothing is written to TMS before it is read in full.
- TMS (folder 91454, 15 folders): 342 live cases (340 ours, 2 by Vladimir Tomovic); Vladimir edited 255 on 30 Nov. Live copy:
  `tms-live-2026-12-03.json`. 167 cases still point to pictures "stored in TestRail" (none attached in TMS); no case carries the AUTOMATION line;
  no "mark this test Blocked" line; no quotes sections. Run 59 "Credit Terms - Execution" (342, untested); nightly runs hold 2 Passed results.
- QA lead's choices: V1 named set + TMS repairs (changed requirements, pictures re-attached, AUTOMATION lines back, Vladimir's edits verified;
  a doc for Vladimir only if an edit changed what a test checks); Chris's questions 1, 2, 4-18: "Re-check and keep the needed ones (Recommended)".

### 3 Dec 2026 — pass done (named set + TMS repairs), files in `tms-2026-12-03/`
- Sources read in full: PRD v10, the new tech plan (`sources/tech-plan-Credit-Terms-2026-12-03.md`, 1,125 lines, revised 1 Dec for PRD v9),
  the ticket sweep (SV-13646, SV-11740, SV-6713 added as NO-CASE), the design (unchanged since the 23 Oct drive:
  `design-2026-12-03/DESIGN-CURRENCY-2026-12-03.md`). Worker outputs: TECH-PLAN-FINDINGS, QUESTION-RECHECK, DESIGN-CHECK, V10-DRAFTS.
- Vladimir's 255 edits of 30 Nov (VLAD-DIFF.json): 252 filled refs only; 724085 updated and 10005197/10005198 created by him for S10-R7 v10 — all
  correct against v10 and the plan, so no change and no doc for him (Rule 143: his cases keep his format).
- TMS write (Rule 142 photographs before/after, compare clean: no status, result, assignee or history changed; 64 results before and after):
  14 UPDATE (723999, 724000, 724046, 724105, 724156, 724051, 724052, 724066, 724080, 724082, 724083, 724084; 10000146 and 10000147 rewritten
  for the Rule 141 gate), 326 repaired (design pictures attached in TMS instead of TestRail links; AUTOMATION line back), 11 NEW in folder
  "Miscellaneous" 10000167 (QA lead: missing cases in a separate folder): 10005493-10005503. V10-N12 (batch invoice) dropped: no route a tester
  can follow. Runs 59 (now 353) and 8 moved to the new versions (no results in either); nightly runs untouched (QA lead). Folder 91454 currency
  note 12/03/2026 (Rule 140). 64 older cases remain "Rule 141 fix pending" from the 18 Nov audit.
- Chris Ward's sheet: old questions 1-7 and 18 deleted (answered by v5/v10 or not needed; copy QUESTION-SHEET-2026-12-03.json); new questions
  added; every plan-vs-PRD contradiction added (Rule 144); the QA lead renumbered the sheet 1-19 and every reference was corrected the same day
  (sheet text, 17 TMS cases' notes and hold lines via renumber_tms.py, PO-QUESTIONS-OPEN; map QUESTION-RENUMBER-MAP-2026-12-03.json).
- Open: questions 1-19 unanswered; held cases 724206-724209 (q1-q4), 10005498 (q11); q5 named by 7 look cases.
- Final photograph after the question-number fix (`snap-after2-2026-12-03.json`): the 17 cases are the only case changes (ours); every earlier
  result is still there. Mudassir Qamar started executing run 59 at 11:54 UTC (after our run refresh at 11:48): 35 Passed results on the new
  versions, comments name the QA branch. One of them (723867, Passed 11:54:21) was on a case whose note we reworded for the renumbering at about
  11:55; its result stayed (TMS keeps status and results when an entry moves version).

### 3 Dec 2026, afternoon — Chris Ward's answers 1-19 and PRD v11 (QA lead: "Named set (Recommended)"; run 59 "Move + list to re-test")
- PRD Confluence 963346440 v11 (Chris Ward, 3 Dec 13:06Z, "QA test case answers 2026-12-03"), read in full; diff `sources/PRD-DIFF-v10-to-v11-2026-12-03.txt`.
  Design canvas unchanged (Chris's promised fixes for answers 1 and 11 not in it yet). Answers: `po-answers-2026-12-03/CHRIS-ANSWERS-2026-12-03.md`.
- TMS (`po-answers-2026-12-03/`, Rule 142 photographs before/after, compare clean: 102 results before and after, none lost): 5 held design-version
  cases deleted (724206-724209, 10005498; their untested entries left runs 59 and the nightly runs, none had a result); 13 updated (724164, 724177,
  the 7 look cases now judged by the build pictures per answer 5, 724051, 10005497, 724046, 10005495); 12 new in Miscellaneous 10000167
  (10005504-10005515), added to run 59. Runs 59 and 8 moved to the new versions; none of the changed cases had a result, so nothing to re-test.
  10005505 (customer deleted during a move) is held until the build shows that Delete on the customer page removes a customer.
- No manual case: answer 10 (a blank stored term stays blank) — a tester cannot make a blank term after release.
- New questions 20-22 on the sheet (rows 31-33, light orange; Rule 144, plan vs PRD v11). No case held on them.

### 3 Dec 2026, late afternoon — answers 20-22, PRD v12, design version 1796303444-b88a
- PRD v12 (Chris Ward 13:59Z "QA test case answers round 2"): S3-R7 reload only, S3-R9 "Nét 30" gets "A term called Net 30 already exists.",
  S9-R1 balance = SV-9493 amount owed. Design: 4 boards changed (answers 1, 2, 11 applied; answers 3 and 4 captions not yet), 3 pictures redrawn
  (ct-p1-02, ct-p4-03, ct-p2-05; `design-2026-12-03/DESIGN-CHANGE-2026-12-03-PM.md`); redrawn pictures uploaded, picture-ids.json updated.
- TMS round 2 (Rule 142 compare clean: 110 results before, none lost; 22 new results by Mudassir during the write): 10005507, 10005515, 724164
  rewritten; 723877, 723878, 723887, 723972, 723974, 724095, 724159 picture swapped. Runs 59/8 moved to the new versions.
  Re-test list for Mudassir (Passed before their picture was redrawn): 723877, 723878, 723887 (run 59).
- No question open. Tech plan impact sheet: TECH-PLAN-IMPACT-SHEET-2026-12-03.md.

### 4 Dec 2026 — new run "Credit term - Testing"
QA lead: "create a test run for Credit term and name it (Credit term - Testing) and include all the tests in that test run and do not make it
the part of any Milestone". Created TMS run **66** "Credit term - Testing", no milestone, 360 entries = every live case in folder 91454 and its
subfolders (read back: all 360 present, all untested). Runs 59 (Vladimir's, milestone 10000000) and 8 left as they are.
Evidence: po-answers-2026-12-03/run-testing-result-2026-12-04.json, ops-run-2026-12-04.jsonl.

## 9 Dec 2026: QA lead on the PRD moving to v16 (cases follow v12)
- "Ignore it never remind that again" — no Credit Terms currency check, and the v16 drift is never raised in a report again.
