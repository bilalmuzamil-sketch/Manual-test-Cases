# Worker brief A: Ship To case library from the PRD and the tickets (7 Dec 2026)

Read `INTAKE-2026-12-07.md` in this folder first. **You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any
artifact; no git add/commit/push; never read or print anything in /tmp. The coordinator reviews, writes to TMS and commits. Worker B drives
the design in parallel in `design-2026-12-07/` and owns that folder, `DESIGN-DIVERGENCE-REGISTER.json` and every "Design:" case; do not
touch them. You may read B's files when they exist, for the screen's own labels only.

## Read first, in full (Rule 119; state your reading coverage per file at the end)
1. The token charter at the end of this brief (binds you) and `build/LESSONS-REGISTER.md` (every row).
2. `build/rules/RULES-61-96.md`: Rules 57, 58, 96 (only for "as today" sentences), 113, 114, 116, 117 (14th-17th amendments), 129, 130,
   134-138, 141, 144. `build/skills/IDEAL-TEST-CASE-STANDARD.md`.
3. **The PRD**: fetch Confluence page 1044676610 in full with the Atlassian MCP (`getConfluenceContent`, cloudId shopview.atlassian.net,
   full body). Save it verbatim as `sources/CONFLUENCE-1044676610-v21-read-2026-12-07.md` with a header (title, version, last modified, author)
   and read every line. If the version is no longer 21, say so at the top of your report and use the newer one.
4. **The tickets**: epic SV-13430, stories SV-13627..SV-13641, verification tasks SV-13851..SV-13858 and the linked SV-2353, SV-5196,
   SV-5402, SV-5610, SV-7825, SV-13523, each in full (description; comments where present). Save as `sources/JIRA-SV-13430-tickets-2026-12-07.md`.
   Compare each story with its PRD story; list every difference (latest wins, Rule 32; a real conflict is a PO question). The verification
   tasks quote tech-plan decisions and checks; where one states a behaviour the PRD does not, or differs from it, make a PO question
   (Rule 144) and note it for the later tech-plan sheet; cases follow a clear PRD.
5. The Bill To suite this builds on, for shape and naming: live cases `build/founder-mode/bill-to/tms-2026-12-01/live-cases-2026-12-01.json`
   (read 10 cases in full first) and `build/founder-mode/bill-to/BILL-TO-SETUP-FILE.md`. Recipes: `build/APP-ACTIONS-PLAYBOOK.md`
   (customers, assets, work orders, part sales, taxes, invoices, printing, QuickBooks, AccountingHub, customer portal, Public API).
   Do not duplicate a Bill To behaviour already tested there unless Ship To changes it.

## Case format (copy the live Bill To shape exactly)
Draft schema = `build/founder-mode/bill-to/tms-2026-12-01/FINAL-DRAFTS.json` entries: key ("ST-S1-01" …), action "create", tms_id null,
folder_path ("Founder Mode (September 2026) > Ship To > <story folder name>"), title, preconditions[], steps[], expected[{step, results[]}],
automation, refs, pictures (repo paths of design pictures, [] if none; B will add design pictures later, you may leave []), held (bool),
hold_reason. Title plain, ≤ 80 chars, no semicolons, the screen's own words. Preconditions = short plain bullets in setup order: "Sign in as a
user whose role has '<exact permissions the steps need>'" (Rule 117, 17th), "Use a …", "Have a customer created for this test, "ST-S1-1 Shop"
…" (every record a unique per-case name with the ST-<story>-<n> prefix), "Make sure …" only for shared settings; data a case changes is
created fresh (Rule 137); no {placeholders}, no "For example:", no "mark this test Blocked" line, no case ids in tester text, no case mentions
another. Steps: one UI action each (Rule 135). Expected: one block per step, "Step N:" results as one-fact bullets with exact words, amounts
with arithmetic (Rule 116). **No quotes section, no "References from Design", no "From:" lines.** automation = exactly
`AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026` for a runnable case, or `AUTOMATION: HOLD - <plain reason>`
(e.g. `AUTOMATION: HOLD - waiting on the PO (question N)`). refs = "SV-136xx (S3-R1 S3-R2)" like Bill To. Rule 141 for every before/after,
release-day or date case. Split per Rule 136. Folders: one per PRD story, plain names; "Public API" for API cases; "Release day and what
must not change" if needed; never a "Design — how it looks" folder (B owns it).

## Coverage
Every requirement code (R, N, E …), every Error Handling paragraph, every User Feedback/message row word for word with its trigger, every
testable Key Decision, Terminology rules that change behaviour, state tables, release-day rules; each surface (customer page, New/Edit
Customer, Add/Edit Address window, Ship To picker and copy from another customer, asset pages, work order and part sale Customer card, one-off
addresses, tax on an address and the document's tax, editing/deleting a saved address that documents use, printed documents legacy and
modern, Work Order Log, Sales Tax report, QuickBooks, AccountingHub, customer portal, Public API); exact numbers wherever tax or money appears
(Rule 116); every "as today"/"unchanged" sentence a tester can see. Things a tester cannot force: keep the case, `AUTOMATION: HOLD - <reason>`,
list them in the report.

## Output (inside build/founder-mode/ship-to/)
`sources/` (PRD and tickets as above); `DRAFTS-LIBRARY-2026-12-07.json` (list of drafts); `CODE-COVERAGE-2026-12-07.md` (every PRD code →
draft keys, or not testable by hand with reason); `PO-QUESTIONS-DRAFT-A.md` (plain questions for Chris Ward: what is unclear, why it matters,
what each answer would mean, held draft keys; story-vs-PRD and verification-task-vs-PRD differences included; never "wrong"/"stale"/blame
wording); `TICKET-LEDGER.json` (every ticket under SV-13430 and the linked ones: updated, summary, type, outcome NEW-CASES/COVERED/NO-CASE/ASKED,
draft keys, note); `SETUP-NOTES.md` (how to create each kind of record a tester needs). Self-check before you finish: every draft has
steps = expected blocks, AUTOMATION exactly once and last, title ≤ 80, no banned text. Final message under 300 words: counts per folder,
held, questions, reading coverage.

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
