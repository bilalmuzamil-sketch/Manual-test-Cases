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

## 7 Dec 2026 (afternoon): Chris's answers, PRD v22, tech plan (QA lead: "Named set (Recommended)"; step fix "Yes, same write")
- Chris answered 1-15 (`po-answers-CHRIS-2026-12-07.md`); PRD v22 published 14:25Z with them (`sources/PRD-DIFF-v21-to-v22-2026-12-07.txt`).
- Tech plan (4 Dec, on PRD v21) read in full (lines 76-575 are the PRD v21 text word for word apart from 17 headings with ticket keys,
  checked by script 7 Dec); findings `answers-2026-12-07/TECH-PLAN-FINDINGS-2026-12-07.md`.
- Written (`answers-2026-12-07/apply_answers.py`, before/after run snapshots: 0 results anywhere; only our edits): 62 cases updated
  (32 named set incl. all 11 held cases released; 30 Rule 135 one-field-per-step splits of my own 7 Dec morning cases), 21 new
  (10005880-10005900), 10005574 moved to "Not runnable" (held, q22), 10005656 back to its story folder. 374 cases live.
- Run 70: 350 (31 added, 2 removed with no results, 48 moved to the latest version).
- Question page: questions 16-25 added (7 Dec); held on them: 10005654 (16), 10005574 (22), 10005881 (23), 10005891 (25).
- Defects Chris asked for (answers 6, 7, 14): wait for a Ship To QA build (QA lead).
- Skill 23 sheet: `TECH-PLAN-IMPACT-SHEET-2026-12-07.md`.

## 7 Dec 2026 (evening): answers 16-25, PRD v23 (QA lead: "Named set (Recommended)")
- Chris answered 16-25, all (a); 24: "Yes. Dipesh updates the tech plan to the latest PRD version." PRD v23 (18:28Z) writes them in
  (`sources/PRD-DIFF-v22-to-v23-2026-12-07.txt`).
- Written (`answers2-2026-12-07/apply_answers2.py`; before/after snapshots: 0 results, only our edits): 10 updated (10005654, 10005881,
  10005891 released; 10005548, 10005885, 10005574 not-runnable hold reason, 10005706 split, 10005707, 10005846, 10005751 usual-tax
  toast), 6 new 10005902-10005907 (10005907 held on question 26). 380 cases live. Run 70: 358.
- Question 26 added to the page (whether a tax toast shows when a pick leaves the tax as it was).
- Differences sheet updated (no rows waiting on Chris).

## 8 Dec 2026: answers 26, changed 4, PRD v24 (QA lead: "Named set + 4 fixes (Recommended)"; question 27 "Add it")
- Written (`answers-2026-12-08/ship-to/apply.py`; before/after snapshots: 0 results; only our edits; the other run holding Ship To cases is
  the nightly run, not ours): 7 updated (10005907 released; 10005760 credit row with a blank Ship To; 10005596; 10005701, 10005704,
  10005705, 10005709 given their missing first step), 7 new 10005915-10005921. 387 cases. Run 70: 366.
