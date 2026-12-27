# Sales by Technician: proposals after PRD v41, plan v9 and QA version bf6f0e9 (27 Dec 2026). Approved and written to TMS 27 Dec 2026, except item 3: the other session passed those three first, left as they are.
Read: PRD v41 and plan v9 in full against v40 and v8 (sources/*-diff-*). Code 5a5b6fa -> bf6f0e9: 8cf771d1644 (Technician filter), c8476c31d6b, a4df9c9698b, 944061f555e (SV-15044). Staging 1bf66b8 does not have the feature yet.
1. C10008165 (S4-40): expected becomes Ana 2.00 / $200.00 with "Not clocked"; the line is not under "Deleted technician"; new title; HOLD off.
2. C10008166 (S4-41): expected stays; HOLD off.
3. C10008079, C10008162, C10008163: the filter change is on the QA site (plan v9: "Built"); HOLD off, PRD unchanged for them.
4. New S4-42 and S4-43 (staging): the same two situations with the line FINISHED before the release ("finished or not", S4-E5b). New records must be made, finished and their technician deleted on staging before the feature gets there. Keep the four existing work orders.
5. New S5-50 (QA site): SV-15044, S5-R15, S5-R21: select only one labor rate in a shop with a long list (TP Location-A's shop has 141): the report loads with only that rate's lines, and its link in another tab and a reload open the same view. No test asks for a long list today; C10006293 and C10006298 passed on the version before the fix.
Next free keys after these: S4-44, S5-51.
