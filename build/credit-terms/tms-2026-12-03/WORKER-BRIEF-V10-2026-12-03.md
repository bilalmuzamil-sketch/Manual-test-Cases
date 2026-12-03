# Worker brief: Credit Terms — read the new tech plan, re-check the PO questions, draft the v10 named set (3 Dec 2026)

QA lead, 3 Dec 2026: "Named set + TMS repairs (Recommended)" and, for Chris Ward's open questions, "Re-check and keep the needed ones
(Recommended)". **You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never
read or print anything in /tmp. The coordinator reviews, writes, reads back and commits. Picture re-attachment and the AUTOMATION lines on
the other cases are done by the coordinator; you do not do them.

## Read first, in full (Rule 119 — nothing skipped; state your reading coverage per file at the end)
1. `build/skills/TOKEN-DISCIPLINE-CHARTER.md` (binds you), `build/LESSONS-REGISTER.md` (every row).
2. `build/rules/RULES-61-96.md`: Rules 57, 58, 113, 114, 117 (14th-17th amendments), 130, 134, 135, 136, 137, 138, 141.
3. **The new engineering tech plan** `build/credit-terms/sources/tech-plan-Credit-Terms-2026-12-03.md` — all 1,125 lines (139 KB), in
   chunks. Dated 26 Oct, revised 27-28 Nov for PRD v8, 1 Dec for PRD v9, status "Implemented (all 7 phases)". It informs and never overrules
   the PRD (Rule 30/57); a plan-vs-PRD conflict is a PO question, never a silent expectation. The previous plan
   (`sources/tech-plan-Credit-Terms-v2-2026-10-29.md`) is what our questions 13-18 were built from; use it only to see what changed.
4. **PRD v10** `build/credit-terms/sources/CONFLUENCE-963346440-v10-read-2026-12-03.md` — all of it, and the v5->v10 diff
   `sources/PRD-DIFF-v5-to-v10-2026-12-03.txt` (six requirement changes: "In use", S4-R11, S5-R8, S7-R8, S8-R6, S10-R7).
5. The live TMS cases `build/credit-terms/tms-live-2026-12-03.json` (342; key = TMS id = old TestRail C-id; fields title, preconditions,
   steps, expected, refs, version_no, updated_by). User 2 is Vladimir Tomovic (owning QA). He already aligned **724085** to v10 S10-R7 and
   created **10005197** and **10005198** (vendor API: other capitals; blank term) on 30 Nov — do not duplicate them, do not draft changes to
   10005197/10005198 (his cases; if they are wrong against v10 say so in the report only).
6. The open question sheet (rows 1-18): read it with the Google Sheets tool (`get_values`, spreadsheet
   15S4Giqs10rQZ69CSK4RgqoYalryaSqxHM0iWBv7fdVw, range A1:J60) — read only. Column E (answers) is empty on every row (checked 3 Dec).
   Save what you read as `build/credit-terms/tms-2026-12-03/QUESTION-SHEET-2026-12-03.json`.

## Task 1 — tech plan findings (`TECH-PLAN-FINDINGS-2026-12-03.md`)
For the whole plan: every behaviour a manual tester could observe in the app that (a) PRD v10 does not state, or (b) disagrees with PRD v10,
or (c) changed from the 29 Oct plan in a way that affects a case. One row each: plan section/decision id, the plan's sentence (verbatim),
PRD v10's sentence (verbatim, or "silent"), verdict CONFIRM / ADD (a case is needed, cite the plan) / DIVERGE (PO question candidate), and
the TMS cases affected. Plan decisions D25, D29, D30, D32, D34 must each get a row.

