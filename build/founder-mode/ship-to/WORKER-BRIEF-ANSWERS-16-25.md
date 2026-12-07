# Worker brief D: Ship To, Chris's answers 16-25 + the PRD edit of 7 Dec 18:28Z (7 Dec 2026)

**You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything under /tmp. Outputs in build/founder-mode/ship-to/answers2-2026-12-07/ (PRD copy and diff in sources/).

## Read first, in full (Rule 119; state reading coverage per file)
1. The token charter at the end of this brief; `build/LESSONS-REGISTER.md`.
2. `build/rules/RULES-61-96.md`: Rules 113, 114, 117 (14th-17th amendments), 134-138, 141, 144. Rule 57/58 in `RULES-41-60.md`.
3. `PROJECT-STATE.md`, `po-answers-CHRIS-2026-12-07.md` (all 25 answers), the questions as sent: `questions-2026-12-07/ship-to-questions.json`
   (1-15) and `questions-2026-12-07/ship-to-questions-16-25.json` (16-25). Every answer 16-25 is (a), the suggested option.
4. **The PRD now**: fetch Confluence page 1044676610 in full (Atlassian MCP `getConfluenceContent`, cloudId shopview.atlassian.net). It was
   edited 7 Dec 18:28Z. Save it verbatim as `sources/CONFLUENCE-1044676610-v<N>-read-2026-12-07.md` (header: title, version, last modified,
   author) and diff against `sources/CONFLUENCE-1044676610-v22-read-2026-12-07.md` → `sources/PRD-DIFF-v22-to-v<N>-2026-12-07.txt`. Read
   the new page and the diff in full. Note which answers 16-25 the new version writes in.
5. The tech plan findings `answers-2026-12-07/TECH-PLAN-FINDINGS-2026-12-07.md` and the sheet rows `answers-2026-12-07/TECH-PLAN-SHEET-ROWS-mapped.json`
   (21 rows; 7 were "Waiting on Chris Ward (question N)").
6. Live cases `tms-live-2026-12-07b.json` (374; `id` = TMS id, `draft_key`); their drafts `tms-2026-12-07/FINAL-DRAFTS.json` (same keys).
   Folder ids: `tms-2026-12-07/write-result-2026-12-07.json` "folders".

## Task 1 — case verdicts and drafts (`CASE-VERDICTS.json`, `DRAFTS.json`)
Check every one of the 374 cases against answers 16-25 and the new PRD version (Rule 134): CONFIRMED / CHANGE / RETIRE / NEW, one line of
reason with the source sentence. At least: 10005654 (16, release), 10005707 and 10005846 (17: the usual-tax toast in every fallback),
10005708 (19: the organization default tax applies last; consider a NEW case that proves it), 10005548 (20: the window opens from New Work
Order and the Ship To field is hidden; NEW case for it), 21 (NZ/AU use the app's phone format; NEW case), 10005574 (22: stays in "Not runnable
by a manual tester"; its AUTOMATION line becomes a not-runnable HOLD reason instead of "waiting on the PO"), 10005881 (23, release: the
address keeps its tax), 10005891 (25, release: the asset that already had the VIN is kept). Plus every case the PRD edit changes. CHANGE =
full top-to-bottom rewrite in the FINAL-DRAFTS schema (same key, `tms_id`, action "update"; keep pictures unless now wrong — the design
picture "Tax follows the Ship To · This customer" shows the old toast: say so in the case only if the case attaches it); NEW = action
"create", next key in its story, existing `folder_path`. Same live format: no quotes block; per-case record names; exact permissions; ONE UI
ACTION PER STEP (one field per step: "Type … in Name." / "Pick … in State/Province."); "Step N:" results; AUTOMATION line last
(`AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026` when runnable); no case ids in tester text; no angle brackets;
titles ≤ 80 chars, no semicolons. Run `python3 answers-2026-12-07/apply_answers.py`-style gates yourself by reading that script (do not run
it with --apply); at least check steps = result blocks, AUTOMATION last, title length, no bundled form steps.

## Task 2 — sheet rows (`SHEET-ROW-UPDATES.json`)
For each sheet row that was "Waiting on Chris Ward (question N)" (findings 1, 3, 4, 5, 9, 14, 21): its new group (A/B/C/D as Skill 23
defines; A = Chris kept the PRD's description, B = Chris updated the PRD to match what the engineers built, C = the plan covered a detail the
PRD did not mention, confirmed), new "How Chris settled it" (question + PRD version), "What we changed in the test cases" (TMS ids after this
pass; use draft keys for new cases), and the two "if only" columns if they change. Neutral wording (Skill 23).

## Task 3 — anything new to ask (`PO-QUESTIONS-NEW.md`)
Only if the new PRD version leaves something unclear or differs from an answer; numbered from 26. "None" is a valid result.

Final message under 250 words: PRD version and changes; verdict counts; sheet rows; new questions; reading coverage.

# TOKEN DISCIPLINE CHARTER — mandatory in every session and every handoff (Standing Rule 95)

