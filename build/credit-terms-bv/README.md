# Credit Terms — build verification on QA site sv-11638-credit-te-fedc26 (build v26.48.1-ab5ea0b), 3 Dec 2026

**Order (QA lead, 3 Dec 2026):** build-verify TMS folder 91454 (https://tms.shopview.com/projects/1/library?section=91454) on
https://sv-11638-credit-te-fedc26.qa.shopview.com, working in TMS (TestRail is replaced), and **do not change any test that has a
result in any run**. Answers: documents "Without" (the test-writing session read PRD v10 and the 3 Dec tech plan today); Setup
"Say what must exist" (no Setup click lists); the writing session had finished; tests with results: "Yes, list only".

**Product code:** `feature/SV-11638-credit-terms` at the build marker's commit `ab5ea0b3dd` (worktree /home/user/shopview-ct) —
finding aid only; every label below was confirmed on screen.

## What was done
1. Read-only survey of the folder and of every run (`tms/survey.py` → `tms/survey-91454.json`, `tms/survey-91454-v2.json`), full
   bodies (`tms/bodies-v1.json`, `tms/bodies-v2.json`). 360 tests; results keep arriving while Mudassir runs run 59.
2. Screen walk, probes `probe/c01`–`c20` (text + screenshots + `probe/logs/`). Labels: `build/OBSERVED-UI-LABELS-sv-11638-credit-te-fedc26.md`.
   One slip: `Deactivate` on Net 20 acts with no confirmation; it was reactivated at once (c02/c03) and the Credit Terms Log shows both rows.
3. Plan (`apply/plan.py` → `apply/plan.json`, `apply/plan-info.json`, `apply/skip.json`): for every test with no result and not
   Vladimir's — the route to the starting screen in the build's labels, wrong labels corrected ("Create Work Order", the New Work
   Order window's "Save", Imports instead of "Data Import", Parts → Vendor Invoices, the Reverse "Warning" window, "Create Custom
   Role", the vendor invoice pencil), the "Last checked" (or "Partly checked") line and the AUTOMATION line. Expected results untouched.
4. Gates on the planned text (`gates.py`, `check_tester_runnable.py --bodies`, `label_check.py`): clean except the held tests listed below.
5. Guarded write (`apply/apply.py`, log `apply/write-log.jsonl`): before each write, no result on the test in runs 59/8 or any newer
   run, and the live version unchanged since the plan; every write read back. Then runs 59 and 8 moved only the written tests to
   their new versions (`update-version`; status and results stay).
6. Tests with results: checked the same way, **not written**; what each would get is in `RESULTS-TESTS-NOT-CHANGED-2026-12-03.md`.

## Outcome (live read after the write, 3 Dec 2026 ~15:25 UTC)
- 360 tests in the folder. **243 written**, every one read back equal: 223 `AUTOMATION: READY`; 20 held (10 Public API tests →
  "not manually testable"; 3 AccountingHub; 1 new vendor invoice C724144; 6 earlier holds kept as written by the writing session).
  21 of the 243 say "Partly checked" (13 QuickBooks side, 3 production steps, 3 AccountingHub, 1 QuickBooks + production, 1 new vendor invoice).
- **Not written: 117** — 86 had a result when the plan was made, 29 got one before their turn came (skipped by the guard), 2 are
  Vladimir Tomovic's (C10005197, C10005198). The 115 with results are listed in `RESULTS-TESTS-NOT-CHANGED-2026-12-03.md`
  (17 with a wrong button/menu name, 95 lacking only the route, 3 needing nothing).
- **Results:** 148 before, 203 after; 0 lost, 0 changed (`tms/survey-91454-v2.json` vs `tms/survey-91454-after.json`).
  26 tests got a result from Mudassir 1–2 minutes AFTER they were written (15:21–15:23 UTC, about one every 3–4 seconds):
  `apply/written-then-result.json`. Nothing was written to a test that had a result at the moment of writing.
- Runs: run 59 moved 219 written tests to their new versions, run 8 moved 211 (the rest are not in run 8 or had a result).
  Nightly runs untouched.
- Gates on the live text of the 243: route gate and label check clean except the held tests C724058, C724084, C724085, C724144;
  tester-runnable gate flags only the word "API" in the 10 Public API tests.

## QA lead's answers (3 Dec 2026) and what was done
1. "Option B" → all 112 tests with results that needed a wording fix were written (names, routes, last-checked line, AUTOMATION line),
   version-guarded and read back (`apply/plan2.json`, `apply/write2-log.jsonl`). Their run entries were NOT moved: each result stays
   on the version that was tested. 3 tests with results had no wording change and were not written: C724021, C724024, C724038.
2. "OK" (the 26 marked just after updating).
3. "Option A (name that folder accordingly so that manual tester can review them)" → folder 10000168 "Public API tests — need a
   request tool (manual testers: review, and run them if you can)" under Credit Terms; the 10 tests moved there (`apply/api_folder.py`).
4. "OK". 5. "Option B" → C724144 rewritten to start from receiving parts on a purchase order (same three steps; Expected unchanged
   apart from the last-checked and AUTOMATION lines); runs 59 and 8 moved to its new version (`apply/rewrite_724144.py`).
6. "OK".

## Final state (live read `tms/survey-91454-final.json`, `tms/bodies-final.json`)
360 tests: 336 READY (335 "Last checked", 20 "Partly checked" across READY and held); 19 held (10 Public API, 3 AccountingHub,
4 production after release, 1 organization with no settings record, 1 customer delete); 3 still "HOLD - not yet build-verified"
(C724021, C724024, C724038 — they have results); 2 Vladimir Tomovic's (C10005197, C10005198), never changed.
Results: 220 now, 0 lost, 0 changed since the before-read.

## Close (3 Dec 2026)
QA lead: C724021, C724024, C724038 → "Option B" (left unchanged; not part of the hand-over); Vladimir's two stay → "OK".
Hand-over: 336 READY tests in TMS folder 91454 (run 59 "Credit Terms - Execution").

## Rule 121 and the On-Hold folder (3 Dec 2026, QA lead)
- Rule 121 saved (`build/rules/RULES-61-ONWARD.md`, index row in CLAUDE.md, `build/rules/INTEGRITY.md`): release-day tests are done on
  staging. C724041, C724087, C724092, C724099 now say staging (app.staging.shopview.com) and "before the Credit Terms release reached
  staging"; marker `AUTOMATION: HOLD - needs the before values taken on staging before Credit Terms reaches staging; run on staging
  after it arrives` (`apply/staging4.py`). Staging is at v26.48.2-9194140, which does not contain Credit Terms yet, so the "before"
  values can still be taken there.
- Folder "On-Hold - Unblock them" (10000169) under Credit Terms holds every held test: the 4 staging tests, the 3 AccountingHub tests,
  C724096, C10005505, and the Public API folder (10000168, moved inside whole) with its 10 tests (`apply/onhold_folder.py`).

## Rule 121 "before" values on staging (3 Dec 2026, QA lead "Option A")
Taken on staging v26.48.2-9194140 (no Credit Terms yet) at Staging Heavy Duty - 9919: `staging-before/BEFORE-VALUES-2026-12-03.md`
(records, values, screenshots `staging-before/b*/`). The four tests C724041, C724087, C724092, C724099 now name those records and
values in their preconditions (`apply/before_values_to_tests.py`; Expected, steps, last-checked and AUTOMATION lines unchanged; still
held until Credit Terms reaches staging). The QuickBooks invoice list is handed to ChatGPT: `staging-before/HANDOFF-CHATGPT-QUICKBOOKS.md`.
- Renamed the same day after the QA branch code (QA lead): staging records "ZZAUTOTEST SV-11638 …", vendor invoice
  "ZZAUTO-SV11638-A"; tests C724041, C724087, C724092 updated (`apply/rename_in_tests.py`), C724099 named none.
- Renamed again (QA lead: "Test-{{Branchcode}}", replacing ZZAUTOTEST): staging records "Test-SV-11638 …", vendor invoice
  "Test-SV11638-A"; C724041, C724087, C724092 updated (`apply/rename_test_prefix.py`); Rule 122 amended, notes on Rules 6 and 107.
