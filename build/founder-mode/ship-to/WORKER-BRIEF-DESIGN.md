# Worker brief B: Ship To design drive and design cases (7 Dec 2026)

Read `INTAKE-2026-12-07.md` in this folder first. **You only READ, DRIVE and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or
any artifact (reading the design artifact is fine); no git add/commit/push; never read or print anything in /tmp. The coordinator reviews,
writes and commits. Worker A builds the PRD/ticket case library in parallel (`DRAFTS-LIBRARY-2026-12-07.json`, `sources/`); do not touch its
files. You own `design-2026-12-07/`, `DESIGN-DIVERGENCE-REGISTER.json` and every "Design:" case.

## Read first, in full (Rule 119; state your reading coverage at the end)
1. The token charter at the end of this brief (binds you); `build/LESSONS-REGISTER.md` (every row).
2. `build/rules/RULES-61-96.md`: Rules 117 (12th, 14th-17th amendments), 120, 124, 126, 130, 133, 135-138. `build/skills/21-DESIGN-DRIVE-PROTOCOL.md`
   in full (the gates, §4b visual inventory, §6b, §6d design-case checklist incl. lines 9 and 10).
3. Worked example of the same design tool and the same product area: `build/founder-mode/bill-to/design-2026-11-09/` (reading record, text
   and visual inventories, case plan, checklist) and the live Bill To "Design:" cases in
   `build/founder-mode/bill-to/tms-2026-12-01/live-cases-2026-12-01.json` (titles start "Design: ").
4. The PRD (for expected behaviour; the design never overrules it): Confluence 1044676610 "Ship To". If A has saved
   `sources/CONFLUENCE-1044676610-v21-read-2026-12-07.md`, read that; otherwise fetch the page in full yourself with the Atlassian MCP
   (`getConfluenceContent`, cloudId shopview.atlassian.net) and save it to `design-2026-12-07/PRD-v21-copy.md`.

## The design
https://claude.ai/artifact/HC9U71xpYkPs6MA1NbPunL , version 1796614122-dde8, 130 published files: `project/canvas.json`, `project/Main.dc.html`,
`project/about-tokens.dc.html` and 62 board files `project/*.dc.html` (address-*, asset-*, customer-*, dark-*, doc-*, ps-*, rd-*,
report-sales-tax, tax-*, wo-*), plus the tool's own `SKILL.md`, `index.html`, `artifact-type/**` (read SKILL.md and index.html; the
artifact-type runtime/i18n/css files are the design tool, classify them OUT-OF-SCOPE after checking they hold no Ship To content).
Download every project file and SKILL.md/index.html with the Artifact tool (`action: read`, `url`, `paths`, `out_dir` =
`design-2026-12-07/files`) and read every one. Then drive it per Skill 21 / Rules 120 and 124: open the canvas with Playwright (Chromium is
pre-installed; the anthropic-skills:artifact-emulator skill shows how to render a design-canvas artifact locally), reach every page and board
through the design's own navigation, click every clickable, hover every hover target, check light/dark and phone boards, and take your own
screenshots of each board/state into `design-2026-12-07/shots/` (these are the pictures the cases will attach). Run
`build/testing-tools/design_text_inventory.py` (zero unclassified: DATA / COVERED / OUT-OF-SCOPE / SPEC-CONFLICT / CASE-NEEDED) and write
the visual inventory (columns, icons, field order, buttons, colours, badges, sizes, tooltip positions, phone layout, dark mode, long-text
behaviour). Run PRD → design too (`build/testing-tools/spec_to_design_check.py` plus each window/menu/message's rows and buttons by hand).

## Design cases (folder "Founder Mode (September 2026) > Ship To > Design — how it looks")
Every look the design shows that a tester can check: one "Design: " case per behaviour (title ≤ 80 chars with the prefix, plain words), same
draft schema and case format as worker A (see `WORKER-BRIEF-LIBRARY.md` "Case format": Bill To live shape, per-case record names
"ST-D-<n> …", exact permissions, one action per step, "Step N:" bullets, no quotes / "References from Design" / "From:" lines,
`AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026`), pictures = your screenshot paths. Cover §6d's checklist in full,
including stress data (long names with and without spaces, special characters) wherever typed text shows and layout staying put when a list
opens/closes, sorts/filters or loads. Every design-vs-PRD difference: a row in `DESIGN-DIVERGENCE-REGISTER.json` with a PO question
(plain, neutral wording, never "wrong"/"stale"/blame) and a held "design version" case (`AUTOMATION: HOLD - waiting on the PO (design question)`).

## Output (inside build/founder-mode/ship-to/design-2026-12-07/ unless stated)
`files/` (every file read), `shots/`, `DESIGN-READING-RECORD.md` (per file: size, read 100%), `DESIGN-TEXT-INVENTORY.json/.md`,
`DESIGN-VISUAL-INVENTORY.md`, `DESIGN-CASE-CHECKLIST-2026-12-07.md` (every §6d line ticked or explained), `FLOWS.md` (each multi-step flow
clicked through, any not finished named), `PICTURE-MAP.json` (for each PRD story/requirement code, the screenshots a tester should see, so the
coordinator can attach them to A's cases), `../DRAFTS-DESIGN-2026-12-07.json`, `../DESIGN-DIVERGENCE-REGISTER.json`,
`../PO-QUESTIONS-DRAFT-B.md`. Final message under 300 words: boards driven, inventory counts (zero unclassified), design cases, divergences.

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
