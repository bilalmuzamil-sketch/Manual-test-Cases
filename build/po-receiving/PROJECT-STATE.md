# PO and Receiving (Fast, Flexible Purchase Orders and Receiving): project state

- **29 Dec 2026, 18:13 UTC:** scheduled midday receipt done on staging: PO I2-1731 received on vendor invoice PR-INV-36-C (Date Received and Invoice Date Dec 29, 2026, Due Date Jan 5, 2027); picture added to 10007583 (`tms-2026-12-29d/`, version 7, run 99 still 1,611, only that entry changed). Do not edit PR-INV-36-C.
- **29 Dec 2026, 15:05 UTC, ELEVENTH LIST IN TMS** (`tms-2026-12-29c/`; QA lead: "Yes, do both for PO and Receiving"): 8 new tests (10008794 to 10008801) and 10008789 corrected; run 99 = 1,611, TMS 1,647.
- **29 Dec 2026, 14:55 UTC, eleventh list drafted:** Ammar answered 157 and 158 (PRD items 154, 155; `prd-comments-2026-12-29/`). 8 new tests and 1 correction of 10008789 (columns of Inventory Value) in `eleventh-list-2026-12-29/ELEVENTH-LIST.json`; no existing test contradicts them. WAITS for the QA lead's yes. All 279 answers' notes compared with our saved records: all saved (Rule 165).
- **29 Dec 2026, 11:20 UTC, TENTH LIST IN TMS** (`tms-2026-12-29b/`, list `tenth-list-2026-12-29/TENTH-LIST.json`; on top of the ninth list): 11 tests corrected, 1 new (PR-N10-1-01, 10008793), and QuickBooks "before" pictures of 4 bills on 10007422, 10007486 and 10007487 (`staging-qb-2026-12-29/`). TMS now 1,639 tests, run 99 = 1,603, no result yet. Still to do: the scheduled staging receipt for test 10007583 (29 Dec 18:10 UTC).
- **29 Dec 2026, 10:51 UTC: questions 157 and 158 sent to Ammar** (page and direct message); seven of the nine were already settled: `questions-2026-12-29/WHY-NOT-ASKED.md` (11 tests to correct and 1 new test, WAITS for the QA lead's yes). The check now runs every 3 hours, PO and Receiving only (`watch.sh`, scheduled task trig_01NwuUJz974nHUmkTpdiBpqA).
- **29 Dec 2026, 10:30 UTC, NINTH LIST IN TMS** (`tms-2026-12-29/`): 197 removed (each checked by an independent reviewer), 378 corrected, 121 added, 76 moved; every test is in the folder of its story, 26 in the new folder "On hold - waiting for SV-14295" (10000268). TMS now 1,638 tests, run 99 = 1,602 (36 developer/API ones left out), no result yet; 29 in the run wait for SV-14295. Photographs before/after: only our changes. List with links: `ninth-list-2026-12-29/PO-and-Receiving-test-changes-2026-12-29.xlsx`. Staging "before" records of 29 Dec attached to 10006621, 10008792, 10007601, 10007618. STILL TO DO on staging: receive PO I2-1731 as PR-INV-36-C today 18:05-18:55 UTC (scheduled), picture into 10007583; QuickBooks "STAGING Canada" pictures for 10007422 and the PRS17-19-LEGACY test.

- **29 Dec 2026, 10:45 UTC: QA lead said YES to all three** ("Yes, do all three for PO and Receiving. But all the test cases should be in their relevant folders"): remove the 198, correct, add the 112. Work folder `ninth-list-2026-12-29/` (WORK.json = what each test needs, BRIEF.md, 9 writers G1-G9 -> out/; then an independent check of every removal, gate, TMS write with Rules 138/142/161/34/140). Folder moves are part of it; the 31 tests on hold for SV-14295 go to a folder of their own.

- **29 Dec 2026, 10:00 UTC, SIZE REVIEW DONE** (`size-review-2026-12-29/SIZE-REVIEW.md`): 198 of 1,714 tests can go, 1,516 stay, 214 have a confirmed mistake (19 already fixed in the eighth list), 112 of the 123 new drafts are worth adding. WAITS for the QA lead's yes: remove and correct, then the eighth list. Nothing changed in TMS.
- **29 Dec 2026, 09:00 UTC, HOLD LIFTED:** the QA lead moved to PO and Receiving. His order: check all the test cases, see if they are good, and say whether the high number (1,714 in TMS, 1,679 in run 99, no result yet) is a mistake or the feature really needs it. Work in `size-review-2026-12-29/`.

- **28 Dec 2026, 22:00 UTC, eighth list DRAFTED, not in TMS:** Ammar's 31 answers of 21:17 UTC: 29 tests to change (2 of them, 10007431 and 10007789, move from "To be Run On Staging" to "Obtain and share the PO reference"), 123 new (3 API, not in the run; 4 from his PRD comment 1105920184 of 22:05 UTC, verdict per item in prd-comments-2026-12-28b/VERDICT.md), none removed. `eighth-list-2026-12-28/` (EIGHTH-LIST.json, CHANGE-LIST.md, merge.py, gate.py exit 0, Rule 141 gate 0 failing). Waits for the QA lead's yes. PR-F8-1-10 needs engineering to prepare one open work order with two POs on staging before the deployment there. Two small questions drafted in NEXT-QUESTIONS.md, not on the page. PR-F8-1-03 assumes completing a part sale does not order its open parts (S8-R17).
- **28 Dec 2026, evening:** Ammar's points t9, t10, t11 are in TMS: 2 changed (10006789, 10007550), 7 new (10008653 to 10008660, without 10008656), run 99 = 1,679 tests, no result yet (`tms-2026-12-28d/`). 27 newer items on "Fast POs PRD Review" wait for Ammar.
- **Named:** the QA lead said "Tech Review" on 21 Dec 2026, then said to use the PRD's name instead; squad name **PO and Receiving** (ticket prefix), full name "Fast, Flexible Purchase Orders and Receiving".
- **Epic:** SV-13714. **PRD:** Confluence 943128585 v146 (Draft v1.3). **Design:** claude.ai artifact EGZySpWd8PyEb7DSxmiHsV v1797792174-b3a8.
- **PO:** Ammar Mughamis. **Design authority:** Fabian Bonjean, Mathieu Lachapelle.
- **Intake:** `INTAKE-2026-12-21.md`, 3 of 7 PRESENT (missing: tech plan, QA branch, TMS target).
- **Ticket ledger:** `TICKET-LEDGER.json`, 23 rows, all NEW-CASES (21 Dec 2026); `ticket_sweep.py` exit 0 (22 tickets, PRD v146 handled).

## Status (21 Dec 2026)
Intake done; Rule 153 answers recorded below.
- 21 Dec: PRD v146 read in full by 3 workers: `requirements/RQ-part1.md` (S1-S5, 179 ids), `RQ-part2.md` (S6-S13, 214 ids), `RQ-part3.md` (S14-S19, 117 ids, change log removals, section 8 messages): **510 requirement ids**, verbatim quotes script-checked. Review Decisions v84 read in full: `REVIEW-DECISIONS-digest.md` (131 items and 73 questions, all Resolved; many answers superseded by later PRD versions, so cases follow PRD v146).
- Design text inventory: `design-2026-12-21/TEXT-INVENTORY.*` (197 files, 3,042 texts, to classify). The design renders locally (recipe in the scratchpad, `support.js` = `artifact-type/dc-runtime.js`).
- Running: design drive (184 master screens + 194 boards, sweep, flows, visual inventory, design vs PRD) and the V1 baseline / invariant set (plus the run log page 966590477 read in full).
- Next: classify the text inventory, draft cases per story, PO question page, gates. No case drafted and no TMS write yet.

## Status (21 Dec 2026, evening): drafts done, waiting on the QA lead before any TMS write
- **1,186 draft cases** in `drafts/ALL-DRAFTS-2026-12-21.json` (proposals in `authoring/proposals.json`): 84 design cases ("Design — how it looks"), 91 "What must not change" (incl. API), 78 "To be Run On Staging", the rest across the 19 story folders. **157 held** on PO questions; **30 are not runnable by hand** (Open API / server checks, `no_manual`).
- Coverage: 507 of 510 PRD requirement ids have drafts (S3-R19, S7-R5, S7-N5 not testable by hand, reasons in `CODE-COVERAGE-2026-12-21.md`); all 122 section-8 message rows and all 90 invariant rows covered.
- Gates: merge self-check 0 problems; `tester_readiness_check.py` exit 0 (incl. Rule 141); `timing_coverage_check.py` exit 0; `ticket_sweep.py` exit 0.
- **PO questions:** 147 on the claude.ai question page https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7 (private; the QA lead shares it with Ammar Mughamis from the Share menu); 119 of them hold the 157 drafts. Full text `PO-QUESTIONS-ALL-2026-12-21.md`; design differences `DESIGN-DIVERGENCE-REGISTER.json`.
- Retire / rewrite candidates in other suites: `v1-baseline/RETIRE-CANDIDATES.md` (26: 16 created by the QA lead's account, 9 by Vladimir Tomovic, 1 by Parth Fadadu; 11 automated). Nothing touched.
- **QA lead's answers (21 Dec 2026):**
  1. TMS write: **"Yes, write all"**: new top-level folder "Fast, Flexible Purchase Orders and Receiving (12/21/2026)", its subfolders, all 1,186 cases, a new run with every runnable case (held cases out until answered), currency note 12/21/2026; Rule 142 before and after photos.
  2. The 30 not-by-hand drafts: **own folder "Developer or automated checks"**, not in the run, AUTOMATION: HOLD with the reason.
  3. The 26 existing cases in other suites: **"Leave them all"**: touch nothing; the new suite stands alongside them.
  4. Design cases: **"Full PRD re-read"**: one worker reads the whole PRD v146 against the 84 design cases **before** the TMS write.
- Staging "before" pictures: the 78 staging drafts need their before pictures taken on staging before the feature is deployed there (Rule 149/151); PR-S15-S04 needs a part ordered 11 days before deployment.

## TMS write done (21 Dec 2026)
- Top folder **10000234** "Fast, Flexible Purchase Orders and Receiving (12/21/2026)" (https://tms.shopview.com/projects/1/library?section=10000234), 23 subfolders (10000235-10000257), currency note 12/21/2026.
- **1,189 cases** (C10006569-C10007757), each read back and matched (ops log `tms-2026-12-21/ops-write-2026-12-21.jsonl`, 0 mismatches); 182 design pictures; map key → case id in `tms-2026-12-21/write-result-2026-12-21.json` and `TICKET-LEDGER.json` (tms_cases).
- **Run 99** "Fast, Flexible Purchase Orders and Receiving - Execution" (https://tms.shopview.com/runs/99): 998 cases, missing 0, extra 0; not assigned, no milestone. Out of the run: 161 held (`HELD-CASES-2026-12-21.md`) and 30 in "Developer or automated checks".
- Rule 142: folder tree 1,089 → 1,113 entries (24 ours, 0 lost, 0 foreign), runs 98 → 99 (only run 99 new, no other run's counts changed); photos in `tms-2026-12-21/`.
- One case (PR-D-60) was first refused: a single reference over TMS's 100-character limit; its refs now use commas, written on the second pass.
- Questions 148-150 (full PRD re-read of the design cases, `drafts/DESIGN-REREAD-2026-12-21.md`) are on the question page; design cases 84 → 87.

## Case-creation answers (QA lead, 21 Dec 2026, Rule 153 set)
| # | Question | Answer |
|---|---|---|
| Q1 | Project type | **V2 / upgrade**: also derive the "must not change" set from today's PO/receiving behaviour and the PRD's "as today" lines (Rule 96, skill 17); risky silences become PO questions. Existing TMS sections for today's behaviour (baseline / retire candidates, not touched): Core app cases / Parts / Purchase Orders (31); Parts / Multi Bin / Receive Parts from Purchase Order (3002); Roles and Permissions / Parts Returns and Purchase Orders (310); Simple Flow (4061-4078); Simple Flow V2 Receiving / Purchase Order Pages / Receive Later (6670-6672) |
| Q2 | Inputs (tech plan missing) | **Go on, add it later**: cases from PRD + design + tickets now; when the tech plan comes, check it against every case, add its cases and the tech-plan vs PRD sheet |
| Q3 | Process (Rule 11) | **Full new suite**: read every source in full, drive the whole design, cases + design cases + PO questions + gates; stop before any TMS write and ask |
| Q4 | Live-build check (Rule 22) | **No, case writing only**: AUTOMATION line "Not available on Build to test Yet" |
| Q5 | Quotes and design references (Rule 117, 16th) | **No**: Expected Result then only the AUTOMATION line; pictures attached; References = ticket + PRD story/requirement ids |
| Q6 | State check (Rule 152) | **From the requirements only** |
| Q7 | PO question format (Rule 131) | **claude.ai question page** (as Ship To) |
| Q8 | PRD Validation sheet | **Not yet, continue without it**; edit or create cases when it comes |
| TMS | Folder | **New top-level folder** (not under Founder Mode), named like its neighbours, e.g. "Fast, Flexible Purchase Orders and Receiving (MM/DD/YYYY)"; created only after the TMS write permission |
| Name | Squad name | QA lead: use the PRD's name. **PO and Receiving** / "Fast, Flexible Purchase Orders and Receiving" |

## 21 Dec 2026 — pre-send filter of the PO questions (skill 07 §6.0)

QA lead: "Filter now, update TMS". 150 questions checked: 111 kept (renumbered 1–111), 39 withdrawn (the QA lead's reviewer restored 7 of a first 46: old 21, 34, 47, 48, 61, 99, 102). Held drafts on withdrawn questions: released, rewritten and released, or (5 design-version cases) marked `remove`; 130 drafts stay held on 94 questions with new numbers. Report `QUESTION-FILTER-2026-12-21.md`; map `QUESTION-RENUMBER-MAP-2026-12-21.json`; before copy `questions-withdrawn-2026-12-21/`. **Not yet done (local files only):** TMS (`tms-2026-12-21/apply_filter_por.py`, dry run first), the question page, `build/PO-QUESTIONS-OPEN.md`.

## QA lead's answers, 22 Dec 2026

- "1. Yes" — Rule 154 recorded (feature first in every reminder; quote a late answer's question; recommended option always marked). "5 … make it a permanent rule" — Rule 155 recorded (shortening never costs coverage; proof file per reduction).
- "2. Yes" — fix the same gaps in 145 more cases (worker editing drafts; 5 staging pictures being retaken: PR-INV-015, 021, 041-3, 054-3, 093). PR-S1-42 and PR-S5-42 have no tester role in their before pictures (taken as Admin), so no retake.
- "3. Yes" — questions 112 (Create Invoice not blocked, S8-R4) and 113 (Pick doesn't change totals, S1-R50 vs review decision OQ-40) added to the question page with staging pictures. Page code: pictures may carry their own label ("Staging today …").
- "4. YES" — PR-S15-S17 (C10007431) and PR-INV-083 (C10007646) stay as they are until we know whether that data can exist in real accounts.
- "5" — the questions are NOT sent yet. Ammar first answers the PRD Review session's page https://claude.ai/artifact/C8sYzCrSx6ttkPBh9YvCDn (PRD v146, 84 decisions + 4 wording fixes; answers saved in its database). When the QA lead asks, I review his answers: changes needed to our cases and to our questions; then one final question page goes to Ammar.
- Coverage audit of the 21 Dec shortening (39 withdrawn questions, 5 deleted design-version cases) running as an independent worker; proof file COVERAGE-PROOF-2026-12-22.*.
- "6" — tech plan to come from the QA lead.

## Case fixes after the staging picture run (22 Dec 2026)

- QA lead: "yes fix the 8 cases and PR-S18-26" (9 cases were listed, all fixed). Script, before-copies and results: build/po-receiving/tms-2026-12-22/case-fixes/.
- Add step: PR-INV-009 C10007548, PR-INV-009-2 C10007549, PR-INV-035 C10007581, PR-INV-036 C10007583 (PRD v146 S3-R13 keeps today's New Purchase Order window; the design's New PO shows "Add").
- Roles (ShopView develop 9bacf397: Parts tab = Order parts + See Financial Data; Finance tab = Invoicing and payments view + See Financial Data; Pick = Pick parts; Part History = View History Logs): PR-INV-003-2 C10007537, PR-INV-040-3 C10007588 (now clicks the Parts tab), PR-INV-041-4 C10007592, PR-INV-095 C10007669, PR-INV-094 C10007668. Staging roles corrected and before pictures retaken (build/po-receiving/staging-before-2026-12-22/, staging v26.50.3-b388dda); the old blocks were replaced.
- PR-S18-26 C10007518: legacy number now PRS18-26-LEGACY-LONG1 (21 characters, staging's limit), received on I2-1714, Accounting Hub bill posted (one bill with that number); pictures attached.
- Rule 142: run 99 1,024 before and after both writes, nothing outside the named cases changed, no result touched.
- Open, waiting on the QA lead: the same gaps in 145 more cases (133 roles with Order parts but no See Financial Data, 11 New PO cases without Add, 4 Finance tab, 2 Part History; 8 staging cases need pictures retaken).
- Seen on staging, recorded only (not expected results): with Require Receiving on, Create Invoice is still clickable before the receipt; a picked inventory part shows "Received"; an In Stock part already counts in the line total before Pick.

## Staging "before" pictures attached (21 Dec 2026)

- Taken on staging v26.50.3-f7114a1 (feature not deployed; DEPLOYMENT-CHECK.md), Staging Heavy Duty - 9919, America/Edmonton: build/po-receiving/staging-before-2026-12-21/ (MANIFEST.json/.md). 75 DONE, 3 BLOCKED.
- Attached at the end of Preconditions of 74 TMS cases (183 pictures), heading "Before files (taken on staging on 12/21/2026 ...)": script and logs in build/po-receiving/tms-2026-12-21/before-pictures/. Rule 142: tree same, run 99 1,024 before and after, only our 74 entries repointed (none had a result). C10007583 heading corrected to the Asia/Karachi browser time zone.
- Not attached: PR-S15-S17 C10007431 (staging puts all ordered parts on the one open PO, so two open POs for the same vendor cannot be made), PR-S18-26 C10007518 (staging limits invoice numbers to 21 characters; the 30-character number is refused), PR-INV-083 C10007646 (a PO with no vendor cannot be made). PR-S1-139 C10006707 needs only the deployment date.
- Dates to keep: PR-S1-42 (PO S2-48294) and PR-S15-S04 (PO S2-48304) reach 11 days old on 1 Jan 2027. PR-INV-074 needs two more POs on two later days; PR-INV-036 needs control invoice PR-INV-36-C received on an earlier day than the run.
- Draft problems found by the picture run (our own cases, not yet changed): PR-INV-003-2 role lacks the history-logs permission; PR-INV-009/009-2/035/036 steps miss clicking "Add" before "Save & Close"; PR-INV-040-3, 041-4, 095 roles get no Parts or Finance tab; PR-INV-094 role has no Pick button; no QuickBooks sign-in for S15-S08, S17-18, S17-19, INV-081; PR-INV-062-1 needs an Open API key; no Vendor Bill Export in Reports (049-3, 063).
- Staging leftovers (all ZZAUTOTEST): WO S2-48358, orphan POs for PR-INV-088 and PR-S13-134, renamed invoices *-RETIRED. Shared settings changed only for pictures and restored (MANIFEST.md table).

## Pre-send question filter applied (21 Dec 2026)

- Skill 07 §6.0 checks a-h on all 150 questions; my own review restored 7 withdrawals (old 21, 34, 47, 48, 61, 99, 102). Final: 111 kept (renumbered 1-111), 39 withdrawn. QA lead approved ("yes apply it").
- TMS: 155 cases updated (26 released, 19 of them rewritten; the rest only renumbered hold lines), 5 design-version cases deleted (PR-D-65, -66, -76, -80, -83; restorable), 26 added to run 99 (now 1,024 items). Rule 142: no tree loss, no other run changed, no existing run-99 entry changed. Files: tms-2026-12-21/filter-result-2026-12-21.json, ops-filter-2026-12-21.jsonl, apply-filter-output-2026-12-21.txt.
- Question page: q001-q111 replaced, q112-q150 deleted (no answers existed); copy of the page data before the change in questions-withdrawn-2026-12-21/page-db-before-2026-12-21/.
- 130 cases stay held on 94 questions (HELD-CASES-2026-12-21.md).
- QA lead 21 Dec: run 99 assignment/milestone "not yet"; tech plan "I will give once it's available"; attach staging before pictures: yes.
- 21 Dec: the Jira filter link in the QA lead's message (developer Stefan Mitrovic's TESTING STAGE tickets SV-11171, SV-11156, SV-11149) is NOT part of this project; dropped, nothing done for it.

## TMS write of 22 Dec 2026 (QA lead: "1. Yes, split them and write everything 2. Yes"; then "Write all 573 (Recommended)")
- Drafts: coverage-gap fixes (Rule 155, COVERAGE-GAP-FIXES-2026-12-22.md), Ammar's 12 PRD Validation answers (Rule 156, PRD-VALIDATION-ANSWER-LEDGER.md), decisions B1-B5, PR-INV-093 / PR-INV-041-3 rewrites, and the Rule 135 split of 423 cases (508 steps; tms-2026-12-22/split-steps/SPLIT-LOG.md).
- TMS (tms-2026-12-22/write-all/): 541 cases updated, 32 created, 13 pictures uploaded; every write read back OK (ops-write-all-2026-12-22.jsonl). PR-INV-093 now carries 12 before pictures (01-09, 14-16, taken as PR-INV-93 Tester, staging v26.50.3-b388dda); 10-13 (taken as Admin) not attached. PR-INV-041-3 kept its 4.
- Run 99: 1,024 -> 1,042 items: 28 new cases added; 10 newly held cases (no result, Untested) removed: PR-S3-07, PR-S3-08, PR-S6-53, PR-S6-78, PR-S9-58, PR-S16-17, PR-S16-18, PR-S16-34, PR-INV-051, PR-INV-051-2; 473 untested entries moved to the new versions. Rule 142: nothing else changed in run 99, run 105 unchanged, no results existed before or after, every changed case is one of ours.
- Folder note re-stamped "current as of 12/22/2026" (Rule 140).
- Question page: q114-q117 added, q035 held list now includes PR-S5-65, PR-S5-66.
- Suite now: 1,216 live cases (1,221 drafts, 5 removed); 149 held, 30 developer-only.

## "To be Run On Staging" write and PO question 118 (22 Dec 2026; QA lead: "Yes, write both to TMS and add the questions")
- Rule 59: PRD 943128585 re-checked just before the write: still version 146 (made 20 Dec 2026 19:09 UTC by Ammar Mughamis).
- Test case PR-INV-097 (TMS C10007779), the check that a US QuickBooks company still gets its bill with no tax from ShopView, was brought into the staging write: rewritten top to bottom (Rule 134) as a before/after case, kept general (tester text says "a US location connected to QuickBooks" / "the QuickBooks company your US location is connected to"; the staging location Las Goku and QuickBooks company QA 2 US stay in staging-seed-2026-12-22/SEED-MANIFEST.json only). Per-case names PR-INV-97 Tester / Vendor / Brake Pad; exact permissions on the sign-in line; 13 one-action steps; moved from "What must not change" to "To be Run On Staging" (10000256); "Before files" block with 11 pictures (ShopView 04-09, 11-13 as PR-INV-97 Tester; QuickBooks 15 vendor page, 16 bill), staging v26.50.4-9ad9e84, uploaded under general names. QuickBooks pictures checked: no person's name or email shows.
- TMS (tms-2026-12-22/staging-cases/, write_staging_cases.py --apply): 11 cases updated (PR-S14-48, PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S5-42, PR-S15-S19, PR-S15-S20, PR-S15-S21, PR-S15-S22, PR-S19-12, PR-INV-097), 15 pictures uploaded, 1 move; every write read back OK (ops-staging-cases-2026-12-22.jsonl) and read back again independently (all fields equal the drafts). PR-S15-S18 unchanged (identical).
- Run 99: 1,042 -> 1,041 items: PR-S15-S20 (C10007791, held on question 118, Untested, no result) removed; 10 updated cases moved to their new versions (all Untested, no result); nothing added. Rule 142: snapshot compare flagged only our 11 edits, that removal and the run total; changed_outside {}, no other run changed, 0 results before or after, none lost. The new folder 10000258 "To be Run On Staging" under Ship To (10000170) seen in the after-photo belongs to another feature's session, not this write.
- Gates: merge problems 0, tester readiness exit 0 (1,221 cases), timing PASS. Folder note already "current as of 12/22/2026" (Rule 140), so not re-stamped.
- An earlier apply attempt was stopped by me before any write (its 25-minute time limit would have cut the results snapshot short); its partial before-photo was deleted and the write was rerun from the start.
- Question page https://claude.ai/artifact/VKwNWJD1Hv52TvJ2nmcQE7: q118 added (doc q118, same shape as q114-q117, read back equal to questions-2026-12-21/seed/q118.json); no other doc touched. PO-QUESTIONS-OPEN and HELD-CASES updated.

## 24 Dec 2026: engineering tech plan pass, WRITTEN TO TMS (QA lead: "Yes, do all of it for PO and Receiving")
- TMS: 267 cases changed, 90 added (C10007920-C10008009), 1 removed (C10006730, repeated C10006846, no result), 5 moved to their right folder. Run 99: 1,041 -> 1,168 items (+127, none removed); 201 untested items moved to their new version. Rule 142 clean: no result, status, assignee or other person's edit changed (the three nightly runs lost only the removed case's untested item). Files: tms-2026-12-24/.
- Folder currency note re-stamped 12/24/2026.
- Question page: 119-126 added (126 questions); nothing withdrawn or renumbered, because Ammar is answering now and the PRD validation page points to today's numbers. Recommend renumbering only when he has finished.
- Two approved tests left out because Ammar's 24 Dec answers changed them: PR-TP-C-04 (new) and PR-D-64 (update). Both are in the second list.
- PRD and tech plan differences sheet (55 findings, 9 open): https://docs.google.com/spreadsheets/d/1i6Fv5KvXeBllflS-JjKDVoTRRqe6p2J1K5Ai0cXdN78/edit (owner only; source techplan-2026-12-24/sheet/).
- NEXT, needs the QA lead's yes: second-list-2026-12-24/ from all of Ammar's answers up to 24 Dec 19:20 UTC (46 on the question page, 43 on the PRD validation page): 57 changed, 39 new, 25 wording only, 6 removals. build.py (with part2.py) makes SECOND-LIST.json and the .md; gate.py checks it (exit 0, 121 tests, 0 format problems). TMS numbers of every draft: TMS-ID-MAP.json. PR-INV-041-4 and PR-INV-043-2 also move folder. PR-A2-27 needs a record made on staging before deployment (a vendor invoice with one unit returned).
- **25 Dec 2026 (QA lead: "Yes, write the second list for PO and Receiving"): written.** 82 tests changed, 39 added (C10008013-C10008051), 6 removed (C10007735, C10007739, C10007746, C10007753, C10007085, C10007791), 3 moved. Run 99: 1,168 -> 1,241 tests, no result in it. Files: tms-2026-12-25/. Live tests: 1,338, held 65.
- 25 Dec 2026, question page: 11 questions corrected, 7 removed (questions-withdrawn-2026-12-25/); 119 on the page, 46 answered, 73 open.
- **25 Dec 2026 (QA lead: "Yes, do all three for PO and Receiving and Sales by Technician"): third list written.** Changed C10006981, C10006802 (both released into run 99), C10007087, C10007040, C10007098, C10006993; removed C10006994. Run 99: 1,241 -> 1,243 tests. 62 tests stay held. Files: tms-2026-12-26/.
- Engineering to be told: the tech plan needs updating for sheet findings 47, 48, 49 and 51; freight and vendor charges in the Open API (validation answer 10) are in neither ticket SV-14670 nor the plan.
- Re-read both answer pages just before the write: Ammar is still answering.
- Held cases: 106 today; the second list releases or removes 41, leaving 65 on 49 open questions (HELD-CASES-2026-12-21.md).
- **25 Dec 2026, staging records made (staging-seed-2026-12-25/):** P2-3107 authorized; PR-TP-D-05 S2-49074, -06 S2-49075, -07 S2-49076, -08 S2-49077, PR-TP-D-11 inventory PO I2-1726 with 4 "before" pictures as PR-TP-D-11 Tester, PR-A2-27 S2-49078 (1 returned, no credit). CHANGE-LIST.json (record numbers and pictures for these 7 tests) waits for the QA lead's yes. STILL TO DO on staging: only the Require Ordering Parts switch, just before deployment.
- (Older note, done except the switch) Staging before deployment: authorize part sale P2-3107 and retake its picture (C10007420); records for PR-TP-D-05 to -08; "before" pictures for PR-TP-D-11 (C10008002) before the preparation version; Require Ordering Parts off just before deployment, then the time added to C10007792 and C10007793.
- Waits on SV-14670 (Open API, built last): C10007525, C10007530 and the other Open API line cases.
- **25 Dec 2026, 15:29 UTC: Ammar answered 41 more questions** (87 of 119; po-answers-2026-12-25/AMMAR-ANSWERS-2026-12-25.md). NEXT: fourth list, every test checked against them; 28 held tests can be released, 34 stay held.
- **25 Dec 2026: the 7 staging tests carry their record numbers and 25 Dec "before" pictures in TMS** (QA lead's yes; tms-2026-12-25b/): C10007420, C10007996, C10007997, C10007998, C10007999, C10008002, C10008040. Run 99 stays 1,243, nothing lost.
- **25 Dec 2026: fourth list DRAFTED, checked by an independent worker, corrected; waits for the QA lead's yes.** fourth-list-2026-12-25/ (build.py makes FOURTH-LIST.json): 25 held tests released, 22 live tests changed, 22 new, 3 removed (COVERAGE-PROOF.md). After it 34 tests stay held. Highest keys used: S1 to 151, S2 61, S6 86, S9 63, S11 50, S13 140, S14 49, S15 60, S18 32. The writer needs a create path, run 99 sync (union) and staging records for PR-S9-62 before the feature reaches staging. PR-S13-140 can run only once Internal Work Orders is released.
- **25 Dec 2026 (QA lead: "Yes"): fourth list WRITTEN.** 47 tests changed (25 of them released into the run), 22 added (C10008105-C10008126), 3 removed (C10007738, C10007730, C10007251). Run 99: 1,243 -> 1,290 tests, no result in it. Live tests 1,356: 34 held on 32 open questions, 32 developer or automated checks. Files: tms-2026-12-25c/.
- **Staging records for PR-S9-62 (C10008113)** made 25 Dec before the feature reached staging: three vendor invoices 96201 on S2-49080, S2-49081 (must take the new receipt) and S2-49082 (paid). Do not touch them. S2-49079 is a leftover (96201-RETIRED). State and tools: staging-seed-2026-12-25c/, picture staging-seed-2026-12-25/PR-S9-62/. PR-S13-134 (C10007307): S2-48326 is the one saved last (saved again 25 Dec, nothing changed).
- Older tests that check nearly the same thing under the same title (left as they are; removing one needs the QA lead's yes and a coverage proof): C10006967/C10007413, C10006986/C10007444, C10007016/C10007587, C10007245/C10007611.
- After-photo of the fourth list (25 Dec): run 99 +47 entries, no result anywhere lost. The three removed tests also had 18 untested entries in the automatic "Nightly Test Run" runs 105-110 (tms-2026-12-25c/results-after.json).
- **26 Dec 2026, 01:49 UTC: Ammar answered the last 32 questions** (119 of 119; read only on 28 Dec; po-answers-2026-12-26/AMMAR-ANSWERS-2026-12-26.md). Nothing is waiting on him. NEXT, only with the QA lead's go-ahead (feature parked 26 Dec): fifth list = the 34 held tests and every other test checked against these answers. Choice b on 47, 48, 99, 105, 111; a on the rest.
- **28 Dec 2026 (QA lead: "Yes, source verify and update the test cases based on the PRD changes/answers in the comments and in the PRD review sheet and in the QUestions sheet."): fifth list WRITTEN.** Sources re-read minutes before the write: nothing had changed. 290 tests changed, 191 added (C10008174 to C10008369), 7 removed, 3 moved to their right folder. Live tests 1,540. Run 99: 1,290 -> 1,493 tests (205 added, the 2 removed tests taken out, 6 older entries moved to their newest version), no result in it. Rule 142 photograph before and after: nothing else changed, no other run changed. Files: tms-2026-12-28/ (NEW-AND-CHANGED-TESTS.md lists every test with its link).
- 47 live tests are not in the run: 34 developer or API checks, 13 held (12 on PRD comment item 59, C10008363 on question 127). C10007655 is in the run and waits for question 128.
- Not written: PR-F5-1-51 (needs a staging record that today's app may refuse to make; Ammar says skip it then). `write_fifth.py --later --apply` writes it.
- Question page: 127 to 131 added, nobody told Ammar yet. PRD and tech plan differences sheet: the last four open rows (46, 50, 52, 55) settled.
- **STILL TO DO before the feature reaches staging:** "before" records for C10008113 (PR-S9-62), C10007307 (PR-S13-134), PR-F5-3-30, PR-F5-3-31, PR-F5-5-33, PR-F5-1-51, also PR-INV-062, PR-INV-074, PR-INV-083. Stopped 28 Dec: every saved staging sign-in is expired. Scripts: staging-seed-2026-12-28/tools/.

## Staging "before" records made (28 Dec 2026)
- Records and pictures: `staging-seed-2026-12-28/SEED-MANIFEST.json`. Six tests updated in TMS by `tms-2026-12-28/write_seed.py` (10008113, 10007307, 10008279, 10008280, 10008356 held, 10007637). The live text is newer than `FIFTH-LIST.json` for these.
- PR-F5-1-51 is not written: its record cannot be made and no old one exists (Ammar: then skip it).
- PROPOSALS.md approved and done the same day (`tms-2026-12-28/write_two.py`): 10007646 rewritten on work order S2-62724; 10007617 moved to "Developer or automated checks" with HOLD and taken out of run 99 (1,492 tests). Ammar told by Slack direct message about questions 127 to 131.

## 28 Dec 2026 (evening): check for more questions for Ammar (QA lead: "see if more questions need to be added for him")
- Three workers read PRD v146, all 197 answers, the PRD comment, the plan and the tests (`questions-2026-12-28b/`: A, B, C .json/.md, `make_seed.py`, `seed/`). 18 found, 1 double merged: 17 new questions, plus points 59 to 62 = **132 to 152 on the page "PO and Receiving questions"**, read back equal. Open now: 127 to 152 (26). Told by the QA lead himself on 28 Dec 2026 (no message from me needed).
- Five candidates left out on purpose as too rare or too small (last table in B.md).
- Test gaps found, not written (ask first): Vendor Credit Memo export with linked credits (S13-R15); the first cost typed in Edit Vendor Invoice on a job part that already has a typed price (S9-R24, comment item 6).

## 28 Dec 2026 (16:34 UTC): Ammar answered 127 to 152, and 10 more on the PRD Review page
- Answers verbatim: `po-answers-2026-12-28/`. Not the recommended option: 137 (b, the whole line moves to the new vendor), 145 (b, default bin), 150 (c, Quick Receive still needs a Sell Price). Corrected details: 133, 135, 138, 140 (vendor locked), 147 (discount has its own row).
- Sixth list being worked out (`sixth-list-2026-12-28/`, BRIEF.md, three workers, out/). Nothing written to TMS; ask first.
- 15 questions still open on "Fast POs PRD Review" (keys q21, q29, q34, q40, q65, q104 to q113).


## Sixth list, from Ammar's 36 answers of 28 Dec 2026 (WRITTEN to TMS 28 Dec 2026, QA lead: "Yes, do all of it for PO and Receiving")
- `tms-2026-12-28c/`: `write_sixth.py` changed 99 tests and added 167; run 99 went from 1,492 to 1,672 tests, nothing lost, no results existed (results-before.json / results-after.json). Links: `tms-2026-12-28c/NEW-AND-CHANGED-TESTS.md`. Folder note 12/28/2026 and run description updated.
- 14 tests came off HOLD. 31 tests are on HOLD for SV-14295 (not built): 26 where a sell price, 5 where a missing description decides Requested or Quoted. When SV-14295 ships, ask, then take the holds off. Parts already on a work order keep their status on release day.
- NOT in TMS: PR-F6-1-31 "New PO for a job with several POs adds the part to its newest PO". Its staging record can't be made: today's app keeps ONE PO per work order (even after full receipt, the next part reopens the same PO), 43 tries with parts moved in at the same moment also gave one PO, and all 18 jobs with several POs on staging (both locations) are paid. The same is true for two tests already in TMS: 10007431 and 10007789 (QA lead 22 Dec: 10007431 stays as it is).
- Questions 153 to 155 added to "PO and Receiving questions" on 28 Dec (`questions-2026-12-28c/`): typing a missing part number on the bulk receive page; quantity 0 there; a report row that adds up a known and a missing cost.
- **28 Dec 2026, 21:17 UTC:** Ammar answered everything open on both pages (31 answers: `po-answers-2026-12-28/AMMAR-ANSWERS-2117.md`). The eighth list is being drafted in `eighth-list-2026-12-28/`; nothing in TMS yet.

- **29 Dec 2026:** QA lead: Technician Production first, then back to PO and Receiving. The eighth list (29 changed, 123 new, `eighth-list-2026-12-28/`) and the two small questions stay on hold, NOT approved; do not ask again until Technician Production is done (build verification results in).
- **29 Dec 2026, 07:30 UTC (noted only, on hold):** Chris Ward changed the description of SV-14295 (still Board Backlog, unassigned). To check against the 31 held tests when this feature is picked up again: (a) new sentence: "It is hidden for a part already on order, received or returned, because its status won't change."; (b) an empty sell price: "Its margin shows a dash too."

- **29 Dec 2026, 20:32 UTC:** QA lead: "stop all hourly checks". Both repeating checks (trig_01HDHDqwiPzY4mg4sVKN6WH4 Technician Production, trig_01NwuUJz974nHUmkTpdiBpqA PO and Receiving) are switched off. Look at answers, Slack and requirements only when he asks or before a report.

- **30 Dec 2026, 11:30 UTC (SV-14295, who builds it and in which release):** on the QA lead's order looked for an answer: ticket (Board Backlog, nobody assigned, no release, 0 comments), PRD version 146 (no new comment, no reply under Ammar's comment 1105920184 item 62), Slack: nothing. DM to Ammar sent with the QA lead's key (ts 1798630238.555209), asking for developer, release, or word if it can't ship before or with the feature. 29 tests wait. No repeating check: look when the QA lead asks.
- **30 Dec 2026, 15:42 UTC:** QA lead: "OK, tell me when Ammar replies about SV-14295": trig_01NwuUJz974nHUmkTpdiBpqA is on again, every 3 hours, only for that reply; it ends itself once answered. Seen in the DM (15:02 UTC): the PRD Review session added questions 119 (one phone order with parts for two jobs: which PO does the second part go on) and 120 (does Add Part still show on a phone order once the first part has arrived) on "Fast POs PRD Review"; open with Ammar. When answered, check our phone order tests against both.
