# Ship To — project state

Intake: `INTAKE-2026-12-07.md` (NEW feature; no quotes / design-reference blocks; PO questions on a claude.ai question page; tech plan
not shared yet).

## TMS
- Folder **10000170 "Ship To"** under Founder Mode (20434), created 7 Dec 2026, placed directly below "Bill To" (10000025)
  ("Shop- To should sit below Bill-to"). Done with `POST /sections/{id}/move {"parent_id":20434,"position":12}`: `position` is the
  0-based index among the siblings (12 = 13th place). The first move call renumbered the Founder Mode folders 1..15 in their existing
  order (they were 1236..1331); nothing else moved. Ops log `ops-tms-2026-12-07.jsonl`.
- No cases yet; no run yet.

## Work in progress (7 Dec 2026)
- Worker A: PRD v21 + tickets → `DRAFTS-LIBRARY-2026-12-07.json` (brief `WORKER-BRIEF-LIBRARY.md`).
- Worker B: design drive → `design-2026-12-07/`, `DRAFTS-DESIGN-2026-12-07.json` (brief `WORKER-BRIEF-DESIGN.md`).

## 7 Dec 2026: suite written
- TMS: 353 cases in 10000170 and 19 subfolders (17 story folders, "Design — how it looks", "Not runnable by a manual tester" with the 15
  cases a tester cannot run); ids 10005526-10005878 (map in `tms-2026-12-07/write-result-2026-12-07.json`); all read back, 0 mismatches.
  Writer `tms-2026-12-07/write_st.py` (gates: Bill To draft gates, readiness, Rule 141); drafts `tms-2026-12-07/FINAL-DRAFTS.json`
  (merged by `merge.py` from worker A 275 + worker B 78; pictures attached by PRD code from PICTURE-MAP.json).
- Folder currency note set (Rule 140): current as of 12/07/2026.
- Run **70 "Ship To - Execution"** (no milestone): 321 cases; 17 held cases (11 on PO questions, 6 production-after-release) stay out
  until released; the not-runnable folder stays out.
- PO questions: claude.ai question page https://claude.ai/artifact/6pyrhr97CW7oxBjhifnAiR (15 questions; source
  `questions-2026-12-07/`; access rules checked: viewers read, contributors cannot change questions). PRIVATE until the QA lead sets the
  Share menu (ShopView = Viewer, Chris Ward = Editor). Held cases' lines name the question numbers 2-7, 9, 11, 13-15.
- Rule 119 skip approved by the QA lead for the design tool's runtime files.
- Waiting: the Ship To tech plan (Dipesh Changawala) → Skill 23 sheet.
- 7 Dec 2026 (QA lead): question page SHARED ("Done"; read back: shared with the organization; Chris Ward Editor per the QA lead).
  Atlassian connector note acknowledged ("OK").
