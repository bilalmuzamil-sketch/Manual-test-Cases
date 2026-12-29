# Question 46, answered by Chris Ward, 29 Dec 2026, 16:48 UTC ("Sales by Technician questions", https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci)
Question: Does "Yesterday" count the hours of a clock that is still running since yesterday? Choice: **b** (nothing until the clock-out). Note, word for word:

> Nothing until Ana clocks out, so what you see is right and not a defect. My Timesheets counts what Timesheet Activities counts, and Timesheet Activities does not change. A running clock counts only when the date range includes today. After the clock-out, Yesterday shows the 4.00 hours before midnight and Today shows the hours since midnight. The PRD now says this in S11-E1b (version 47), so you can run the test.

Direct message, 16:50 UTC (ts 1798563024.530369): the same. PRD version 47 (16:47 UTC): only S11-E1b changed. Technical plan version 14 (16:48 UTC): only FR-230, the same words. No PRD comments.

| Point in the note | Tests |
|---|---|
| Yesterday leaves the running clock out until the clock-out | 10008625 REWRITE (it expected about 6.00) |
| Timesheet Activities does not change | NEW S11-40 (nothing tested that page with a clock still running) |
| Counts when the range includes today | 10006413 (today), 10008161 (This month), 10008625 step 4: covered |
| After the clock-out: yesterday's and today's hours each on their own day | 10008625 rewritten, 10008084, 10008161 |

Drafts: `../source-check-2026-12-29-v47/` (0 problems). NOT in TMS, waits for the QA lead's yes. The build verification session's ticket text 2 (running clock) must not be filed.
