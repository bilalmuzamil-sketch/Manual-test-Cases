# Worker brief: review Vladimir's Bill To cases in TMS against every current source (1 Dec 2026)

## Why (QA lead, 1 Dec 2026, verbatim)
*"If there is something from his way of creating the test cases which you could learn and he made better we may adopt but after my
permission and something which he messed up we need to override that and make it better (make sure that in an attempt to making
something better we do not break anything) and if we have any questions for the PO who is Chris Ward please draft the questions as you
always do. … We can override where Vlad is outdated/mistaken specially now we have the tech plan too, and where you update correct
something which Vlad created I would need the google doc to tell Vlad where he was wrong and what I updated and based on what. Also if
there is something to learn from Vlad from the test cases he created/updated we should adopt that - knowing the reason that the test
cases should be authentic and easily runnable by a manual QA tester."*
Also: in TMS the cases carry NO "Exact quotes from the source" and NO "References from Design" sections (QA lead, 1 Dec); every case,
corrected or not, gets its design pictures (QA lead, 1 Dec: "please keep the pictures there. Because I am the tester of this feature").

Context: TMS (tms.shopview.com) replaced TestRail (Rule 142). Vladimir Tomovic reworked every Bill To case in TMS on 27 Nov 2026 against
PRD v18 (TMS folder 10000025 "Bill To", 231 live cases, run 36 "Bill To - Execution", 0 results anywhere). The PRD is now v21 (30 Nov).

**You only READ and DRAFT. No writes to TMS, TestRail, Jira, Slack, Google or any artifact; no git add/commit/push; never read or print
anything in /tmp.**

## Read first, in full
1. `build/skills/TOKEN-DISCIPLINE-CHARTER.md` (twelve clauses; clause 12: quality is never the thing cut).
2. `build/LESSONS-REGISTER.md` (every row).
3. `build/rules/RULES-61-96.md`: Rules 57, 58, 113, 114, 117 (all amendments; the 14th sets the case format; the 15th bans the "mark this
   test Blocked" line; the 16th: this suite in TMS has NO quotes/design-reference sections, so Expected Result ends with only the
   AUTOMATION line), 126, 130, 133, 134, 135, 136, 137, 138, 141, 142; `build/skills/IDEAL-TEST-CASE-STANDARD.md`.
4. Sources: PRD v21 `build/founder-mode/bill-to/sources/CONFLUENCE-1003585538-read-2026-12-01.md` (read in full; its §9 change log
   too); `sources/PRD-DIFF-2026-11-14-to-2026-12-01.txt`; tech plan `sources/TECH-PLAN-Bill-To-2026-12-01.md` (rev 4, written against
   PRD v18) together with its digest `currency-2026-12-01/TECH-PLAN-DIGEST.md` (CONFIRM/ADD/DIVERGE per statement; the PRD wins where
   they differ); tickets `sources/JIRA-SV-12289-tickets-2026-12-01.md` and `sources/STORIES-VS-PRD-v21-2026-12-01.txt` (stories lag the
   PRD; the PRD wins); design `design-2026-12-01/DESIGN-VERSION-CHECK-1796113750-b233.md`, `design-2026-12-01/PICTURES-TRANSCRIBED-2026-12-01.md`,
   boards `design-2026-12-01/files/project/*.dc.html` (p4, p5, cover) and `design-2026-11-09/files/project/*.dc.html` (p1, p2, p3, p6, p7
   unchanged), pictures in `design-2026-11-09/files/project/shots/` and `design-2026-12-01/files/project/shots/`; open PO questions
   `currency-2026-12-01/PO-QUESTIONS-DRAFT-2026-12-01.md` and the Bill To row of `build/PO-QUESTIONS-OPEN.md`.
