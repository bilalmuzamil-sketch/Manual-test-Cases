# Tiered Pricing — run 39 assigned to Nebojsa Glavinic (4 Dec 2026)

QA lead, 4 Dec 2026: "All the test cases in this test run Tiered Pricing should be assigned to Nebojsa https://tms.shopview.com/runs/39?item=145266".
Run 39 "Tiered Pricing - Execution" (milestone 10000000), 553 entries, all untested, no results.
Before: 500 assigned to Mudassir Qamar (user 6), 53 unassigned (`run39-items-before.json`).
Done: POST /runs/39/items/assign {case_ids: all 553, assigned_to: 3} (1 trial, then 552). After: all 553 assigned to Nebojsa Glavinic (user 3);
no entry missing; status, results and case versions unchanged (`run39-items-after.json`, `ops-assign-2026-12-04.jsonl`).
To restore the earlier assignees: re-assign the case_ids in run39-items-before.json by their `assigned_to` (6 or null).
