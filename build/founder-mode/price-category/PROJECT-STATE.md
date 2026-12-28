# Founder Mode → Price/Category (Settings sorting) — PROJECT-STATE

## CURRENT STATE — 14 Dec 2026 (read this first)
- **🔴 28 Dec 2026: THE FEATURE IS CLOSED.** PRD v24 (Chris Ward, 18 Dec 01:25 UTC): "Closed - 2026-12-17. Matrices and Categories sorting delivered by Tiered Pricing (SV-11692). Fixed Rules sorting moved to SV-11109; missing Fixed Rules rows are SV-10445." Epic SV-11258 Done; SV-11109 "Table sorting (app wide)" is Open, its PRD still a draft (Confluence 931692555), and its description says a THIRD click returns to the default order, which v23 excluded: our 28 Fixed Rules tests (run 91) must be checked against that PRD when it is ready. Run 91 CLOSED 28 Dec 2026 on the QA lead's order ("Yes, close the Fixed Rules sorting run and keep the tests"): 28 untested, no result; the 28 tests stay (`tms-2026-12-28-close-run/`). Milestone 10000001 left open.
- **15 Dec 2026: Tiered Pricing on staging checked against our suite** (QA lead: only to see whether Tiered Pricing changes anything for FM - Pric/Category; never change Tiered Pricing cases). Look only, build v26.50.1-cfa5025: no case changes; staging differs from PRD v23 only on points already open with Chris (Q2 tab label, Q4 search not shared, Q6 table drawing). Fixed Rules sorting is not on staging yet. `staging-look-2026-12-15/STAGING-LOOK.md`.
- **Runs and milestone, 14 Dec 2026** (QA lead: update the runs, a NEW milestone named after the features, FM suites to Mudassir): milestone 10000001 "WO/Schedule Update | FM - Sales by Technician | FM - Price/Category (Dec 2026)" holds runs 89 (WO/Schedule, Bilal, 230 tests), 90 (Sales By Technician, Mudassir, 267 tests) and 91 (Price/Category Fixed Rules, new, Mudassir, 28 tests; the 6 held and the HOLD case left out). Every test at its latest case version, 0 results, tests in 90 and 91 assigned to Mudassir (TMS cases have no assignee field). Script `founder-mode/price-category/tms-2026-12-14/runs_and_milestone.py`, result `runs-result-2026-12-14.json`. Assign body is {"case_ids": [...], "assigned_to": n}; a section moves with POST /sections/{id}/move {"parent_id": n}.
- **DONE 14 Dec 2026: full pass written to TMS** (`tms-2026-12-14/write_tms_pc.py`, `write-result-2026-12-14.json`, ops log
  `ops-write-2026-12-14.jsonl`). Folder https://tms.shopview.com/projects/1/library?section=20438 (currency note 12/14/2026):
  S3 Fixed Rules 20467 = 28 cases (13 rewritten C154742-C154751, C573695-C573697; 15 new C10006496-C10006510); "Design — how it looks"
  10000230 = 7 new (C10006511-C10006517); "Not in this release - moved to Tiered Pricing" 10000231 holds sections 20465 (15) and 20466 (9),
  moved whole with POST /sections/{id}/move (PATCH ignores parent_id). Every case read back: 0 mismatches. Readiness: 35 cases, 0 hard
  problems. No run written: no Pricing run of ours; the 50 nightly "include all" runs belong to GitHub Actions (Rule 47).
- Question page https://claude.ai/artifact/DLRzrW9RzvJgE97bgj5Rek: 9 questions (8 and 9 = tech plan vs PRD v23, Rule 144), 6 held cases.
  Not yet shared with Chris Ward.
- Coverage: `DESIGN-COVERAGE-2026-12-14.md` (Tiered Pricing PRD read 100%, v0.19 10 Dec 2026, no case change);
  `DESIGN-DIVERGENCE-REGISTER.json` (11 rows; 7 close when the page is shared); `TICKET-LEDGER.json` + `TICKET-SWEEP.json` (9 tickets,
  sweep exit 0, PRD v23 still current at the write).
- **Full pass started 14 Dec 2026** (QA lead: "Pricing: Full pass (Recommended)").
- **Scope ruling, QA lead 14 Dec 2026: "Fixed Rules; park other 24 (Recommended)".** The Tiered Pricing PRD (Confluence 938213378 v38,
  16 Nov 2026) says: "Sorting for the Matrices and Categories lists is built here (S6-R6, S7-R4). Fixed Rules sorting stays on SV-11258 and
  ships separately." and "this list replaces the pricing matrices sorting work in SV-11258". The ShopView develop code (9bacf397, 14 Dec)
  agrees: Categories has Category / Pricing Matrix / tier columns (no Name, no QuickBooks column); Pricing has Tiers / Matrices / Fixed Rules
  tabs. So: Fixed Rules (Story 3, 13 cases in section 20467) gets the full rewrite and new cases; the 24 Categories (15, section 20465) and
  Matrices (9, section 20466) cases move out of every run into a folder "Not in this release - moved to Tiered Pricing", kept, not deleted;
  a PO question asks Chris Ward to confirm and update PRD v23.
- **Question format, QA lead 14 Dec 2026: "claude.ai page (Recommended)".** New questions go on a claude.ai question page for Chris Ward;
  the 14 Oct Google Doc stays as the answered record (all 10 answered; verbatim copy po-answers-2026-12-14/CHRIS-ANSWERS-1-10-read-2026-12-14.md).
