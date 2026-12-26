# FM - Sales by Technician: path map (Rule 147, checks 6 and 7), 25 Dec 2026

The report and the My Timesheets card only read data ("Both are read only: they change no work order, invoice, timesheet or pay setting", PRD v29).
Nothing on them saves at once and nothing starts a process (Create Invoice, Print, Split, Save), so the "before the save finishes" and
"same button clicked twice" cases have no save or process to run against. No tech plan has been received, so there is no risk map yet.

| Flow | What already sits on it | Test |
|---|---|---|
| Opening the report | Permission 'Page Access → Reports' (menu item hidden, link refused) | Story 1 and Story 9 tests |
| Changing a tab, chip or date | Previous rows stay until the new ones arrive (S9-R7) | C10006386, C10008065 (Invoiced then Completed clicked quickly) |
| Export PDF or CSV | No rows: a warning and no file; too large: a red message | C10006375 (a running export cannot be clicked again, S8-R20), S8-20, D-28 and the Story 8 size tests |
| Date range over 366 days | Not applied on screen; refused in a link | S5-05, S9-08 |
| My Timesheets | Loading placeholder, never old figures (S11-R13) | C10006406, C10008066 (two date ranges picked quickly) |
| Opening a technician (lines load after the click since v26.52.3-c7d8395) | Loading dots, then lines 500 at a time; a failed load says so with Retry; a filter change closes everything (S6-E1) | drafts of 26 Dec 2026: S6-39, S6-40, S6-41, S6-42 |
| Report cannot load | Message above the table with Retry (since v26.52.3-c7d8395) | draft S9-11 (staging) |

`timing_coverage_check.py` passes since 25 Dec 2026. No question on double-clicking a download: S8-R20 settles it and C10006375 tests it.
