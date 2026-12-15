# Work Order / Scheduler Relationship — PROJECT STATE (canonical live document)

QA lead's order, 14 Dec 2026: *"We need to Create test cases for the following in TMS now and once you are done creating them, give me the
link. WO/Schedule Updt (prd | des | epic) … Start one by one, and make source and no source is skipped."* This suite is the first of the
three (then FM - Sales by Tech SV-12778, then FM - Pricing/Category SV-11258; FM - Reports Updt ignored for now on his word).

## Sources (all read in full, 14 Dec 2026)
- **Runs and milestone, 14 Dec 2026** (QA lead: update the runs, a NEW milestone named after the features, FM suites to Mudassir): milestone 10000001 "WO/Schedule Update | FM - Sales by Technician | FM - Price/Category (Dec 2026)" holds runs 89 (WO/Schedule, Bilal, 230 tests), 90 (Sales By Technician, Mudassir, 267 tests) and 91 (Price/Category Fixed Rules, new, Mudassir, 28 tests; the 6 held and the HOLD case left out). Every test at its latest case version, 0 results, tests in 90 and 91 assigned to Mudassir (TMS cases have no assignee field). Script `founder-mode/price-category/tms-2026-12-14/runs_and_milestone.py`, result `runs-result-2026-12-14.json`. Assign body is {"case_ids": [...], "assigned_to": n}; a section moves with POST /sections/{id}/move {"parent_id": n}.

| Source | Version / date | File |
|---|---|---|
| PRD, Confluence 826802177 "Work Order / Scheduler Relationship" (Chris Ward) | v16, 2 Dec 2026; re-read 14 Dec just before the TMS write, body identical (Rule 59) | `sources/CONFLUENCE-826802177-read-2026-12-14.md` |
| Design canvas https://claude.ai/artifact/UzkFwP41uQBcHqnjLNRQPg (design authority nenad.vasic) | read 14 Dec 2026, every board and picture | `sources/design-UzkFwP41/`, `design-drive-2026-12-14/`, `DESIGN-COVERAGE-2026-12-14.md` |
| Epic SV-13008 and stories SV-13651 to SV-13660; tickets the PRD names | read 14 Dec 2026 | `sources/jira-*.md`, `TICKET-LEDGER.json` (sweep exit 0) |
| Tech plan | **not received** (PRD status "Ready for tech plan"); QA lead: "I'll send what exists" | — |

## Intake answers (QA lead, 14 Dec 2026)
- Exact quotes and References from Design: **No** — the Expected Result ends with a blank line and the AUTOMATION line; pictures attached; refs hold the ticket and PRD codes.
- PO questions: **the claude.ai question page** (Rule 131 amendment of 16 Nov): https://claude.ai/artifact/MKfmv6xrwcYoVZ4fLyX5Cu — 11 questions for Chris Ward (7-11 added 14 Dec 2026 after the Rule 147 checks; page version 2); **private until the QA lead shares it** (Share menu: ShopView = Viewer, Chris Ward = Editor).

## Suite
- 252 cases (218 functional, 1 held functional for SV-9356, 33 design); 240 on 14 Dec morning + 12 from the Rule 147 checks. Authoring: `authoring/` (`build.py` → `FINAL-DRAFTS.json`, problems 0).
- Gates: readiness check 240 / hard problems 0; text inventory 695 strings, 0 unclassified; visual inventory 106 pictures, 105 covered + 1 not testable;
  divergence register 45 rows; spec_to_design_check exits 1 only on rows waiting for the question page to be shared.
- Held on PO questions: S6-36 (Q1), D-90 (Q2), D-91 (Q3), D-92 (Q4), D-93 (Q5), S8-24 (Q6). Also held: S2-30, S6-38, S6-39, S6-40, S8-25 (Q7); S5-29, S5-30 (Q8); S7-23 (Q9); INV-07, INV-08 (Q10). Q11 holds no case.
  Before/after cases S10-01..04, 06, 08 are HOLD under Rule 149: the "before" is taken on staging BEFORE this feature is deployed to staging, the "after" on staging once it is deployed.
- TMS: see "TMS write" below.

## Outstanding
- Share the question page with Chris Ward; then register rows become QUESTION-SENT.
- Tech plan not received.
- 🔴 Rule 149: someone must take the staging "before" pictures for S10-01..04, 06, 08 before this feature is deployed to staging.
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

## TMS update (14 Dec 2026, QA lead: "Case fixes: Named set", "WO checks: Yes, named set")
- 9 cases updated in place, each read back equal (`tms-2026-12-14/ops-update-2026-12-14.jsonl`, script `tms-2026-12-14/update_tms_wsr.py`,
  result `tms-2026-12-14/update-result-2026-12-14.json`): S5-01 C10006032, S10-01 C10006151, S10-02 C10006152, S10-03 C10006153,
  S10-04 C10006154, S10-06 C10006156, S10-08 C10006158 (Rule 149: staging on both sides; S5-01/S10-03 "nobody has ever changed/renamed"),
  D-01 C10005958 ("before the release" removed), S4-11 C10006029 (Rule 147 check 4: colored work orders and No Color not in Sort By).