- Sources read in full 14 Dec 2026: PRD v23 (sources/CONFLUENCE-578781186-v23-read-2026-12-14.md, 393 lines, 100%); every epic ticket
  (sources/JIRA-SV-11258-children-read-2026-12-14.md, 9 tickets with comments, 100%); design (byte-identical to the 13 Oct export, sha256
  0c516a63…; all 6 files read, 100%); Chris Ward's answers 1-10. Current tech plan NOT readable (powertools needs a Google sign-in; not in
  Drive or Slack); the 13 Oct copy is used and the QA lead is asked for the current one.
- All 37 TMS cases were created and last edited by account 4 (ours) on 14 Oct 2026; automation status "Not Automated" on all 37. The
  developers' Jira comments (Vladimir Tomovic, 7 Oct) list 26 of them as "automation planned"; tell Vlad when they change (Rule 65 spirit).

## Previous state — 14 Oct 2026
- **Full update done** to PRD **version 21** (Confluence 578781186, 14 Oct; Fixed price now opens on the highest price; no third state). Record: `update-2026-10-13/FULL-UPDATE-2026-10-14.md`.
- **37 cases:** C154726–C154751 (26, rewritten) + C573687–C573697 (11 new). Coverage 67/67. Display check 37/37. All in Nightly run 539. Marker HOLD (no QA build).
- **Epic:** SV-11258 (Ready for Development). **Tech plan** (13 Oct) conflicts with v21 on Fixed price direction; PRD wins.
- **10 PO questions for Chris Ward** (QA lead said 14 Oct: make the doc now; he shares it): Google Doc https://docs.google.com/document/d/1ThKHNqZBx3yFwEA4Q1fN9tabaB3Uj0TGGv7yStJ1WRI/edit — source HTML `questions-2026-10-14/questions-for-chris-ward.html`. When answered: copy answers verbatim to `po-answers-<date>/` and run a full update (Rule 122).
- **Updated tech plan:** QA lead 14 Oct "Not yet".
- **Decisions:** no dedicated run; old setup docs: QA lead said ignore (list kept).
- Everything below this line is the 30 Sep history.

---


**Feature:** Settings "Pricing" and "Categories" sorting — make the sort controls on three Settings →
Parts lists actually work, with a predictable default order and a sort that survives reload/search.
**Epic:** SV-9667 · **Spec:** Confluence 578781186 (*Locked for build 2026-09-15*, read 2026-09-30)
· **PO:** Chris Ward
**TestRail:** Founder Mode = 20434 → **Price/Category = 20438**
**Design:** artifact UMNdojKWhYhRyJrjdgZa4P (5 artboards, driven end-to-end — Rule 115)
**Branch:** `claude/slack-session-setup-7v5itm`
**Build:** ❌ No QA branch yet → every case `AUTOMATION: HOLD`, source-verified only (Rule 85).

## What was created — 26 cases, Rule 117, 63 anchors covered 1:1
| Story | Sub-folder (section) | Cases | Case ids |
|---|---|---|---|
| S1 Categories, sort by name | 20465 | 10 | C154726–C154735 |
| S2 Pricing Matrices, sortable column | 20466 | 6 | C154736–C154741 |
| S3 Fixed Rules, sortable columns | 20467 | 10 | C154742–C154751 |
| **Total** | | **26** | C154726–C154751 |

63 PRD requirement anchors (S1-R1 … S3-N2) covered 1:1 — no gap, no duplicate, no extra.

## Coverage verdict (Rule 115)
- **PRD (Confluence 578781186):** ✅ 100% — all 63 anchors covered 1:1.
- **Design (5 artboards, driven):** ✅ CONFIRM — Categories before/after (Name + QuickBooks Products
  And Services columns, Default/"Uncategorized" pinned, "Parts" in the QB cell), Pricing matrices
  (default unpinned), Fixed rules before/after (Part Number/Category/Fixed Price, numeric-aware order,
  space before the count), and "The three rules that bite" (sort-survives-edit/search). No DIVERGE.
- **Tech plan:** none supplied. N/A (spec is presentation-only, "no server behavior for QA to test").
- **Epic/stories (SV-9667):** ✅ three stories (SV-10134…10136) map 1:1 to the three sub-folders.

## Manual-runnability (Rule 114)
Fully UI-driven: seed rows, set the list state, read order / arrow / label. Desktop only. The
QuickBooks-column cases need a QuickBooks-connected shop (and one connection-check-failure state for
S1-N5). All HOLD until a QA build exists.

## Outstanding
- No QA build for Price/Category → all 26 HOLD; build-verify when a branch exists. (PRD says test at
  production sizes — largest org 1,076 categories, 8,994 fixed rules — noted in preconditions.)
- Nothing else outstanding.

**14 Dec 2026 — QA lead decisions:** Rule 128 ticket footers (test-case and run links at the bottom of the epic's tickets) are SKIPPED for this suite, by his acceptance of my recommendation. Vlad has already been told about the changes (QA lead, 14 Dec 2026). Staging before-pictures (Rule 149): nothing is waited on from him; the cases tell the tester to take the "before" screenshot on staging before the feature is deployed there.
- **15 Dec 2026 — staging screenshots added to Chris's questions 2, 4 and 6** (QA lead: "Yes" to my recommendation). Page version 2
  (1797315688-ae63): the page now shows a picture's own label when it has one, so these read "Staging screen, 15 Dec 2026 (for reference
  only, not the design): …" and never "Design picture". Database: only the pictures field of q02/q04/q06 changed (versions 2 → 3, read back;
  every other field of all 9 questions identical). Question wording untouched; no answers yet (answers collection empty, 15 Dec).
