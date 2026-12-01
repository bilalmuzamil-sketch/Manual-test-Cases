# Worker brief: Bill To FULL PASS to PRD v21 (1 Dec 2026)

QA lead, 1 Dec 2026: currency check **V1** (we update our own cases) and **"Full pass, all 383"** (Rule 122): every case in the Bill To
library is re-read top to bottom and rewritten to the current standard against PRD v21 and the current design; nothing is skipped because
it "did not change". You edit the case library only. **No writes to TestRail, Jira, Slack, Google or any artifact; no commits; no git
add.** TestRail is locked anyway.

## Read first, in full (they are part of this brief)
1. `build/skills/TOKEN-DISCIPLINE-CHARTER.md` (twelve clauses; clause 12: quality is never the thing cut).
2. `build/LESSONS-REGISTER.md` (every row, L-01 to L-22).
3. `build/rules/RULES-61-96.md`: Rules 113, 114, 117 (all amendments; 14th, 15th and 16th set the format; Bill To keeps "Exact quotes" and
   "References from Design"), 130, 133, 134, 135, 136, 137, 138, 141 (and its gate paragraph).
4. `build/skills/IDEAL-TEST-CASE-STANDARD.md`.
5. `build/founder-mode/bill-to/WORKER-BRIEF.md` (the original Bill To brief: format, coverage, output conventions; its source facts are
   superseded by this brief).
6. `build/founder-mode/bill-to/currency-2026-12-01/IMPACT.md` (what changed and why), `affected.json` (146 flagged cases and the reason).

## Sources (expected results come ONLY from these; never from a build)
- PRD v21: `build/founder-mode/bill-to/sources/CONFLUENCE-1003585538-read-2026-12-01.md` (Confluence 1003585538, last modified 30 Nov 2026
  23:28, status "Ready for development 2026-11-27"). Diff from our last copy: `sources/PRD-DIFF-2026-11-14-to-2026-12-01.txt`; read the
  Change Log (section 9) too. The library already loads v21 as the current version (`bt_lib.PRD_VERSION = "21 (30 Nov 2026)"`) and every
  case is moved to it (`prd_moves.json`), so each case's quotes now render v21's text. **A quote that changed means the plain results,
  steps, preconditions and title must be re-derived from the new quote (Rule 134).**
