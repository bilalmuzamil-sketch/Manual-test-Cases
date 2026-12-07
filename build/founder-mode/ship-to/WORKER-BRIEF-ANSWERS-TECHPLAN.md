# Worker brief C: Ship To, Chris's answers + the new PRD version + the tech plan (7 Dec 2026)

**You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything under /tmp. The coordinator reviews, asks the QA lead, writes and commits. Work inside build/founder-mode/ship-to/answers-2026-12-07/.

## Read first, in full (Rule 119; state reading coverage per file at the end, with line ranges)
1. The token charter at the end of this brief; `build/LESSONS-REGISTER.md` (every row).
2. `build/rules/RULES-61-96.md`: Rules 57, 58, 113, 114, 117 (14th-17th amendments), 122, 130, 131, 134-138, 141, 143, 144.
   `build/skills/23-TECH-PLAN-VS-PRD-SHEET.md` in full (you prepare the sheet's rows; the coordinator builds the Google Sheet).
3. `INTAKE-2026-12-07.md`, `PROJECT-STATE.md`, `po-answers-CHRIS-2026-12-07.md` (Chris's 15 answers, verbatim), and the 15 questions as sent
   (`questions-2026-12-07/ship-to-questions.json`).
4. **The PRD now**: fetch Confluence page 1044676610 in full with the Atlassian MCP (`getConfluenceContent`, cloudId shopview.atlassian.net).
   It was edited on 7 Dec 2026 14:25Z, after Chris's answers. Save it verbatim as `sources/CONFLUENCE-1044676610-v<N>-read-2026-12-07.md`
   (header: title, version, last modified, author) and diff it against `sources/CONFLUENCE-1044676610-v21-read-2026-12-07.md`
   (`sources/PRD-DIFF-v21-to-v<N>-2026-12-07.txt`). Read every line of both the new page and the diff. Note which of Chris's "S.. will be
   reworded/will say so" promises the new version already carries.
5. **The tech plan**: `sources/TECH-PLAN-Ship-To-2026-12-07.md` — all 1,417 lines (166 KB), in chunks. Dated 4 Dec 2026, built on PRD v21. It
   informs and never overrules the PRD (Rules 30, 57); a plan-vs-PRD conflict is a PO question (Rule 144), even when the PRD is clear.
6. The live TMS cases `tms-live-2026-12-07.json` (353; `id` = TMS case id, `draft_key` = our key; fields title, preconditions, steps,
   expected (HTML), refs, section_id, version_no). All were created by us (user 4) on 7 Dec; their drafts are in
   `tms-2026-12-07/FINAL-DRAFTS.json` (same keys, plain lists). Folder ids: `tms-2026-12-07/write-result-2026-12-07.json` "folders".

## Task 1 — tech plan findings (`TECH-PLAN-FINDINGS-2026-12-07.md`)
Every behaviour a manual tester could observe that the plan states and the current PRD (a) does not state, or (b) states differently, plus
every plan decision (D-numbers) and open question. One row each: plan section/decision, the plan's sentence verbatim, the PRD's sentence
verbatim (or "silent"), verdict CONFIRM / ADD (a case is needed, cite the plan) / DIVERGE (a PO question; cases follow a clear PRD and are
not held), cases affected (TMS ids). Neutral wording only: never "wrong", "stale", "out of date", "contradicts itself", "mistake" or blame
on either author (Skill 23).

## Task 2 — rows for the "PRD and tech plan differences" sheet (`TECH-PLAN-SHEET-ROWS-2026-12-07.json`)
One row per difference (ADD or DIVERGE from Task 1) in the columns Skill 23 sets out (how it was settled, a worked example, what following
only the PRD or only the plan would have done, what changed in the cases, the risk). Neutral wording as above.

## Task 3 — case verdicts and drafts (`CASE-VERDICTS-2026-12-07.json`, `DRAFTS-2026-12-07.json`)
Check every one of the 353 live cases against Chris's answers, the new PRD version and the plan (Rule 134): CONFIRMED / CHANGE / RETIRE /
NEW, with a one-line reason and the source sentence. Must include: the 11 held cases (10005713, 10005749, 10005760, 10005759, 10005679,
10005606, 10005659, 10005800, 10005660, 10005876, 10005877) → released (rewritten to the answer, AUTOMATION line becomes
`AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026`) or retired; answer 2's toast "Tax changed back to your usual
tax."; answer 4 (credit rows show no Ship To); answer 6's three merge paths and VIN change; answer 7's hidden hint; answer 10's exclusions
(Counter Sale, incomplete addresses incl. a region that does not fit the country); answer 14 (Bill To block too, every printed document);
answer 15 (joined line that wraps). For CHANGE: a full top-to-bottom rewrite in the FINAL-DRAFTS schema (same key, `tms_id` set, action
"update"); for NEW: action "create", key ST-<story>-<next> or ST-D-<next>, `folder_path` = an existing folder path; for RETIRE: why.
Same case format as the live cases (Bill To shape; no quotes block; per-case record names; exact permissions; one action per step;
"Step N:" results; AUTOMATION line last; no case ids in tester text; no angle brackets; titles ≤ 80 chars, no semicolons; "Design: " prefix
for look cases). Keep each case's pictures unless the change makes one wrong. Where Chris says "Today ... please file it as a defect"
(answers 6, 7, 14), the case follows his answer; note in `DEFECT-NOTES-2026-12-07.md` what each defect would say (symptom, where, his
words) — the coordinator asks the QA lead before anything is filed.

## Task 4 — new PO questions (`PO-QUESTIONS-NEW-2026-12-07.md`)
Every DIVERGE row and anything the new PRD leaves unclear, numbered from 16, plain words, context, options with our suggestion first and
why, held/affected cases. Do not repeat a question Chris already answered.

Final message under 300 words: PRD version and what changed; plan findings counts (CONFIRM/ADD/DIVERGE); case verdict counts; new
questions; defect notes; reading coverage.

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
