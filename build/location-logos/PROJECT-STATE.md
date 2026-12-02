# Location Logos — PROJECT STATE

- **PO:** Chris Ward (PRD owner and design authority). **Epic:** SV-12801 (8 stories SV-12956..SV-12963, bug SV-13194, tasks SV-13195,
  SV-13220..SV-13225, SV-13307 "QA questions on PRD v15"). **PRD:** Confluence 1020198918, **v17** (25 Nov 2026, Chris Ward).
- **Design:** https://claude.ai/artifact/T6vYmLwRcjmVv8MLTmz99A. **Tech plan:** `sources/TECH-PLAN-Location-Logos-2026-12-01.md`
  (dated 21 Nov 2026, written against PRD v15; uploaded by the QA lead 1 Dec).
- **Home:** TMS, suite folder 10000106 "Founder Mode (September 2026) > Location Logos".

## 1 Dec 2026 — intake answers (QA lead)
- Project type: **"New + must-not-change (Recommended)"**: cases for what the sources add, plus cases proving the touched screens and documents
  otherwise stay as they are.
- Quotes and design references (Rule 117, 16th amendment): **"Leave them out (Recommended)"**. Pictures attached; References field holds
  ticket and PRD requirement codes.
- PO question format (Rule 131 amendment): **"Google Sheet (Recommended)"**.
- Existing suite: Mudassir Qamar created 84 cases on 25 Nov 2026 against PRD v15 in folders 10000107-10000111 (Stories 1-5). 75 are flagged
  Automated (Dipesh Changawala, 1 Dec, a flag change only). His run 54 "Location Logos - Full Execution (PRD v15)" has results (46 passed,
  3 failed, 35 untested); the nightly runs 56-61 hold them untested.
- **QA lead's decision, 1 Dec (verbatim): "Put A separate folder to add the missing and corrected test cases in the same suite call that
  fokder as Miscellaneous".** So: Mudassir's 84 cases are never edited; a new folder "Miscellaneous" under 10000106 holds (a) every case the
  sources need that his suite lacks and (b) a corrected copy of each of his cases that is out of date or mistaken against PRD v17, the design
  and the tech plan (his original stays as it is). Nothing is written to TMS before the QA lead approves the drafts.

## 2 Dec 2026
- QA lead: **"Only the 65 new ones"** go to TMS (corrections of Mudassir's cases go to him in a doc, not into TMS); run question still open
  ("We are not adding all 151 test cases right- we are only adding the new test cases to the run right?": yes, only new cases).
- Found and owned: the 1 Dec export missed Mudassir's folders 6-9 (TMS 10000112-10000115, 19 cases of 25 Nov). Reconciled: LL-A-02,
  LL-A-18, LL-A-43 and 25 batch-B drafts became corrections of his cases; 10002949 is a retire candidate; 10002891 and 10002904's speed part
  have no manual case. NEW drafts now 14 (A) + 22 (B) = 36, to be re-merged and gated before any write.
- QA branch from the epic: https://sv12801.qa.shopview.com (Stefan Mitrovic, 1 Dec). Story Defects filed by Mudassir: SV-13624, SV-13643.
- PO question sheet (QA lead: "Create the sheet (Recommended)"):
  https://docs.google.com/spreadsheets/d/1UgRWfuccgsgt_IC8mktyDLPKrhZqWcvvoZV7TR2SUVo, questions 1-4, Bill To sheet format.
- **36 new cases written** (QA lead: "OK Go ahead with the 36 Location Logo cases"): TMS folder "Miscellaneous" 10000166 under 10000106,
  folder note "current as of 12/02/2026". 17 design pictures attached. Every create read back, 0 mismatches. Rule 142: snapshots before and
  after (103 of Mudassir's cases, 7 runs, 720 run items, 70 results): 0 problems, none of his cases changed, the 36 new cases are ours.
  3 held (release day: LL-B-61, LL-B-66, LL-B-67). No run created yet (QA lead to decide).
- Doc for Mudassir (98 corrections with paste-ready corrected versions, 4 fine, 1 possibly retired, 16 behaviours with no manual case, the 36
  new cases): https://docs.google.com/document/d/1WJmEnDiyP0w6WKXCLGp7EoytjzmbU9ZcCe0TL2SUkVk/edit (source tms-2026-12-01/MUDASSIR-DOC-2026-12-02.html).
- Run: QA lead 2 Dec, "No run for now". The 36 new cases are in no run; the nightly runs pick them up on their own.
- 2 Dec 2026, Chris answered questions 1-4 (QA lead: "Update Mudassir's doc (Recommended)"): no TMS case affected. Corrections LL-A-28/29
  (exact "Network Error" words), LL-B-15/50/63 (released: existing part sale credits) and LL-B-57/77 (developer-only) updated. Updated doc:
  https://docs.google.com/document/d/1aJ9DwaDWuPQ7mAKZG79_Q85_-WBiiVX3V4pjJWK-3oM/edit ; the first doc is retitled SUPERSEDED with a pointer.