- Tickets: `sources/JIRA-SV-12289-tickets-2026-12-01.md` (epic, 19 stories, verification tasks SV-13228..SV-13236 and SV-13498).
  `sources/STORIES-VS-PRD-v21-2026-12-01.txt` lists where stories still carry older wording: the PRD (30 Nov) is newer and wins (Rule 32;
  Chris Ward's 30 Nov Loom: "If anything in the build and the PRD disagree, the PRD wins"). The verification tasks are developer checks, not
  expected results; read them for testable behaviour the PRD also states.
- Design version 1796113750-b233: `design-2026-12-01/DESIGN-VERSION-CHECK-1796113750-b233.md`, the changed boards
  `design-2026-12-01/files/project/ServiceFor.dc.html` (page 4, now "Address blocks on invoices and estimates") and `GettingPaid.dc.html`
  (page 5), every new/changed picture transcribed in `design-2026-12-01/PICTURES-TRANSCRIBED-2026-12-01.md` (read it in full; its
  "Disagreements found" list matters). Boards p1, p2, p3, p6, p7 and 112 pictures are byte-identical to the 9 Nov copy
  (`design-2026-11-09/`).
- The engineering tech plan exists but has NOT been read yet (the QA lead is fetching it). Do not invent its content. Where a case may
  depend on a tech-plan decision named in the tickets (D20 re-lock on invoice, D21 deposit after re-invoice, D23 locked field shows the
  invoice's Bill To), follow the PRD and add the key to your `TECHPLAN-WATCH-<A|B>.json`.

## What to do, per case (all cases you own, not only the flagged ones)
For EVERY case: read title, preconditions, steps, results, note, quotes (as rendered from v21), design references and marker; decide
CONFIRMED (still right and already at standard) / CHANGE (rewrite top to bottom) / RETIRE (behaviour no longer in any source; say which
sentence removed it) and record it. A CHANGE is rewritten in full, never patched (Rule 134). Also bring every case to today's standard:
one action per step (135), split only when parts are independently runnable (136; new keys only, existing keys keep their C-id as part 1),
relevant preconditions and independent data (137), Rule 141 for every comparison or date case (the 35 Bill To cases listed as "fix
pending" by `build/testing-tools/rule141_gate.py build/founder-mode/bill-to` must pass it when you touch them: write the exact value from
the source; where no source gives it, compare side by side with production under the same location, same Admin user, same app and browser
time zone, same as-of date, in one sitting, screenshots of both).

## New coverage required (build.py lists them as PROBLEM until covered)
REL-8 (phone saved, S7-R1a), REL-9 (legacy "Remit Payment To" heading, S8-R7), REL-10 ("Open Payments", S11-R6), S5-R1a, S7-R1a,
S7-R5a with N1 (UFS-22) and N2 (UFS-23), S8-R9 (Ship To: in this release no document prints a Ship To; a case that checks none does),
S8-R10, S8-N3, S9-N2, S11-R5 (M6, UFS-20), S11-R6, S11-R7, S17-R4a, S17-R4b with Q2 (UFS-21), S19-R1a, S16-E1 (a timing race a tester
cannot cause: propose it for `NOT_TESTABLE` with a reason, do not write a case). Messages must appear word for word in a step or result.
New case keys continue each section's numbering. New cases a tester cannot set up are not written (QA lead, 10 Nov).

## Design differences found on 1 Dec 2026 (Rule 130: none may stay parked)
1. S11-R6 says "The window shows its buttons in capitals, as it does today"; every page 5 picture (including the production one) shows
   "Open Payments" and "Close" in title case. → PRD-version case expects what S11-R6 says; add a held **design-version** case
   ("Design: ..." title) expecting title case, marker `PO:` with a new question key `q18` (question text drafted by the coordinator).
2. Legacy Customer block address: pictures print "City, / Province PostalCode" without the comma the legacy Bill To block uses; S8-R3 says
   "in the same format as the Bill To block". → PRD-version case follows S8-R3; held design-version case on `q19`.
Everything else in the transcription's disagreement list is out of this release (Ship To future renders), data in the pictures, or a
stale background behind a window: record it in `DESIGN-NOTES.md` with the classification, no case.
Old page 4 pictures that cannot be removed from closed runs stay named in `OLD_PICTURES_LEFT` (do not drop that note); cases that show page 4
or page 5 pictures now reference the NEW pictures (v5-*, v6-*, after-p5-*), with their board captions.

## Ownership (two workers in parallel; edit ONLY your files)
- **Worker A:** `authoring/cases_s1.py` … `cases_s7.py`, `cases_s13.py`, `cases_s14.py`, `cases_s15.py`, `cases_data.py`, `cases_rel.py`,
  `cases_inv.py`.
- **Worker B:** `authoring/cases_s8.py` … `cases_s12.py`, `cases_s16.py` … `cases_s19.py`, `cases_api.py`, `cases_design.py`,
  `cases_stress_2026_11_14.py`, `make_cases_design.py`, `design_changes.json`, `design_refs.py`, `design_refs_design.json` (all 108 design
  cases are yours).
- Shared files (`bt_lib.py`, `build.py`, `po_questions.py`, `common.py`, render scripts) are the coordinator's: write any change you need
  (a NOT_TESTABLE entry, a helper, a question key) to your `REQUESTS-<A|B>.md`; never edit them.

## Gates before you finish
`cd build/founder-mode/bill-to/authoring && python3 build.py` (the other worker may still be mid-edit: judge only the PROBLEM lines for your
own keys and for the coverage items assigned to you); `python3 build/testing-tools/tester_readiness_check.py build/founder-mode/bill-to`
(0 hard problems for your keys); `python3 build/testing-tools/rule141_gate.py build/founder-mode/bill-to` (0 failing for your keys). Then
read 5 of your rewritten cases end to end as a tester would (Rule 138 sample) and fix what you find.

## Output (in build/founder-mode/bill-to/currency-2026-12-01/)
`PASS-<A|B>.json`: one row per case you own: key, verdict CONFIRMED/CHANGE/RETIRE/NEW, what changed (title, preconditions, steps, results,
quotes, design refs, marker), the source sentence that drove it. `REQUESTS-<A|B>.md`, `TECHPLAN-WATCH-<A|B>.json`, `DESIGN-NOTES.md` (worker B). Final reply: counts per verdict, the new keys, any case you could not finish and
why, your requests. Short.
