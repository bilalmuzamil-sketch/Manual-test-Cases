# Work Order / Scheduler Relationship — PROJECT STATE (canonical live document)

QA lead's order, 14 Dec 2026: *"We need to Create test cases for the following in TMS now and once you are done creating them, give me the
link. WO/Schedule Updt (prd | des | epic) … Start one by one, and make source and no source is skipped."* This suite is the first of the
three (then FM - Sales by Tech SV-12778, then FM - Pricing/Category SV-11258; FM - Reports Updt ignored for now on his word).

## Sources (all read in full, 14 Dec 2026)

| Source | Version / date | File |
|---|---|---|
| PRD, Confluence 826802177 "Work Order / Scheduler Relationship" (Chris Ward) | v16, 2 Dec 2026; re-read 14 Dec just before the TMS write, body identical (Rule 59) | `sources/CONFLUENCE-826802177-read-2026-12-14.md` |
| Design canvas https://claude.ai/artifact/UzkFwP41uQBcHqnjLNRQPg (design authority nenad.vasic) | read 14 Dec 2026, every board and picture | `sources/design-UzkFwP41/`, `design-drive-2026-12-14/`, `DESIGN-COVERAGE-2026-12-14.md` |
| Epic SV-13008 and stories SV-13651 to SV-13660; tickets the PRD names | read 14 Dec 2026 | `sources/jira-*.md`, `TICKET-LEDGER.json` (sweep exit 0) |
| Tech plan | **not received** (PRD status "Ready for tech plan"); QA lead: "I'll send what exists" | — |

## Intake answers (QA lead, 14 Dec 2026)
- Exact quotes and References from Design: **No** — the Expected Result ends with a blank line and the AUTOMATION line; pictures attached; refs hold the ticket and PRD codes.
- PO questions: **the claude.ai question page** (Rule 131 amendment of 16 Nov): https://claude.ai/artifact/MKfmv6xrwcYoVZ4fLyX5Cu — 6 questions for Chris Ward; **private until the QA lead shares it** (Share menu: ShopView = Viewer, Chris Ward = Editor).

## Suite
- 240 cases (206 functional, 1 held functional for SV-9356, 33 design). Authoring: `authoring/` (`build.py` → `FINAL-DRAFTS.json`, problems 0).
- Gates: readiness check 240 / hard problems 0; text inventory 695 strings, 0 unclassified; visual inventory 106 pictures, 105 covered + 1 not testable;
  divergence register 45 rows; spec_to_design_check exits 1 only on rows waiting for the question page to be shared.
- Held on PO questions: S6-36 (Q1), D-90 (Q2), D-91 (Q3), D-92 (Q4), D-93 (Q5), S8-24 (Q6). Release-day screenshot cases S10-01..04, 06, 08 are HOLD (run after the release).
- TMS: see "TMS write" below.

## Outstanding
- Share the question page with Chris Ward; then register rows become QUESTION-SENT.
- Tech plan not received.
- Existing WO Board (folder 13204) and Schedule (folder 4254) cases that expect a Blue new shift are made outdated by this release (S10-R10); updating them needs the QA lead's permission (Rules 122/123/134).

## TMS write (14 Dec 2026)
- Top folder **10000203** "Work Order / Scheduler Relationship (12/14/2026)" at the root of project 1, carrying the Rule 140 note (12/14/2026):
  https://tms.shopview.com/projects/1/library?section=10000203
- Subfolders: S1 10000204, S2 10000205, S3 10000206, S4 10000207, S5 10000208, S6 10000209, S7 10000210, S8 10000211, S9 10000212, S10 10000213, INV 10000214, DESIGN 10000215
- 240 cases created (C10005957 to C10006196), each read back equal (`tms-2026-12-14/ops-write-2026-12-14.jsonl`); 103 design pictures uploaded.
  Key → case id map: `tms-2026-12-14/state.json`.
- Run **89** "Work Order / Scheduler Relationship - Execution" (Bilal): 228 cases = all except the 6 PO-held and the 6 release-day HOLD cases
  (S10-01 C10006151, S10-02 C10006152, S10-03 C10006153, S10-04 C10006154, S10-06 C10006156, S10-08 C10006158). https://tms.shopview.com/runs/89
- Held on PO questions: S6-36 C10006095 (Q1), D-90 C10006193 (Q2), D-91 C10006194 (Q3), D-92 C10006195 (Q4), D-93 C10006196 (Q5), S8-24 C10006142 (Q6).
- Rule 142: the write only created new folders, cases and a run. Snapshots of WO Board 13204 and Schedule 4254 taken before and after as a control
  (`tms-2026-12-14/results-snapshot-*.json`). Compare: 17,402 and 9,882 run items, 0 problems, 0 results changed.
