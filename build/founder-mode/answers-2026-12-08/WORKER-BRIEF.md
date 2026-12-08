# Worker brief: Ship To PRD v24 + Bill To PRD v27, Chris Ward's answers of 8 Dec 2026

**You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything under /tmp. Outputs in build/founder-mode/answers-2026-12-08/ship-to/ and .../bill-to/ (PRD copies and diffs in each suite's sources/).

## Read first, in full (Rule 119; state reading coverage per file)
1. The token charter at the end of this brief; `build/LESSONS-REGISTER.md`.
2. `build/rules/RULES-61-96.md`: Rules 113, 114, 117 (14th-17th amendments), 134-138, 141, 143 (Vladimir Tomovic's 25 Bill To cases,
   created_by 2, keep his format), 144; Rules 57/58 in `RULES-41-60.md`. Skill 23 (`build/skills/23-TECH-PLAN-VS-PRD-SHEET.md`), neutral wording.
3. Ship To: `ship-to/PROJECT-STATE.md`, `ship-to/po-answers-CHRIS-2026-12-07.md` (all answers incl. the 8 Dec section: 26 (a) and the
   CHANGED answer 4 (b)), `ship-to/questions-2026-12-07/seed/q26.json`, `ship-to/questions-2026-12-07/ship-to-questions.json` (q4).
   Bill To: `bill-to/PROJECT-STATE.md`, `bill-to/slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md` (Slack + sheet answers 29, 30).
4. **The PRDs now** (Atlassian MCP `getConfluenceContent`, cloudId shopview.atlassian.net, full body):
   - Ship To page 1044676610 (edited 2026-12-08T13:07Z) → save `ship-to/sources/CONFLUENCE-1044676610-v<N>-read-2026-12-08.md`, diff against
     `ship-to/sources/CONFLUENCE-1044676610-v23-read-2026-12-07.md` → `ship-to/sources/PRD-DIFF-v23-to-v<N>-2026-12-08.txt`.
   - Bill To page 1003585538 (edited 2026-12-08T13:12Z) → save `bill-to/sources/CONFLUENCE-1003585538-v<N>-read-2026-12-08.md`, diff against
     `bill-to/sources/CONFLUENCE-1003585538-v26-read-2026-12-08.md` → `bill-to/sources/PRD-DIFF-v26-to-v<N>-2026-12-08.txt`.
   Read both new pages and both diffs in full.
5. Live cases: `ship-to/tms-live-2026-12-08.json` (380; drafts with keys in `ship-to/tms-2026-12-07/FINAL-DRAFTS.json`; folder ids in
   `ship-to/tms-2026-12-07/write-result-2026-12-07.json` "folders"); `bill-to/tms-live-2026-12-08b.json` (372). Draft schema examples:
   Ship To `ship-to/answers2-2026-12-07/DRAFTS.json`; Bill To `bill-to/slack-2026-12-08/DRAFTS.json`.

## Task 1 — Ship To (`ship-to/CASE-VERDICTS.json`, `ship-to/DRAFTS.json`)
Check all 380 cases against v24 and the answers (Rule 134). At least: 10005907 (held on 26: release, no toast when the tax stays the same);
the tax-toast cases (S9-R4, S9-R5, new S9-N4); new S9-N5 (Change Customer shows no tax toast even when the tax changes: CHANGE any case that
expects one, NEW if none covers it); answer 4 changed to (b) (Sales Tax report keeps today's rows: invoice rows plus the row for an earlier
invoice with a credit applied or reversed in the period, which shows a blank Ship To; 10005760 and any case that says "invoice rows only" or
"no credit row" change). Ship To format: no quotes block; per-case record names (ST-…); exact permissions; one UI action per step (one field
per step); "Step N:" results; AUTOMATION last (`AUTOMATION: Not available on Build to test Yet - Last checked 12/8/2026` when runnable); no
case ids in tester text; no angle brackets; titles ≤ 80 chars, no semicolons. Also `ship-to/SHEET-ROW-UPDATES.json`: the PRD/tech-plan sheet
row 13 (credit rows on the Sales Tax report) now settles the other way (answer 4 (b): the tech plan's "credit rows" and the PRD agree on a
credit row, with a blank Ship To rather than the origin invoice's); give its new group, how settled, what changed, the two "if only" columns,
neutral wording. Any other sheet row v24 changes.

## Task 2 — Bill To (`bill-to/CASE-VERDICTS.json`, `bill-to/DRAFTS.json`)
Check all 372 cases against v27 and answers 29-30 (Rule 134). At least: the D8 cases with two or three customers (now A to Z: tighten);
10005911 and 10005912 (internal payer: new message I1 "[Name] is the Bill To for other customers or for open work orders or part sales. Remove
it as their Bill To before making it internal.", S15-R6); NEW for an open part sale (refused) and an invoiced work order only (allowed). Keep
their HOLD line (Story 15 ships with Internal Work Orders) unless v27 says otherwise. Our format as above with BT- record names and
`Last checked 12/8/2026`; Vladimir's cases change only the wrong words.

## Task 3 — anything still unclear (`QUESTIONS.md`)
Only if v24/v27 leave something unclear or differ from an answer. "None" is valid.

Self-check every draft: steps = result blocks, AUTOMATION last, title length, no bundled form steps, no blame words.
Final message under 250 words: both PRD versions and what changed; verdict counts per suite; sheet rows; questions; reading coverage.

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
