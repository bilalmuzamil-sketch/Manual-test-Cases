# Worker brief: Bill To FULL source verification, 9 Dec 2026 (QA lead: "Full pass (Recommended)")

**You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything under /tmp. Work folder: `build/founder-mode/bill-to/verify-2026-12-09/` (below: VF). Your worker letter (A, B, C or D) is given in
your prompt; write only your own output files.

## Read first, in full (Rule 119; state reading coverage per file: path, size, lines, 100%)
1. The token charter at the end of this brief; `build/LESSONS-REGISTER.md`.
2. Rules (read each in its file): 57, 58 (`build/rules/RULES-41-60.md`); 113, 114, 117 (14th to 17th amendments), 122, 124, 126, 129, 130,
   133, 134, 135, 136, 137, 138, 141, 143, 144 (`build/rules/RULES-61-96.md`). Skills: `build/skills/IDEAL-TEST-CASE-STANDARD.md`;
   worker C also `build/skills/21-DESIGN-DRIVE-PROTOCOL.md` (whole); worker D also `build/skills/23-TECH-PLAN-VS-PRD-SHEET.md`.
3. Bill To history: `bill-to/PROJECT-STATE.md`, `bill-to/INTAKE-2026-11-09.md`, `bill-to/po-answers-2026-12-02/CHRIS-ANSWERS-2026-12-02.md`,
   `bill-to/slack-2026-12-08/NIKOLA-CHRIS-THREAD-2026-12-08.md`, `bill-to/DESIGN-DIVERGENCE-REGISTER.json`, `bill-to/BILL-TO-SETUP-FILE.md`.
4. **Sources (every one in full, whatever your scope; Rule 119):**
   - PRD: `bill-to/sources/CONFLUENCE-1003585538-v27-read-2026-12-08.md` (v27 = current, checked 9 Dec).
   - Jira: `bill-to/sources/JIRA-SV-12289-tickets-2026-12-09.md` (epic, 19 stories, 10 verification tasks, comments; read 9 Dec).
   - Tech plan: `bill-to/sources/TECH-PLAN-Bill-To-2026-12-09.md` (rev 4, 24/27 Nov, built on PRD v18; identical to the 1 Dec copy).
   - Design (current version 1796737277-68ef; all 8 boards and canvas byte-identical to these copies): `VF/design-current/project/*.dc.html`,
     `canvas.json`, `shots/` (150 pictures). Earlier design work: `bill-to/design-2026-11-09/` (text and visual inventories, checklist,
     spec-to-design) and `bill-to/currency-2026-12-07/CURRENCY-CHECK-2026-12-07.md` (design changes of 2 Dec).
5. Live cases: `VF/tms-live-2026-12-09.json` (375 cases, every field, with `folder_path`; created_by 4 = ours, 2 = Vladimir Tomovic). Draft
   schema example: `bill-to/slack-2026-12-08/DRAFTS.json` ("new" list: key, action, tms_id, section_id, owner_format, title, preconditions,
   steps, expected [{step, results}], automation, refs, pictures, held, hold_reason, basis).

## Scope per worker
- **A** behaviour cases in these folders: Saved default Bill To on the customer page; Bill Invoices To in New Customer and Edit Customer;
  Bill To on the work order and part sale Customer card; Authorizer list when someone else pays; Change Customer with a Bill To; Locked Bill
  To - invoiced and deposits; Deleting a customer that pays for others; Asset Work Orders tab - whole history and Customer filter; Work Order
  Log; Held on Internal Work Orders - 26.50.0; What must not change; Release day.
  Special: the 11 cases in "Held on Internal Work Orders - 26.50.0" say "HOLD - runs only when Internal Work Orders ships with Bill To (Story
  15 is deferred otherwise)". Fact (Slack #release-comms-26-50-0): Internal Work Orders ships on its own in release 26.50.0 on 10 Dec 2026,
  before Bill To. Read what PRD v27 says about Story 15 and decide from the PRD whether the hold reason must change and to what (and whether
  the cases stay held). If the PRD does not settle it, raise it in QUESTIONS and keep the hold.
- **B** behaviour cases in: Invoicing to the Bill To; Customer, Bill To and Remit Payment To on invoices and estimates; Reverse and invoice
  again; QuickBooks sync; Receivables follow the Bill To; Invoice email to the Bill To; Customer portal; API - Public API Bill To on work
  orders and invoices; IBS and invoice export; Totals and balances follow the Bill To; AccountingHub.
- **C** the 82 cases in "Design — how it looks", AND the design completeness gates on the current design (Rules 124/126/130/133,
  skill 21): text inventory (every on-screen text in the 8 boards classified: DATA / COVERED / OUT-OF-SCOPE / SPEC-CONFLICT / CASE-NEEDED, zero
  unclassified), visual inventory, PRD → design check, design-case checklist §6d with every line ticked, lessons-register rows applied. Missing
  design cases are NEW "Design: " cases (pictures from `shots/`).
- **D** the tech plan against PRD v27 and our cases (Rule 144, skill 23): every place the plan describes behaviour differently from v27, or
  covers a detail v27 does not mention (findings table TP-01.., quoting both sides word for word with their places), each with: how it is
  settled (PRD clear → cases follow the PRD and a PO question is still listed; earlier answer settles it; plan detail the PRD is silent on →
  case follows the plan), the cases affected (TMS ids), CHANGE/NEW drafts for those cases, and the sheet rows (Skill 23 columns, neutral
  wording). Behaviour that only a developer can see (code, database, logs) is listed, not drafted.

## For every case in your scope (Rule 134)
Verdict CONFIRMED / CHANGE / RETIRE / NEW against PRD v27, every ticket, the design and the tech plan, with the reason and the source places.
CHANGE = rewrite the whole case top to bottom (title, preconditions, steps, results, refs, pictures, automation). Keep everything that is
still right; never invent behaviour (Rule 57); a source that is unclear → QUESTIONS, never the build. Vladimir's 25 cases (created_by 2):
change only the wrong words, keep his layout (Rule 143). Our format (Bill To suite): no quotes block, no "References from Design" block;
per-case record names (BT-…), exact permissions in the sign-in line; plain precondition bullets; one UI action per step (one field per step);
one "Step N:" block per step; no case ids in tester text; no angle brackets; titles ≤ 80 chars, no semicolons, design titles start "Design: ";
AUTOMATION last, `AUTOMATION: Not available on Build to test Yet - Last checked 12/9/2026` when runnable, else the case's HOLD line;
"Attached pictures" stay as they are unless the picture changed (give file names from `shots/`). Split only under Rule 136. Every precondition
needed (Rule 137). Comparisons name identical conditions (Rule 141).

## Outputs (in VF, your letter X)
- `VERDICTS-X.json`: one row per case in scope: {tms_id, title, verdict, reason, source_places}.
- `DRAFTS-X.json`: {"new":[…]} in the schema above, action "update" (with tms_id, section_id) or "create" (with folder_path).
- `QUESTIONS-X.md`: only real PO questions (plain words, the two sides quoted, your recommended answer). "None" is valid.
- D also: `TECH-PLAN-FINDINGS.md` and `SHEET-ROWS.json`. C also: `DESIGN-GATES.md` (each gate with counts and proof) and the inventories.
Self-check every draft: steps = result blocks, AUTOMATION last, title length, no bundled form steps, no blame words.
Final message under 250 words: verdict counts, drafts, questions, reading coverage.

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
