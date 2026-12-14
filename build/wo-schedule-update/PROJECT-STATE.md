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
- TMS: see "TMS write" below (filled in by the write).

## Outstanding
- Share the question page with Chris Ward; then register rows become QUESTION-SENT.
- Tech plan not received.
- Existing WO Board (folder 13204) and Schedule (folder 4254) cases that expect a Blue new shift are made outdated by this release (S10-R10); updating them needs the QA lead's permission (Rules 122/123/134).
