# Worker brief: Bill To, Nikola/Chris Slack answers + the PRD edit of 7 Dec 20:35Z (8 Dec 2026)

**You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything under /tmp. Outputs in build/founder-mode/bill-to/slack-2026-12-08/ (PRD copy and diff in sources/).

## Read first, in full (Rule 119; state reading coverage per file)
1. The token charter at the end of this brief; `build/LESSONS-REGISTER.md`.
2. `build/rules/RULES-61-96.md`: Rules 113, 114, 117 (14th-17th amendments), 134-138, 141, **143** (another person's case keeps its owner's
   format: the 25 cases created by user 2, Vladimir Tomovic, keep his layout and wording style; only the wrong words change). Rules 57/58 in
   `RULES-41-60.md`.
3. `PROJECT-STATE.md` (latest sections), `slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md` (the five points and Chris's answers, verbatim).
4. **The PRD now**: fetch Confluence page 1003585538 in full (Atlassian MCP `getConfluenceContent`, cloudId shopview.atlassian.net). Edited
   2026-12-07T20:35Z. Save it verbatim as `sources/CONFLUENCE-1003585538-v<N>-read-2026-12-08.md` (header: title, version, last modified,
   author) and diff it against `sources/CONFLUENCE-1003585538-v24-read-2026-12-02.md` → `sources/PRD-DIFF-v24-to-v<N>-2026-12-08.txt`. Read the
   new page and the diff in full; note which of the five points it writes in (D8, M7, S15, Credit Hold, Change link) and anything else changed.
5. Live cases `tms-live-2026-12-08.json` (366; `id` = TMS id; `created_by` 4 = ours, 2 = Vladimir). Our write format reference:
   `tms-2026-12-01/write_tms.py` (render), `currency-2026-12-07/NAMED-SET-2026-12-07.json` (draft schema example).

## Task — case verdicts and drafts (`CASE-VERDICTS.json`, `DRAFTS.json`)
Check every one of the 366 cases against the five answers and the new PRD version (Rule 134): CONFIRMED / CHANGE / RETIRE / NEW, one line of
reason with the source sentence. At least: every case that expects D8's text (now the first three names and "and N more"; add a case with
four or more dependents if none exists); every case that expects M7 or "Open Deposits" from the Reverse window when only a deposit is applied
(10000792, 10005480, any design case; now "Reverse the payment that applied it before reversing." and "Open Payments", which opens the
Payments tab of the invoice's Bill To; any attached picture showing the old M7 text must be named as outdated in the case or dropped);
making a payer internal (NEW case for the refusal message if none exists, using the PRD's text if the new version has it, else Chris's
Slack wording, which is a written PO decision); putting a payer on Credit Hold shows no warning (NEW only if no case covers it); the Change
link (expect CONFIRMED). Drafts in the schema of NAMED-SET-2026-12-07.json "new" entries (key, action create/update, tms_id, section_id,
title, preconditions[], steps[], expected[{step, results[]}], automation, refs, pictures). Our format for our cases: Bill To shape, no quotes
block, per-case record names (BT-…), exact permissions, ONE UI ACTION PER STEP (one field per step), "Step N:" results, AUTOMATION line last
(`AUTOMATION: Not available on Build to test Yet - Last checked 12/8/2026` when runnable), no case ids in tester text, no angle brackets,
titles ≤ 80 chars, no semicolons. For Vladimir's cases: change only the wrong words, keep his layout (say so per case). Check yourself:
steps = result blocks, AUTOMATION last, title length, no bundled form steps.

Also list (`QUESTIONS.md`) anything the new PRD leaves unclear or that differs from the Slack answers; "None" is valid.

Final message under 250 words: PRD version and changes; verdict counts (ours vs Vladimir's); new questions; reading coverage.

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
