# Worker brief: PO and Receiving case drafting (21 Dec 2026)

Feature squad **PO and Receiving** = "Fast, Flexible Purchase Orders and Receiving", epic SV-13714, PRD Confluence 943128585 **v146**
("Draft v1.3", 20 Dec 2026, PO Ammar Mughamis). Project type: **V2 / upgrade** of today's purchase orders and receiving. No QA build exists
(case writing only, no live-app runs). No tech plan yet. Everything lives in `build/po-receiving/` (call it HERE below).

**You only READ and DRAFT.** No writes to TMS, TestRail, Jira, Slack, Confluence, Google or any artifact; no git add/commit/push; never read
or print anything in /tmp. Other workers draft other stories in parallel into their own files in `HERE/drafts/`; touch only your own files.
The coordinator merges, reviews, runs the gates, writes to TMS and commits.

## Your scope
See "YOUR ASSIGNMENT" at the very end of this brief (worker id, stories/ids, source line ranges, output file names).

## Read first, in full (Rule 119; state your reading coverage per file, with line ranges, at the end)
1. The token charter below (binds you) and `build/LESSONS-REGISTER.md` (every row; apply each).
2. `build/rules/RULES-61-96.md`: read Rules 57, 58, 96, 114, 116, 117 (the 14th, 15th, 16th and 17th amendments), 130, 134-138, 141, 144,
   147 (with its 18 Dec amendment: checks 6 and 7), 149, 151, 152. Use `grep -n` to find each rule's start, then read it whole with bounded
   `sed -n`. Also `build/skills/IDEAL-TEST-CASE-STANDARD.md`.
3. `HERE/INTAKE-2026-12-21.md` and `HERE/PROJECT-STATE.md` (the QA lead's answers: no quotes block; state check from the requirements only).
4. **Your requirements, in full:** your stories' blocks in `HERE/requirements/RQ-part*.md` (each id: verbatim PRD text, testable behaviours,
   labels, data, "as today" sentences, timing/failure notes, unclear points). Also the file's context section (terminology, screens, key
   decisions, "Changes from today") and its open-points section for your stories. Check anything doubtful against the PRD itself in
   `HERE/sources/split/PRD-part*.md` (the source; the RQ file is our extract). Read the PRD's §8 User Feedback rows (RQ-part3 §3) and cover
   every row whose trigger is in your stories, word for word.
5. `HERE/requirements/REVIEW-DECISIONS-digest.md`: grep for your story numbers and ids; read every hit's block. Where a review answer and
   PRD v146 differ, **PRD v146 wins** (it is newer); note the difference in your questions file only if it is a real conflict.
6. `HERE/v1-baseline/V1-BASELINE.md` (today's behaviour, for "as today" steps and labels; code is evidence, never the expected result) and the
   INVARIANTS.md rows whose "Why" names your stories (worker W8 writes the dedicated "must not change" cases; you still check, inside your
   own cases, every "as today" sentence of your stories that a tester can see when it sits on the same screen as a change).
7. Design (labels and pictures only; the PRD decides expected behaviour, Rule 57): `HERE/design-2026-12-21/FLOWS.md` (board titles carry the
   PRD ids, e.g. "(S1-R29)"; grep your ids), `HERE/design-2026-12-21/work/captions.md` and `HERE/design-2026-12-21/DESIGN-VS-PRD.md` (grep
   your ids). Screenshots are `HERE/design-2026-12-21/shots/*.png`; put the 1-3 most relevant repo paths in each draft's `pictures`.
   Where the design differs from the PRD, follow the PRD; worker W9 owns the design differences and "Design:" cases.
8. Today's screens and recipes for setup steps: `build/APP-ACTIONS-PLAYBOOK.md` (grep: purchase order, receive, vendor invoice, Tasks,
   Accept Delivery, QuickBooks, Accounting Hub, permissions). Shape reference: 5 drafts from
   `build/founder-mode/ship-to/DRAFTS-LIBRARY-2026-12-07.json` (read them with a small python print, not whole).