- Question 27 added and answered (a) the same day: a held address counts when it is added, a one-off may use any Name ("PRD v25
  S3-N6; SV-13629 updated"). At reading the PRD page still showed v24: confirm v25, then write its 2-3 cases.
- Differences sheet: finding 13 now A (partly) + B (partly), risk Medium; rows 12, 14 updated; nothing waiting on Chris.
- 8 Dec 2026 (later): PRD v25 (13:42Z) adds answer 27 to S3-N6; all 387 cases checked, none changed. New 10005925-10005928 ("Name
  already used" for held addresses in Edit Customer and Edit Asset; a one-off may reuse a Name). 391 cases; run 70: 370 (snapshots: 0
  results, only our additions). Question 28 added to the page (held delete/rename and the Name), no case held.
- 8 Dec 2026 (evening): question 28 answered (a) (a held delete or rename frees the Name before Save); PRD unchanged (v25). New
  10005929 (delete, then reuse the Name) and 10005930 (rename, then reuse the Name). 393 cases; run 70: 372 (snapshots: 0 results,
  only our additions). No question open.

## 9 Dec 2026: updated tech plan link, PRD v26, Verify Phase tasks
- The plan link (PowerTools md-viewer 3bb84292…) needs a ShopView Google sign-in; not read. Waiting on the QA lead for the .md file.
- PRD v26 (8 Dec 15:23Z) only writes in answer 28 (S3-N6). Saved with its diff.
- The Verify Phase tasks were rewritten on 8 Dec to PRD v26; SV-13940 (Phase 0) is new. Compared in techplan-2026-12-09/FINDINGS-2026-12-09.md:
  4-5 new cases and 2 changed (10005929, 10005930) proposed; one wording difference (SV-13856 phone format) for the sheet. Nothing written yet.
- QA lead, 9 Dec: "Wait for the plan file". Nothing is written to TMS until the updated plan is read in full; then the 6 items above plus anything from the plan go in one pass.
- 9 Dec 2026 (later): the QA lead uploaded the updated plan (8 Dec, PRD v25). Read in full (unchanged lines read 7 Dec; every changed line
  today). QA lead: "Write the 8 (Recommended)", "Add it (Recommended)". Written (techplan-2026-12-09/apply.py; snapshots before/after:
  0 results, only our edits): 10005929, 10005930 rewritten (Save and reopen added); new 10005931 (held changes in order), 10005932 and
  10005933 (asset: edited / deleted before Save), 10005934 (Customers list with a default Ship To), 10005935 (one-off street, no toast),
  10005936 (banner city of several words). 399 cases; run 70: 378. Folder currency note re-stamped 12/09/2026.
- Question 29 (phone format countries; plan Phase 6 tests and SV-13856 vs PRD S3-R11) added to the question page; nothing held.
- Differences sheet: rows 22-27 on Findings and the settled tab (groups now A 4, B 7, C 13, D 3, E 1), Summary updated.
- PowerTools: an svpt API key reaches /api/v1/test-plans; no API route found for md-viewer pages. Key kept in /tmp only.
- 9 Dec 2026: question 29 answered (a); S3-R11 stands; no case change; sheet row 22 now group A; nothing waiting on Chris.
- 9 Dec 2026 (QA lead "Yes"): run 70 now holds all 399 library cases (21 held/not-runnable added; snapshots: 0 results). 10005574 shows its
  old folder in the run (moved to "Not runnable" after it was created; TMS shows the folder of the saved version until the next real edit).

## 15 Dec 2026: V1 source check (QA lead: "V1 (Recommended)")
- Report `source-check-2026-12-15/REPORT-2026-12-15.md`; per-case verdicts `VERDICTS-2026-12-15.json` (395 CONFIRMED, 4 CHANGE, 0 RETIRE, 0 NEW).
- PRD still v26. Design moved to 1796968864-d309: only tax-this-customer redrawn ("Tax changed back to your usual tax.", now matching PRD S9-R5).
  New picture `design-2026-12-15/st-p05-tax-this-customer-1-new-2026-12-15.png`. Tickets: only SV-13856 changed (phone format now matches S3-R11);
  ticket_sweep exit 0 (TICKET-SWEEP.json added). Plan 8 Dec still newest. Question page unchanged (29, last answer 9 Dec). TMS: 399 live, all ours, none edited since 9 Dec.
- CHANGE (picture swap; notes about the earlier toast removed): 10005647, 10005702, 10005707, 10005846. `apply_pictures.py` dry run done, readiness 0 problems.
  Waiting on the QA lead's permission before any TMS write (then re-stamp the currency note 12/15/2026).
- 15 Dec 2026 (QA lead: "Yes, update the 4 cases and the currency note"): written by apply_pictures.py. Picture uploaded as attachment 9171;
  10005647 (v2), 10005702, 10005707, 10005846 (v3) were read back OK: new picture in, old picture and earlier-toast notes out, other fields unchanged.
  Folder 10000170 note now reads "current as of 12/15/2026" (read back). Rule 142 before/after compare: 6359 run items, 0 results, 4 flags =
  exactly our 4 edits, no run item moved to a new version (source-check-2026-12-15/compare-2026-12-15.txt). Run 70 unchanged (399).

## 17 Dec 2026: PRD v27/v28 and design 1797517748-0a6c (Dipesh's Counter Sale question to Chris)
- Sources: PRD v28 (S1-N2: Counter Sale's Edit Customer shows no Ship To field; v27 S2-R2: "Change" on its own line under the address,
  computer and phone). Chris's Confluence reply 1089830913. Design: only customer-change, customer-counter, customer-page changed. Findings
  `currency-2026-12-17/FINDINGS-2026-12-17.md`.
- QA lead: "Just the 11 (Recommended)"; state check "Requirements only (Recommended)". Re-read: 10005628 and 10005850 need no change (no quotes
  block in this suite; behaviour and pictures unchanged), so not written. QA lead "OK" to swapping the older pictures on 12 more cases.
- Written (Rule 142 before snapshot: 7556 run items, 0 results): rewritten 10005549, 10005809, 10005550, 10005552, 10005801, 10005804,
  10005554, 10005872; NEW 10006532 "On a phone, Change shows on its own line under the Ship To address" (S2-R2); pictures swapped on 10005528,
  10005529, 10005553, 10005557, 10005559, 10005560, 10005614, 10005636, 10005637, 10005660 (10005529/10005553 also lost the old dark pictures).
  New attachments in apply-result-2026-12-17.json. All read back OK. Run 70 = 400 (10006532 added); 18 untested entries repointed to the new
  version. Folder 10000170 note "current as of 12/17/2026".
- Question 30 (list order) NOT sent: the design caption says saved addresses list "A to Z"; 10005804 keeps A to Z.
- Missed in the morning findings; QA lead 17 Dec "Yes, fix both" -> written (10005805 v2, 10005877 v4, run 70 entries repointed): 10005805 ("beside" -> "under") and 10005877 ("follows the last word" ->
  own line; old dark picture off). `apply_pictures_v28.py` with TWO=1.
- Chris's 3 defect requests (answers 6, 7, 14; DEFECT-NOTES-2026-12-07.md): still not filed (QA lead 7 Dec "Wait for a QA build"); Jira
  search 17 Dec found no existing ticket.
- Rule 142 final compare (before vs final, compare-final-2026-12-17.txt): 7556 run items, 0 results added or lost; 21 flags = our 20 edited
  cases + run 70 total 399 -> 400 (new 10006532); 20 run items repointed, all ours in run 70; nightly runs untouched.

## 18 Dec 2026: PRD v29 (Chris Ward's review answers) — named set written

- Source: Chris Ward's review sheet (claude.ai artifact D96vmL5PwxUjYoHpeFc8CP, rev 5) and PRD Confluence 1044676610 v29 (2026-12-17). Findings: `currency-2026-12-18/FINDINGS-2026-12-18.md`.
- QA lead, 18 Dec: "Named set: 1 + 12 (Recommended)"; state check "Requirements only (Recommended)".
- Case-creation answers (Rule 153 did not apply: update, not a new feature): scope named set; state check requirements only.
- Rewritten top to bottom: C10005742 (v2; adds "every header label stays on one line", S11-R9).
- New: C10006533 (N1, S9-N2 0% tax) · C10006534 (N2, S9-N2 all settings off) · C10006535 (N3, S9-R8 labor off for customer) · C10006536 (N4, S9-R8 off in both) · C10006537 (N5, S9-R8 Ship To tax's own Tax Parts) · C10006538 (N6, S9-E1 invoiced no longer blocks delete) · C10006539 (N7, S8-R5 reopen after tax deleted) · C10006540 (N8, S11-R9 matches own address) · C10006541 (N9, S11-R9 matches only Bill To) · C10006542 (N10, S11-R9 header labels) · C10006543 (N11, S12-R3 one tax entry) · C10006544 (N12, S12-R3 Ship To unchanged).
- Tax setting labels from the ShopView code (TaxDialog.vue, CustomerDialog.vue): "Tax Labor", "Tax Parts", "Tax Shop Supplies"; "Edit Tax" with "Delete".
- Run 70: 400 → 412 (union only); C10005742's untested entry repointed; folder note "current as of 12/18/2026".
- Rule 142 snapshots: before 400 cases, 20 runs, 7957 run items, 0 results; after/compare in `currency-2026-12-18/`.

## 18 Dec 2026: SV-14445 follow-up (Rule 147 checks 6 and 7) — 7 new cases, questions 30-32
- New (run 70 412 -> 419, union only, each read back equal): C10006550 Create Invoice right after a Ship To change (held q30), C10006551
  discount warning while saving (held q30), C10006552 two quick picks (held q31), C10006553 Print Work Order right after a change (held q32,
  folder 10000181), C10006554 Change Customer right after a change (folder 10000178), C10006555 double-click a saved address, C10006556 refused
  change keeps the old Ship To without a reload. Question page questions 30-32 added 18 Dec. `PATH-MAP.md`, `TECH-PLAN-RISK-MAP.json`
  (11 lines; line 1240 replica-lag window marked not hand-testable pending the QA lead); `timing_coverage_check.py` PASS.
- Not covered yet (check 6): S5-R9 saved-address edit on the card then picking it before the save ends — put to the QA lead.

## 18 Dec 2026 (later): S5-R9 timing case and tech plan line 1240
- QA lead, 18 Dec: "2. Yes" (add the S5-R9 case to run 70), "3. AGree" (line 1240 not hand-testable). Same named-set pass: state check requirements only, no live-build check.
- New: C10006557 "Picking a saved address right after editing it uses the edited address" (folder 10000175; held on question 33, added to the
  question page 18 Dec). Readiness 0 hard problems; `timing_coverage_check.py` PASS (6 timing cases). Run 70 419 -> 420, union only, none lost.
- `TECH-PLAN-RISK-MAP.json` line 1240 recorded as agreed; `PATH-MAP.md` S5-R9 row now names C10006557. Files and Rule 142 photos: `s5r9-2026-12-18/`.

## 18 Dec 2026 (evening): PRD v30 (Chris Ward's review answers Q7-Q9) — named set written
- Sources: review sheet D96vmL5PwxUjYoHpeFc8CP revision 12 (Q1-Q9 answered, text fixes 1-5, "What stays the same"); PRD v30 (18 Dec, 4 changes:
  S8-R5, S12-R4 export shift and search, S13-R3 wording, release-day list). Findings: `currency-v30-2026-12-18/FINDINGS-2026-12-18.md`.
- QA lead: "Named set (Recommended)", state check "Requirements only (Recommended)", "No, case writing only (Recommended)".
- Rewritten top to bottom: C10005758 v2 (export: Ship To after Customer, then Labor Total; run 70 entry repointed, no result).
- New: C10006560 (S8-R5 split with a hand-picked tax takes the Ship To tax), C10006561 (S12-R4 report search ignores the Ship To; labels
  "Search"/"Type to search", "No record matches the search ..." from ShopView 9bacf397), C10006562 (S10-R7 invoiced work order unchanged when its
  saved address is deleted; the review found the build marks such jobs as changed).
- Run 70: 420 -> 423, union only, none lost; folder note re-stamped 12/18/2026. Questions 30-33 on the Ship To question page still unanswered.

## 18 Dec 2026 (late): questions 30-33 answered (all (a)), PRD v31/v32 — 6 cases rewritten
- Chris Ward on the question page, 18 Dec 17:30 UTC: 30 (a) "Same as the Bill To fix in SV-14445...", 31-33 (a) "Added to PRD v32."
  PRD v32 (15:59 UTC): S5-E3, S5-E4, S5-E5 added, S11-R9 extended. PRD v31: the portal's invoice page shows the printed invoice (Dipesh).
- QA lead: named set, requirements only, case writing only. Rewritten (v2, each read back equal, run 70 entries repointed, no results):
  C10006550, C10006551 (S5-E3), C10006552 (S5-E4), C10006553 (S11-R9), C10006557 (S5-E5) released from hold; C10005777 now expects the
  Ship To on the portal invoice page. Run 70 stays 423, none lost. No Ship To PO question is open now.

## 22 Dec 2026: V1 source check + staging "before" data (QA lead: "Once you are done ensure that the Ship To test cases are source verified and have the STaging Snapshot/Before data if needed by any test case.")
- Answers: "V1 (Recommended)"; scope "Rewrite only what needs it (Recommended)" (every case checked against every source in full; CHANGE cases rewritten top to bottom); state check "From the requirements only (Recommended)"; staging "Yes, staging only (Recommended)" (TMS moves/pictures wait for his yes on the change list).
- Last full source check 15 Dec 2026 (PRD v26); named-set passes since for PRD v27-v32 (last 18 Dec). Run 70 = 423.
- 22 Dec result (read only, `source-check-2026-12-22/REPORT-2026-12-22.md`): PRD v33 (S9-N2 fee rule), design unchanged (1797919764-a259, 66 files hash-identical),
  review sheet rev 14 (Q10-Q12 open with Chris), plan revisions 8-10 not held. 423 cases: CONFIRMED 396 + 9 watch, CHANGE 16 drafted
  (S9-N2: 10006533/34; close X instead of a missing "Cancel": 10005532/35/39/649/666; staging both sides: 10005772/76/85-90/97),
  CHANGE held 2 (10005546/47 Edit Work Order, question 34), NEW 2 (S9-N2 taxable fee). Draft questions 34-36. Staging before data for 9 cases
  (`STAGING-NEEDS-2026-12-22.json`); no "To be Run On Staging" folder yet. Readiness 0 hard problems; timing PASS; ticket sweep exit 0.
  Rule 142 photo: 24 runs, 9,250 items, 0 results. Waiting on the QA lead's yes for the TMS write and the staging job.

- **22 Dec 2026, Part B (staging "before" + write dry run):** Staging v26.50.3-b388dda has no Ship To (checked 10:21 UTC). Made on Staging Heavy Duty - 9919, per case: a role, a user and the records (`staging-before-2026-12-22/MANIFEST.md`): S2-48471 to S2-48477, invoices INV-S2-48471/73/74/75/76. Pictures are done for C10005785 (4) and C10005790 (1). C10005788 needs records only. The pictures for C10005786/87/89/97/76 are not taken yet: the staging sign-in expired at 10:37, and the new sign-in is a shared session. C10005772 needs the QA lead (invoice to QuickBooks plus his Intuit session). The document design setting was changed for 47 s and set back to modern (read back 10:36 and 10:52). Drafts name the real records and carry "pictures: staging-before-2026-12-22". Readiness check: 0 hard problems. TMS write dry run (`tms-2026-12-22/`, NOT applied): 10 updates, 2 new, new folder "To be Run On Staging" with 3 moves, run 70 union add of the 2 new cases, currency note 12/22/2026. The 6 staging cases without pictures are held back.

- **22 Dec 2026, Part C (rest of the staging "before" pictures, coordinator's go-ahead):** private staging sign-ins into /tmp/cln-st (switching user rotates the cookie and the app's Exit ends the session, so one sign-in per case user). Staging moved to v26.50.4-9ad9e84; Ship To still absent (11:46 UTC). Pictures taken as each case's own user: C10005786 Finance tab (S2-48477: Subtotal $100.00, GST $5.00, Total $105.00), C10005787 Customer card (S2-48472; no expand control today), C10005789 Sales Tax Collected + export (S2-48473/74 paid in cash 12:01 UTC so they show), C10005797 Edit Asset close (closes at once, no question), C10005776 AccountingHub invoice S-48476. C10005772: role/user/customer made, invoice S2-48482 ($116.03, 11:22:43 UTC) not in QB Unexported; pictured in QuickBooks STAGING Canada (one copy, billing address only; nothing saved). C10005595 look: New Customer saves with Country cleared; "ST-S-10005595 Shop" kept. Drafts updated (no pictures pending), readiness 0 hard problems, timing PASS on tech plan rev 10, offline dry run (no TMS key in the container): 16 updates + 2 new, 11 pictures, 9 moves. Not applied.

## 22 Dec 2026 — Ship To QA environment named by the QA lead
- QA lead (22 Dec 2026): "Qa environment for ship to. https://sv13430.qa.shopview.com".
- App https://sv13430.qa.shopview.com, API host https://sv13430api.qa.shopview.com (branch SV-13430). Build marker read 22 Dec ~12:40 UTC: **v26.50.3-2d2209a**.
- **QuickBooks tests for Ship To run on https://qb1.qa.shopview.com** (settings page https://qb1.qa.shopview.com/administration/QuickBooks). QA lead, 22 Dec 2026: "From the back end it is connected to the same Shipto environment. Location which is connected to Quickbooks is South Dallas Service center." Site answers (HTTP 200) and shows the same build marker as sv13430, v26.50.3-2d2209a, read 22 Dec. Not signed in yet: the QuickBooks connection itself is not seen by us. The PRD review page's line "the Ship To test site isn't connected to QuickBooks" is about sv13430.
- It covers the QuickBooks sync cases C10005761 to C10005768 and C10005770. C10005769 needs an organization with no QuickBooks, C10005771 is not runnable by hand, C10005772 runs on staging. Case text stays general (no site or company named), as the QA lead asked on 22 Dec.
- **QuickBooks companies, looked at 22 Dec 2026 15:28 UTC (no change made):** "QA 1 US" (id 9341457601040853) opens with the sign-in the QA lead sent; its Sales Tax page still shows the two set-up steps ("Double-check your business address", "Tell us who collects your tax"), so automated US sales tax is not set up there; its newest listed invoices are S11585-/P11585- (an older branch), none from sv13430. qb1 has no US location (qb1-mapping-2026-12-22/MAPPING.md), so nothing on qb1 sends to QA 1 US today: C10005767 and C10005768 need a US location connected AND that set-up finished.
- Sign-in proved: dev quick-login {"key":"admin"} with the QA lead's sv_sso_session answers 200 + PHPSESSID (session kept in /tmp/cln-qa13430 only).
- Use: labels and navigation only (Rule 57) and Build Verification; never a source of expected results. A QA hostname serves whatever branch is deployed — re-read the marker before relying on anything seen there.

## 22 Dec 2026: TMS write applied (QA lead: "Yes, write both to TMS and add the questions") — source check + tech plan rev 8-10 merged
- Rule 59: PRD Confluence 1044676610 still v33 (Chris Ward, 21 Dec 13:02 UTC) just before the write. TMS reached through the proxy (TMS_API_KEY=dummy).
- Writer `tms-2026-12-22/write_all.py` (merged `techplan-2026-12-22/DRAFTS-TECHPLAN-2026-12-22.json`; new cases to their own folders; refs take the
  draft's). Gates: readiness (both draft sets) exit 0, timing PASS. Live dry run then `--apply` 12:23-13:03 UTC.
- **Updated 18** (all ours, user 4; read back equal): C10006533, C10006534, C10005532, C10005535, C10005539, C10005649, C10005666, C10005613
  (refs + SV-13629), C10005936, and the 9 staging cases C10005785-C10005790, C10005797, C10005776, C10005772 with 11 staging "before" pictures
  (captions: when, staging version, user, location, app and browser time zones), moved to the NEW folder **10000258 "To be Run On Staging"**.
- **Created 17** (into run 70): C10007801 N1, C10007802 N2 (10000179); tech plan drafts TP22-N1..N15 = C10007803..C10007817
  (N12 = C10007814 in Public API 10000186; **N13 = C10007815 held on question 37**, AUTOMATION: HOLD, as the 18 Dec held cases were).
- Run 70: 423 -> **440** (union only); the 18 updated cases' untested items moved to the new versions; every other run (71-85, 93-98, 102, 105)
  kept its pinned versions. Folder note "current as of 12/22/2026".
- **Rule 142:** before/after snapshots 9,250 items: 0 results before, 0 after, none lost or added; the only differences are the 18 cases we
  edited and run 70's 17 additions (`result-2026-12-22.json`, `readback-2026-12-22.json`).
- Question page: questions **34-39 added** (`questions-2026-12-22/`; page intro dated line, as for 29 and 30-33 — the page has no colours);
  1-33 untouched and still answered. `build/PO-QUESTIONS-OPEN.md` row added.
- Sheet rows TP-76..TP-96 kept locally only (`TECH-PLAN-SHEET-ROWS-LOCAL.json`, drafts replaced by their C-ids); no Google Sheet write.
- "ST-S-10005595 Shop" kept on staging (coordinator OK; reason in `staging-before-2026-12-22/MANIFEST.*`).

## 22 Dec 2026, evening - approved write done, PRD v36
- **Written to TMS (QA lead's yes, 22 Dec):** C10007813 (step 1 and results) and new **C10007818** "Create Invoice on the lines bar uses the Ship To just picked" (draft key V35-12). Run 70 now holds 441 cases, all untested. Rule 142 comparison: only these two changes, no result touched. Evidence: `tms-2026-12-22b/result-2026-12-22.json`.
- **PRD v36 (22 Dec 15:43 UTC)** read and diffed (`sources/PRD-DIFF-v35-to-v36-2026-12-22.txt`): S10-R9 (documents the user can't edit first; first 10, then "Show all") and S10-N5 (Update All refused above 500). No earlier case contradicts them; five drafts V36-1..V36-5, question 42 drafted. **The suite is NOT current with v36 until the change list is approved and written.**
- QuickBooks US and Canada side by side: `quickbooks-matrix/QUICKBOOKS-US-CANADA-MATRIX.md`.

## 23 Dec 2026 - change list written to TMS (QA lead: "Yes, do all of it for Ship To")
- 21 cases reworded, 33 created (C10007819-C10007851; map in `tms-2026-12-22b/write-state-2026-12-23.json`), C10005546 and C10005547 taken out of run 70 and soft-deleted (copies `tms-2026-12-22b/retired-copy-*.json`). C10007825, C10007826, C10007838, C10007839 sit in "Not runnable by a manual tester" and are not in run 70.
- Questions 40-43 added to the Ship To question page; only C10007827 is held (question 40).
- PRD still v36 at the write (last edit 22 Dec 15:43 UTC). Developer's QA handoff on SV-14691 read (video subtitles in full): no change to any case.
- Handover for build verification: `build/handoffs/SHIP-TO-FOR-BUILD-VERIFICATION-2026-12-22.md` (READY).
- **Rule 142 check, 23 Dec:** 9,268 run items before; no item had a result; 0 results, assignees or edits lost. Run 70 went 441 -> 468 (29 added, 2 deleted ones removed). Deleting C10005546 and C10005547 also took their untested entries out of 22 other runs (71-73, 75-85, 93-98, 102, 105); nothing else in those runs changed. Evidence `tms-2026-12-22b/result-2026-12-23.json` and the before/after snapshots.

## 23 Dec 2026 - tech plan revision 11 checked (Phase 11 @ c9e7e74, PRD v36); nothing written to TMS
- PRD still v36; no new ticket. Test sites: sv13430 v26.50.4-8e20e02, qb1 v26.50.3-2d2209a: neither has Phase 11.
- Drafts `techplan-2026-12-23/DRAFTS-TP11.json`: 1 edit (C10007815, one precondition), 5 new (TP11-1 to TP11-5). Readiness 0 problems, timing PASS. Waiting for the QA lead's yes.
- Tests to check again: `techplan-2026-12-23/RECHECK-LIST.md`. PO questions 46-49 drafted there (44 and 45 were added to the page by the build verification session).
- The build verification session stamped 436 Ship To tests on 23 Dec (08:28 UTC): any write starts from a fresh read.
- SR-2 (two users deleting the last two documents at the same moment) is left to the developer: it cannot be done by hand.

## 23 Dec 2026 - written to TMS (QA lead: "Yes, do both for Ship To")
- Step 4 of C293 to C299 corrected (Edit Customer closes at once, S1-R11). Not our tests; owner's format kept. C295 is Automated: Vlad to be told.
- C10007815 edited; C10007881 to C10007885 created and added to run 70 (468 -> 473). Questions 46 to 49 added to Chris's page.
- Evidence `tms-2026-12-23-tp11/` (before-copy, ops log, snapshots). Tests to verify again: `techplan-2026-12-23/RECHECK-LIST.md`.
- 23 Dec 2026, later: C10007825, C10007826, C10007838, C10007839 added to run 70 (QA lead's yes). Run 70 = all 477 tests of the folder; the 473 earlier entries and 12 results unchanged. Evidence `tms-2026-12-23-run70-add4/`.

## 23 Dec 2026, 11:30 UTC - Phase 11 is on sv13430 and qb1 (v26.52.0-4188232)
- Hourly check ended and deleted. PRD still v36 (last changed 22 Dec 15:43 UTC).
- Three fixes after c9e7e74, read in the branch: 85f70a89d0 and ced47626d4 (tax "in use" refresh after a document is deleted; no visible change to C10007807/C10007829), 432980ce0a (a copied address's tax counts as given, not pre-selected: closes the gap C10007882 tests; and history shows the Ship To when the customer could not be read again). No test wording changes.
- Handed to build verification: 12 waiting tests, 32 to repeat, C10005698, C10006539, C10005594.

## 23 Dec 2026, afternoon - Chris answered 40-49; PRD v37; change list drafted, nothing written to TMS
- Answers 40-49 all (a); PRD Review 13, 15, 16 all A; PRD v37 (13:34 UTC) carries them (`sources/PRD-DIFF-v36-to-v37-2026-12-23.txt`).
- `answers-40-49-2026-12-23/CHANGE-LIST.md`: 7 tests changed, 18 new, none deleted. Readiness 0 problems, timing PASS. V37-9, V37-17, V37-18 cannot be run by hand (own folder, like C10007826).
- Build changes still to come from the developer (not on v26.52.0-4188232): S3-N3/S5-R10/S6-N1 (Address 2), S4-R3, S5-E3, S10-N5 (message at once from Edit Customer).
- Question 50 drafted (`q50-DRAFT.json`), not on the page.
- C293-C299: the build verification session already corrected both remaining lines and told Vlad about C295; our draft message is not needed.

## 23 Dec 2026, 14:14 UTC - PRD v37 change list written to TMS (QA lead: "Yes, do all three for Ship To")
- 7 cases edited (C10005674, C10005675 back in 10000177, C10005699 back in 10000178; folder 10000259 is empty), 18 created (C10007889-C10007906), added to run 70 (477 -> 495). Question 50 is on Chris's page (nothing held on it).
- Rule 142: 594 run entries in 24 runs before and after, none gone, 38 results before and after. Four entries of run 70 with no result moved to the new version; C10005674, C10005675, C10005699 keep the old version because they hold a "Retest" result: the QA lead must say yes to moving them.
- `snap_fast.py` searches the other runs with q=C<id> (54 s instead of 5 min; proven equal to the full read).
- Open point: the build verification session found that QuickBooks holds no country for a Canadian credit (C10007838, waiting for the QA lead). C10007905 step 6 has the same words, so the same decision covers it.
- PRD v37 leftover: the "State by action" table still says an Invoiced document "Keeps its Ship To" at Change Customer, while S8-N2 now says it has no Change Customer. Tests follow S8-N2.
- What to verify: `tms-2026-12-23-v37/RECHECK-LIST.md`.

## 23 Dec 2026, later - QA lead: "Yes, do both for Ship To"
- Run 70 entries of C10005674, C10005675, C10005699 moved to the newest wording (Retest results kept). Sentence "QuickBooks does not show the country of a Canadian address." added to C10007838 (v5) and C10007905 (v2). Rule 142: 565 entries, 38 results before and after, only these five entries moved. Evidence `tms-2026-12-23-v37b/`.

## 23 Dec 2026, evening: Chris answered 50, 51 and review 18-20 (PRD v38)
Change list and drafts: `answers-50-51-2026-12-23/CHANGE-LIST.md`, `DRAFTS-V38.json` WRITTEN to TMS 18:25 UTC with the QA lead's yes: C10007897 and C10005674 edited, C10007907-C10007915 created; run 70 = 504. C10007903, C10005890 (retired) and C10007895 were done by the build verification session on the QA lead's order; our drafts for those three were not used. Rule 142: no result lost (`tms-2026-12-23-v38/`). What to verify: `tms-2026-12-23-v38/RECHECK-LIST.md`. No Ship To question is open.

## 26 Dec 2026 - Stefan's test list (SV-13430 comment 84906) compared with run 70
- Ship To is on staging (v26.52.3-96e24f7); release planned Tuesday 29 Dec. PRD v42 read; its changes since v38 were already covered.
- 18 tests created (C10008127 to C10008144) and added to run 70 (506 -> 524); no existing test changed; Rule 142: 534 entries and 807 results unchanged. Coverage: `stefan-comment-2026-12-26/COVERAGE.md`; evidence `tms-2026-12-26-stefan/`.
- None of the 18 has been run on a build. C10008132, C10008133 and C10008134 need staging (Google suggestions).
- QA lead, 26 Dec: the 18 tests are in their own folder "Stefan's check list" (section 10000265, inside Ship To 10000170); still in run 70, all untested. A later test for a point on Stefan's list goes there too.
- Tickets swept 26 Dec: 15 defects from our own tests (SV-14833 to SV-14863), all QA Complete. C10008145 (Enter keeps the chosen address, SV-14833) created with the QA lead's yes, in "Stefan's check list"; run 70 = 525.
- QA lead, 26 Dec: the 10 older staging tests are being handled ("Done"). Counter Sale asset window: ask Chris ONLY if C10008141 fails. The test links on ticket SV-13430: "Leave it for now", do not add or remind.
- QA lead, 26 Dec: he wants links to tests, not test numbers, and each point explained from the start.

## 28 Dec 2026 - PRD Review questions 21, 22 and 23 (open)
- Page https://claude.ai/artifact/LBx2vbYk8jbWT5DFmtd8EK (slug 9b64fcd5-d802-4710-af58-472e180f5fd0; answers = documents q21, q22, q23 in collection "answers"). Not answered at 10:29 UTC.
- QA lead, 28 Dec: "Yes, add the three Ship To questions to your check". The hourly scheduled task trig_01NwuUJz974nHUmkTpdiBpqA now reads this page too. On an answer: compare with the Ship To tests, bring him the list, no TMS write without his yes.

## 28 Dec 2026, 13:34 UTC - Chris answered PRD Review questions 21, 22, 23 (PRD v43)
- 21 A, 22 B, 23 A. No Ship To question is open. Build change SV-15114 (Dipesh, Board Backlog): does not hold the release.
- List for the QA lead: `prd-v43-2026-12-28/CHANGE-LIST.md` (24 new tests for today's build, 14 that wait for SV-15114, four existing tests replaced later). NOT written to TMS; waits for his yes.

## 28 Dec 2026 - 24 new tests written (PRD v43), QA lead: "Yes but where are they coming from, if you create anything give me the list"
- 10008370 to 10008393 created and added to run 70 (525 -> 549). Rule 142: 525 entries and 1,248 results unchanged. None has been run on a build. Drafts `prd-v43-2026-12-28/make_drafts.py`, evidence `tms-2026-12-28-v43/`. Folder note 12/28/2026.
- 29 Dec 2026: SV-15114 is In Progress (since 06:14 UTC), not on a test site yet.
- Still to do when SV-15114 is on the test site: 14 new tests, 4 replacements (ask first).

## 29 Dec 2026 - QA lead: "Can you check once again if all the Test cases of Ship To are current?"
- Yes, against PRD v43, both question pages, the design of 28 Dec, tickets and plan revision 11; report `source-check-2026-12-29/REPORT.md`. Run 70: 549, 545 Passed, 4 Skipped (3 retired; 10005682 cannot be done, retirement proposed).
- One gap: SV-15020 (phone number in one piece) is only checked on the newer work order invoice. Four new tests written with his yes the same day: 10008661 to 10008664, in run 70 (549 -> 553); 10005682 marked retired (its Skipped result stays). Rule 142: 549 entries and 1,847 results unchanged. Evidence `tms-2026-12-29/`. Not run on a build yet. SV-15114 still in Board Backlog (14 new + 4 replacements wait).
