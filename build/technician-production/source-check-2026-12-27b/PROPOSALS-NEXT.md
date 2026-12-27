# Sales by Technician: what PRD versions 39 and 40 still ask for (waits for the QA lead's yes)
Read: PRD v38 to v40 diff and plan v4 to v8 diff, every changed line (sources/*-diff-*-2026-12-27.txt).
1. CHANGE C10008084 (S11-R5a, answer 32): step 4 "listed with its whole time, 2.00" becomes: one row for today, Clock In 12:00 AM, Clock Out 01:00 AM, Total Hours and WO Hours 1.00. Totals row and card stay 1.00. Refs + S11-R5a.
2. NEW S11-28: a clock still running since before midnight is one row with its whole time so far (S11-R5a).
3. NEW S5-48: a technician left ticked stays ticked after leaving and coming back (S5-E1, second sentence). Waits for the build change.
4. NEW S5-49: a link with a narrowed Technician filter; someone not listed when it opened comes in unticked (S5-E1a). Waits for the build change.
5. NEW S6-46, To be Run On Staging: above 10,000 lines each technician on screen shows its first 500 lines within 10 seconds (S6-R18b, S6-R18c).
6. NEW S4-40, To be Run On Staging: S4-40-STAGING-DRAFT.md in source-check-2026-12-26b. Waits for a staging sign-in.
No wording change: C10008079 (already says what S5-E1 says) but it fails on v26.52.3-5a5b6fa until Chris says the change is there. C10006300, C10008077, C10008078: still right.

Done 27 Dec 2026: 1 (by the other session), 2, 3, 4, 5. Open: 6.