## Case format (the QA lead's pattern; Rule 117 14th-17th amendments)
Write a JSON list; each draft:
`{"key": "PR-S1-01", "action": "create", "tms_id": null, "folder_path": "PO and Receiving > <folder>", "title": "...",
"preconditions": [...], "steps": [...], "expected": [{"step": 1, "results": ["..."]}, ...], "automation": "...",
"refs": "SV-13715 (S1-R1 S1-R45)", "pictures": ["build/po-receiving/design-2026-12-21/shots/....png"], "held": false, "hold_reason": "",
"basis": ["S1-R1", "S1-R45"], "no_manual": false}`
- **Folders** (use exactly these names): one per PRD story, the story's own title: "Gather and follow parts needs", "Order work-order parts
  and inventory", "Obtain and share the PO reference", "Hold estimates and confirm actual placement", "Correct preparation and resolve actual
  commitments", "Receive actual quantities in one flow", "Track delivery problems and corrections", "Receive when a packing slip comes before
  the vendor invoice", "Price parts at receipt and complete missing costs", "Enter vendor and carrier freight on Receive", "Show work-order
  freight and vendor extras", "Open Receive Parts from Waiting On Parts", "Keep one vendor invoice across POs", "Keep confirmed alternate part
  numbers searchable", "Find POs and trace purchasing history", "Preserve page permissions and financial visibility", "Keep QuickBooks bills
  complete and recoverable", "Keep Accounting Hub bills and credits aligned", "Expose truthful vendor invoice line destinations". Plus
  "What must not change" (W8 only), "Design — how it looks" (W9 only) and **"To be Run On Staging"** (Rule 151: a case that needs a PO,
  vendor invoice or other record made **before the release** — e.g. legacy POs, release-day rules — goes there; its preconditions say the
  record is created on staging before the feature is deployed there; a before/after case names staging for both sides, Rule 149).