- 12 new cases (Rule 147 checks 1-3): S2-29 C10006484, S2-30 C10006485, S2-31 C10006486, S5-29 C10006487, S5-30 C10006488,
  S6-38 C10006489, S6-39 C10006490, S6-40 C10006491, S7-23 C10006492, S8-25 C10006493, INV-07 C10006494, INV-08 C10006495.
- Run 89: S2-29 and S2-31 added (the other 10 are held on questions 7-10); S5-01, D-01 and S4-11 moved to their new versions
  (`POST /runs/89/items/update-version`; run had 0 results). Run 89 now 230 items.
- Rule 142: before `tms-2026-12-14/snapshot-before-upd-10000203.json` (240 cases, 228 run items, 0 results); after and compare:
  `tms-2026-12-14/snapshot-after-upd-10000203.json`, `tms-2026-12-14/compare-upd-2026-12-14.txt`.
  Compare result (14 Dec 2026): 252 cases, 230 run items, 0 results; results added meanwhile 0; nothing lost; the only changes are the 9 cases we edited (version 1 to 2, by account 4, all in the op log), the 2 run items we added, and 3 run items moved to the newer version (S5-01, D-01, S4-11) as intended. No one else's work touched.
- Question page: questions 7-11 written (database) and page republished with their pictures (version 2); held_cases filled with the ids above.

**14 Dec 2026 — QA lead decisions:** Rule 128 ticket footers (test-case and run links at the bottom of the epic's tickets) are SKIPPED for this suite, by his acceptance of my recommendation. Vlad has already been told about the changes (QA lead, 14 Dec 2026). Staging before-pictures (Rule 149): nothing is waited on from him; the cases tell the tester to take the "before" screenshot on staging before the feature is deployed there.
**14 Dec 2026 — Chris answered questions 1–11** (verbatim: `po-answers-2026-12-14/CHRIS-ANSWERS-1-11-2026-12-14.md`); PRD now **v18** (`sources/CONFLUENCE-826802177-v18-read-2026-12-14.md`, diff `sources/prd-diff-v16-to-v18-2026-12-14.txt`). Case update NOT started: waiting for the QA lead's choice of named set or full pass (Rule 122 amended).
**14 Dec 2026 — PRD v18 named set DONE in TMS** (QA lead: "I will follow your suggestion"; `tms-2026-12-14/update_v18_wsr.py`, result `v18-result-2026-12-14.json`): 18 cases rewritten top to bottom and read back with 0 mismatches — S2-06 C10005986, S2-10 C10005990, S2-22 C10006002, S2-30 C10006485, S5-29 C10006487, S5-30 C10006488, S6-36 C10006095, S6-38 C10006489, S6-39 C10006490, S6-40 C10006491, S7-23 C10006492, S8-24 C10006142, S8-25 C10006493, INV-07 C10006494, INV-08 C10006495, D-06 C10006169, D-07 C10006170, D-90 C10006193. D-91 C10006194 soft-deleted (Q3 (b)). Run 89: 13 released cases added, 5 changed cases moved to their new version, 243 items, none lost, 0 results. Library now reads PRD v18 (166 codes, 24 messages; 0 build problems). WO question page: all 11 answered and acted on (row removed from PO-QUESTIONS-OPEN). D-92 C10006195 and D-93 C10006196 soft-deleted 14 Dec 2026 (QA lead: "I will follow your recomendation"; `tms-2026-12-14/delete_d92_d93.py`); library now 249 cases, 0 held.

**15 Dec 2026 — S10 cases moved to staging with their "before" pictures (QA lead: "5. OK" to: move them, and the Tech user does the Explore
AccountingHub step).** Script `tms-2026-12-14/update_stg_s10.py`, result `stg-s10-result-2026-12-15.json`, ops log `ops-stg-s10-2026-12-15.jsonl`.
- Folder 10000233 "To be Run On Staging" created under 10000203. S10-01 C10006151, S10-02 C10006152, S10-03 C10006153, S10-04 C10006154,
  S10-06 C10006156, S10-08 C10006158 rewritten top to bottom (records named: S3-43753/43754/43755/43756 at Staging Lethbridge - 4310,
  S1-43757 at DVI Test; sign-in as the same DEV MODE user the pictures were taken with; computer time zone; dates of the shifts), each read
  back equal, moved there. S10-08 split (Rule 136): new S10-09 C10006524 "The Explore AccountingHub page's selected item draws deeper",
  done as the DEV MODE Tech user at Staging Heavy Duty - 9919.
- Before pictures attached under plain names (`staging-before-2026-12-14/attach/`, attachments 9115–9124): the original file names carry
  case numbers, which the readiness check refuses in tester text.
- Run 89: the 7 added (none had been in it, all were held), 243 → 250 items, 0 results, nothing lost. Run 93 (nightly, not ours) untouched.
- Library 250 cases, 0 held, readiness 0 hard problems.
- Rule 142 check (`compare-stg-2026-12-15.txt`): 7 flags, all intended — the 6 cases edited by us (user 4) and moved to 10000233, and run 89
  243 → 250 untested. 0 results anywhere before or after, no run item re-pinned, run 93 (nightly, not ours) unchanged.