**Status:** canonical · created 2026-08-26 · all projects, permanent · authority = **Standing Rule 95**
(`build/rules/RULES-61-ONWARD.md` *(another session's rule file — facts only, never rules; Rule 118)*), which ties Rules 12, 50, 75, 76, 77, 78, 79, 80, 86, 88, 90.

> **THE QA LEAD, 2026-08-21, VERBATIM:** *"Also make sure that this session is smartest one about token
> usage as I do not want once again the weekly tokens to be burnt at the start of the week. Make it a
> general rule for all the sessions we create and the hand offs we create for new sessions"*

**WHY THIS EXISTS.** The weekly pool was nearly exhausted **in a single day**. The causes were
**poll-by-spawn status checks, one tool call per case, bulk reads of cases/specs/archives, autocompact
thrash and redundant re-verification** — **not one of which produced any quality.** The rules that
prevent each of those already existed (75, 76, 77, 78, 79, 88, 90) but were **scattered**, so nothing
guaranteed a new session or a newly-authored handoff actually carried them. This one page is what every
session inherits, and **every handoff embeds it verbatim.**

---

## THE TWELVE CLAUSES

1. **STRATEGY FIRST (79).** Before ANY task, recall or devise the **cheapest correct plan** — not the
   first plan. For anything large, **declare an INTENDED SPEND** (roughly: tokens, spawns, script runs)
   in your first reply. Then begin. One pass, then exit.

2. **NEVER BULK-READ — SCRIPT IT (88).** No case bodies, CSV exports, API dumps, spec bodies or large
   files go into your context. **Write a script, run it to a file, read a bounded SUMMARY.** Inspect
   with `wc -l` / `head -n 20` / `tail -n 20` / `grep -c` / `grep -n` / bounded `sed -n 'A,Bp'`. **Never
   read CLAUDE.md end-to-end** (it is an index) and **never read
   `build/rules/CLAUDE-FULL-ARCHIVE-2026-08-21.md` or any 100 KB+ artefact whole** — grep it.

3. **THE READING RULE.** The startup reading list is **for startup**. Afterwards, consult **anything the
   task needs** — any rule, skill, project state, spec or ticket — always **targeted and bounded**.
   **Knowledge is never off-limits; only BULK reading is.** Not reading a rule you are about to apply is
   a worse failure than the tokens it would have cost.

4. **SPAWN DISCIPLINE (76 / 88).** An **ORCHESTRATOR** (no file tools) minimises spawns and **batches
   ruthlessly** — every spawn re-loads the whole project context, **observed at 200–380 k tokens each**.
   A **LANE SESSION** (direct tools) **does the work itself** and does **NOT** spawn for anything it can
   do directly. **Never spawn for a trivial check** — piggyback it (clause 7).

5. **NEVER POLL (75).** Long work runs as **ONE detached, idempotent, resumable script** with a
   **checkpoint file**, plus a **committer loop gated on a RUN-FLAG FILE**. **Never `pgrep -f
   <scriptname>`** — it matches itself and the loop never exits. Progress is **SELF-REPORTED IN COMMIT
   MESSAGES**. **Launch and exit**; verify later in one short pass. Polling for status is the single
   most expensive thing a session can do.

6. **BATCH WRITES.** One **scripted run with a per-op log** (operation · C-id · HTTP status ·
   verification result), **never one tool call per case**. The log is the evidence (Rule 50); *"200 OK"*
   alone is non-compliant.

7. **PIGGYBACK CHEAP CHECKS (78).** Fold a cheap verification into the **next substantive task**. Keep a
   **pending-cheap-checks list** and carry it forward. **Never spend a dedicated spawn on one.**

8. **NEVER RE-DO WORK (77 / 80).** Before any verification, VIU or ordered task, **STATE when it was
   last done** (date + build marker / spec version) and **ASK before re-running**. A check within the
   **last 3 builds or 3 source versions still COUNTS**, shown with its date and freshness badge (91).

9. **ANSWER IN TEXT** when a tool call is not needed. A reflexive tool call every turn is a trap: if you
   already know the answer, or the question is about plan/scope/reporting, **just answer**.

10. **THE BUDGET (90).** One shared weekly pool: **main/orchestrator 15 % · each lane 25 % · 10 %
    reserve**, adjustable by the QA lead. **Report cumulative spend WITH every piece of work.** At
    **50 % of your own budget**, compare spend against work completed; if spend is outpacing progress,
    **STOP AND REPORT** — never grind to zero. **Never consume the reserve** without the QA lead's
    say-so.

11. **THE WEEK-START GUARD.** The pool resets weekly and was once **nearly exhausted in ONE DAY**. **No
    lane may spend more than its weekly allocation in the first 48 hours of the week** without explicit
    approval. **A task that will exceed its declared intended spend STOPS and reports** rather than
    continuing.

12. **QUALITY IS NEVER THE THING CUT.** None of clauses 1–11 may be used to justify **sampling instead
    of full coverage (50)**, **inferring instead of observing (12)**, or **skipping a verification gate
    (84, 86)**. **The savings come from HOW the work is executed** — scripts, batching, no polling, no
    re-doing — **never from doing less of it, and never from doing it less rigorously.** If cheap and
    correct conflict, **correct wins and you report the cost.**

---

## THE THIRTY-SECOND SELF-CHECK — run it at session start and before any large task

| Ask | If the answer is wrong |
|---|---|
| Do I have the cheapest correct plan, and have I declared an intended spend? | Stop; plan first (1) |
| Am I about to pull a large file or many records into context? | Script it; read a summary (2) |
| Do I actually need to spawn, or can I do this myself / piggyback it? | Do it yourself (4, 7) |
| Am I about to check on a running job? | Don't — it self-reports in commits (5) |
| Has this verification already been done within 3 builds / 3 source versions? | Say the date and ask (8) |
| What is my cumulative spend, and am I past 50 % of my budget? | Compare against progress; report (10, 11) |
| Is any of this saving tokens by lowering rigour? | Forbidden — revert to the full method (12) |

**OUTSTANDING — what I need from you:** nothing outstanding for this charter; the budget percentages in
clause 10 are the QA lead's to change at any time.
