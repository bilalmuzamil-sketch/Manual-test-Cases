# Credit Terms — run 59 assigned to Mudassir Qamar (4 Dec 2026)

QA lead, 4 Dec 2026: "https://tms.shopview.com/runs/59 asign all test cases to Mudassir".
Run 59 "Credit Terms - Execution" (Vladimir's, milestone 10000000): 365 entries, 248 Passed, 5 Failed, 112 untested.
Before: all 365 unassigned (`run59-items-before.json`). Done: POST /runs/59/items/assign {case_ids: all 365, assigned_to: 6}.
After: all 365 assigned to Mudassir Qamar (user 6); no entry missing; status, results and case versions unchanged; run counts identical
(`run59-items-after.json`, `ops-assign-2026-12-04.jsonl`).
Noted: 5 of the 365 entries belong to cases deleted on 3 Dec (724206-724209, 10005498; flagged "case deleted" in the run). The folder has 360 live cases, all in the run.

4 Dec 2026, QA lead "Yes" (remove the deleted-case entries from run 59): removed 724207, 724208, 724209, 10005498 (no results; run now 361,
248 Passed / 5 Failed / 108 untested; no other entry changed). NOT removed: 724206 — Mudassir Qamar recorded Passed on it at 2026-12-03 16:18Z,
after the case was deleted (comment quotes the PRD tooltip wording); removing the entry would delete his result (Rule 142), so it waits for the
QA lead. Before/after: run59-items-before-removal.json, run59-items-after-removal.json.
QA lead, 4 Dec 2026, on keep-or-remove 724206: "Good approach" (taken as the recommended option: keep it). 724206 stays in run 59 with Mudassir's
Passed result; the Due on Receipt tooltip is covered by the current cases 723877 and 723878 (PRD wording, redrawn picture ct-p1-02).