- **Title**: plain words a manual tester understands, the screen's own labels, one behaviour, at most 80 characters, no semicolons, no ids.
- **Preconditions**: short plain bullets in setup order, only what the steps need: "Sign in as a user whose role has '<exact permissions>'"
  using the PRD's permission names (e.g. 'Vendor and order management → View', 'Vendor and order management → Create & Edit', 'Part Library
  and Inventory → Create & Edit', 'See Financial Data', 'Work order lines → Create & Edit', 'Settings → App Settings'); "Work at a location
  …"; "Have a vendor created for this test, "PR-S6-3 Vendor" …"; "Have a work order created for this test, with …". **Every record gets a
  unique per-case name** with your key's prefix ("PR-S6-3 Vendor", "PR-S6-3 Brake Pad", PO/WO numbers are app-assigned so describe them by
  what they hold). Data a case changes is created fresh for that case (Rule 137); a shared setting is a "Make sure …" bullet (e.g. "Make sure
  Settings → Work Orders → 'Require Ordering Parts' is on."). Give every money/quantity value (cost $40.00, quantity 3). No {placeholders},
  no "For example:", no "Scenario:", **no "mark this test Blocked" line of any kind**, no case keys/ids, no case mentions another case, no
  "ask your QA lead".
- **Steps**: numbered, one UI action each (Rule 135), the screen's own labels in double quotes, from the prepared state.
- **Expected**: one block per step ("step": N), each result one plain fact a tester SEES, exact on-screen words in quotes; money with the
  arithmetic shown (Rule 116: e.g. "Total Cost reads $120.00 (3 × $40.00)"); every "does not appear" result paired with a visible control.
- **No quotes section, no "From:" lines, no "References from Design"** (QA lead's answer for this suite).
- **automation** = exactly `AUTOMATION: Not available on Build to test Yet - Last checked 12/21/2026` for a runnable case, or
  `AUTOMATION: HOLD - waiting on the PO (question <your worker id>-Q<n>)` when held, or `AUTOMATION: HOLD - <plain reason>` when a tester
  cannot do it by hand (keep the case; also set no_manual true and say why in hold_reason).
- **refs**: the story's ticket and the ids: S1 SV-13715, S2 SV-13716, S3 SV-6941, S4 SV-13717, S5 SV-13718, S6 SV-13719, S7 SV-13720,
  S8 SV-13721, S9 SV-13722, S10 SV-13723, S11 SV-13724, S12 SV-13725, S13 SV-13726, S14 SV-13727, S15 SV-13728, S16 SV-13729,
  S17 SV-13730, S18 SV-13731, S19 SV-13732 (check each against the RQ file's story header and use what it says if it differs).
- **Split** per Rule 136 (2-5 cases when each part is a different behaviour and runnable alone; never when a later step checks an earlier
  step's effect). Keep cases short but runnable.

## Coverage you must reach for your stories
- Every requirement id (R, N, E, and any other letter) → at least one draft, or "not testable by hand" with a plain reason. Every
  Error Handling paragraph, every message/toast/tooltip/confirmation word for word with its trigger, every state table row, every testable
  key decision and terminology rule, every "as today" sentence a tester can see on a changed screen.
- **Rule 116** wherever a number shows: exact values from given inputs (cost, sell price, margin, quantities, freight split, Average Cost,
  totals, vendor invoice totals, printed total vs location share), rounding, zero and empty values, credits and reversals, parity between
  every surface showing the same figure.
- **Rule 147 zero-leak checks**, for every changed flow in your stories: (1) save with nothing changed; (2) a way back for every one-way change
  (cancel, undo placement, discard draft, delete, correction); (3) each new status/badge seen on every surface that shows it (Tasks tabs, PO
  list, PO detail, work order, part sale, vendor invoice list/page, history); (4) "unchanged" checked in the new states; (5) a PRD decision
  that conflicts with a requirement → PO question; (6) **timing on one page**: act before a save finishes, confirm a dialog during a save,
  double-click a save/order/receive button, pick twice; (7) **no silent failure**: every action that saves has a failure case with the PRD's
  own failure message (the PRD replaced "Try again." text with a Try Again button in v0.81 — follow v146).
- **Rule 141**: every before/after or "must not change" comparison names identical conditions for both sides; dates name the time zone.
- **State check (Rule 152, answered "from the requirements only")**: check from the PRD that each step is allowed in the record's state;
  where the PRD does not say, raise a PO question rather than assume.
- Ambiguous or conflicting PRD text → hold the case (held true, hold_reason, HOLD line) and write the question. Never resolve it from the
  design, the code or production.

## Output (in HERE/drafts/, names from YOUR ASSIGNMENT)
1. `DRAFTS-<id>-2026-12-21.json` — the list of drafts.
2. `CODE-COVERAGE-<id>.md` — every requirement id in your scope → draft keys, or "not testable by hand: <reason>"; every §8 row in scope →
   draft key; every "as today" sentence in scope → draft key or "W8 (INV-nn)".
3. `PO-QUESTIONS-<id>.md` — numbered <id>-Q1, <id>-Q2 …: for Ammar Mughamis, plain neutral words (never "wrong", "stale", "mistake" or blame):
   what is unclear (quote the PRD id and words), why it matters to a tester, what each answer would mean (a/b/c), held draft keys, and a
   recommended answer with its reason.
4. `SETUP-NOTES-<id>.md` — how a tester creates each kind of record your cases need (from the playbook and the PRD), plus anything only
   possible on staging.
5. `PATH-MAP-<id>.md` — for each changed flow in your stories, every dialog/confirmation/menu on it (from the PRD and FLOWS.md) and the draft
   keys that open it, confirm it and cancel it.

**Self-check before you finish** (script it): every draft has as many expected blocks as steps, numbered 1..n; automation present once;
title ≤ 80 chars, no ";"; no banned text (placeholders in {}, "For example:", "Scenario:", "Blocked", "setup not done", "ask your", case
keys or C-ids in tester text); every record name in preconditions carries the case's own prefix; every id in scope covered. Then run
`python3 build/testing-tools/tester_readiness_check.py` is NOT for you (the coordinator runs it on the merged set).

**Final message, under 300 words:** drafts per folder, held count, questions count, ids not testable by hand, reading coverage.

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