5. The cases: `build/founder-mode/bill-to/tms-2026-12-01/live-cases-2026-12-01.json` (full live text of all 231, plus
   `our_last_version` = what we had before Vladimir's edit, for 204 of them). Read ONLY your own batch in full (every field of every case).

## What to decide for EVERY case in your batch
- **KEEP** — right against PRD v21, the design, the tech plan and the tickets, runnable by a manual tester in the product UI alone, and
  within our standard. No change.
- **CORRECT** — out of date (PRD v19-v21, design 19/25 Nov, tech plan), mistaken (expectation not in or against a source, wrong label,
  wrong order, missing step a tester needs, untestable instruction), or breaks a rule above (e.g. the banned "mark the test Blocked" line,
  two actions in one step, a precondition record the test itself changes but does not create, a vague look word). Draft the FULL new
  case (title, preconditions, steps, expected), changing only what must change and **keeping everything Vladimir got right, including his
  concrete record names** unless a rule forbids them. Never break what works: re-read your draft against the source before keeping it.
- **RETIRE** — the behaviour is in no current source; quote the sentence that removed it.
- Plus **NEW** cases for anything in your scope a source requires and no live case covers: every PRD v21 requirement code, message (§8)
  and release-day item; every tech-plan ADD item a manual tester can set up (digest §3/§4); every design behaviour; and the coverage that
  existed in our own earlier library (`build/founder-mode/bill-to/authoring/proposals.json`, 383 cases) that Vladimir removed without a
  source reason — list such losses explicitly.

For every CORRECT/RETIRE/NEW, write a **doc row for Vladimir**: case id + link + title; what was wrong (plain words); what we changed;
based on what (document, version, section/code, and the exact sentence quoted). These rows become the Google Doc the QA lead sends him.

## Learn from Vladimir
List every practice in his cases that is better for a manual tester than ours (e.g. concrete record names such as "BT-S1-1 Payer", a check
of where a field sits, how he groups checks), each with an example case, why it helps, and which of our rules it would touch. These are
PROPOSALS for the QA lead's permission; do not apply a practice that conflicts with a rule. Also list his practices that hurt
(with examples).

## Format of every drafted case (TMS, Bill To)
Rule 117 14th amendment: plain title ≤ 80 characters, no semicolons ("Design: " prefix for design cases); Preconditions = short plain
bullets in setup order ("Sign in as …", "Have a …"), only what the steps need, records created fresh for this test (Rule 137); numbered
Steps, one UI action each (135); Expected Result = "Step N:" then bullets for every step; then a blank line and the AUTOMATION line
(`AUTOMATION: Not available on Build to test Yet - Last checked 12/1/2026`, or `AUTOMATION: HOLD - <plain reason>` for a case held on a
PO question or a release). No quotes section, no design-reference section, no "mark this test Blocked" line, no case ids in tester text.
Rule 141 for any before/after or date case. refs = ticket + requirement codes, like his (`SV-12303 (S1-R1 S1-R2)`).

## Batches (each worker reads and writes only its own)
- **A:** folders Saved default Bill To on the customer page · Bill Invoices To in New Customer and Edit Customer · Bill To on the work order
  and part sale Customer card · Authorizer list when someone else pays · Locked Bill To - invoiced and deposits · Change Customer with a
  Bill To · Invoicing to the Bill To · Totals and balances follow the Bill To · Internal and No Charge work orders (113 cases; PRD
  Stories 1-7, 15).
- **B:** folders Customer, Bill To and Remit Payment To on invoices and estimates · Invoice email to the Bill To · Receivables follow the Bill
  To · Reverse and invoice again · Deleting a customer that pays for others · Work Order Log · Asset Work Orders tab - whole history and
  Customer filter · Customer portal · QuickBooks sync · AccountingHub · IBS and invoice export · API - Public API Bill To on work orders and
  invoices · Release day · What must not change (118 cases; PRD Stories 8-14, 16-19, release day, invariants).
- **C:** design. (1) The design's look has NO cases in TMS (Vladimir's folders hold no "Design — how it looks"); draft the design cases the
  current design needs (Rules 126, 130, 133 and the checklist in `build/skills/21-DESIGN-DRIVE-PROTOCOL.md` §6d), reusing our earlier 108
  design cases in `authoring/proposals.json` where still right (design pages 1-3, 6, 7 are byte-identical; 4 and 5 changed) and the two
  held design-version cases for questions 18 and 19. (2) For EVERY one of the 231 live cases and every new case: the list of design
  pictures (file names under the two shots folders, current versions only; no superseded page 4 `after-p4-*` picture) a tester should see
  beside it, or "none fits" with the reason.

## Output (in build/founder-mode/bill-to/tms-2026-12-01/)
- `REVIEW-<A|B|C>.json`: one row per case: tms id, link, title, verdict (KEEP/CORRECT/RETIRE/NEW), the drafted fields for CORRECT/NEW
  (title, preconditions, steps, expected, refs, automation line, folder), the doc row (wrong / changed / based on, with the quote), and
  (C) the picture list per case id.
- `LEARN-<A|B|C>.md`: practices to adopt (proposals) and practices that hurt, with examples.
- `PO-<A|B|C>.md`: new questions for Chris Ward in the sheet's format (topic, question with (a)/(b)/(c) and our suggestion, what we know,
  where we found it), only where two sources disagree or a source is silent on something a tester must judge; check first that the
  question is not already open (16, 17, 18, 19 and the digest's open items).
- Gates on your drafts: no banned line; one action per step; every step has a "Step N:" result; title ≤ 80; every NEW/CORRECT case names
  its source. Self-check 5 of your drafts end to end as a manual tester would.
Final reply (short): counts KEEP/CORRECT/RETIRE/NEW, the main kinds of correction, learnings count, new PO questions count.