## Task 2 — re-check of Chris's questions 1, 2, 4-18 (`QUESTION-RECHECK-2026-12-03.md`)
Question 3 is already settled. For each of 1, 2, 4-18: SETTLED (quote the PRD v10 sentence that now answers it, with its code) / OBSOLETE
(the thing asked about no longer exists; quote why) / STILL OPEN (say why, and whether the new plan changes the "What we know today" text —
give the corrected text if so). Examples to check carefully: Q4 vs S5-R8 v10; Q5 and Q6 vs S4-R11 v10; Q7 vs S7-R8 v10; Q13-Q18 vs PRD v10
and the new plan. Then list every TMS case held on each question (search the live text and refs) and what becomes of it.

## Task 3 — the named set drafts (`V10-DRAFTS-2026-12-03.json`)
The named set = every live case whose expected result or setup depends on "In use", S4-R11, S5-R8, S7-R8, S8-R6 or S10-R7, **plus** every
case held on a question Task 2 finds SETTLED or OBSOLETE, **plus** any case a Task 1 ADD/DIVERGE row changes. Find them by reading the live
text (not only refs). For each case in the set: verdict UPDATE (full top-to-bottom rewrite, Rule 134) or DELETE (the behaviour is in no
current source; quote why) or KEEP (it depends on the requirement but v10 does not change what it expects; say why). Plus NEW cases for every
v10 change or plan ADD no live case covers (e.g. a reversed invoice no longer keeps a term in use; the move note "from Net 30" for "NET 30"
and no "(Inactive)"; plain name on A/R Aging Collection and the work order; re-dated invoice due from the invoice's own term — the PRD's
Oct 5 / Net 30 / moved to Net 60 / re-dated Oct 10 / due Nov 9 example; Edit Customer updates the QuickBooks term at once while Move
Customers and imports wait for the next invoice sync).

**The live TMS shape (copy it exactly; read 10 live cases first):** title ≤ 80 chars, plain, no semicolons ("Design: " prefix only for
design-look cases); preconditions = short plain bullets ("Sign in as …" naming the exact permissions the steps need, "Have a customer created
for this test, "CT-…" …", "Make sure …" for shared settings); every record a case uses gets a unique per-case name (Rule 117, 17th) and
records the test changes are created fresh (Rule 137); steps = one UI action each (135); expected = for every step "Step N:" then bullets;
optionally one trailing plain note paragraph as the live cases have; then exactly one AUTOMATION line:
`AUTOMATION: HOLD - not yet build-verified` (or `AUTOMATION: HOLD - waiting on the PO (question N)` /
`AUTOMATION: HOLD - needs the before values taken on production shortly before the release reaches production; run on production after the release`).
**No quotes section, no "References from Design", no "From:" lines** (the live format). refs = ticket keys only, comma-separated, like the
live cases ("SV-11673,SV-11680"). folder = the live TMS folder id (S1..S12 = 91455..91466, 91467 "Counts and due dates — exact numbers",
91468 "Design — how it looks"). pictures = file names from `build/credit-terms/design-2026-10-23/images/` a tester should see beside the
case ([] if none; for an UPDATE keep the case's current pictures unless the change makes one wrong). Rule 141 for every before/after,
release-day or date case. No case mentions another case; no case ids in tester text; no "mark this test Blocked" line; no angle brackets.

JSON: {"cases": [{key ("V10-01"...), tms_id (null for NEW), verdict, reason, depends_on (codes/questions), folder, title, preconditions[],
steps[], expected[{step, results[]}], note (string or ""), automation, refs, pictures[], held (bool)}], "keep": [{tms_id, reason}],
"no_manual_case": [{what, reason}]}.

Gates on your drafts before you finish: one action per step, a "Step N:" result for every step, title ≤ 80, no banned line, refs set; read
five drafts end to end as a manual tester and fix what you find. Run
`python3 build/testing-tools/tester_readiness_check.py` only if it accepts a JSON path (read its --help); otherwise skip and say so.

Final reply (short): counts per verdict, NEW count, questions SETTLED/OBSOLETE/STILL OPEN with numbers, new PO question candidates (count
and one line each), reading coverage per file (size, lines, 100%).
