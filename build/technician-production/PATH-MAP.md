# FM - Sales by Technician: path map (Rule 147, checks 6 and 7), 25 Dec 2026

The report and the My Timesheets card only read data ("Both are read only: they change no work order, invoice, timesheet or pay setting", PRD v29).
Nothing on them saves at once and nothing starts a process (Create Invoice, Print, Split, Save), so the "before the save finishes" and
"same button clicked twice" cases have no save or process to run against. The technical plan (Confluence 1102970919) was last read in full as v11 on 28 Dec 2026; its risk lines are mapped in TECH-PLAN-RISK-MAP.json.

| Flow | What already sits on it | Test |
|---|---|---|
| Opening the report | Permission 'Page Access → Reports' (menu item hidden, link refused) | Story 1 and Story 9 tests |
| Changing a tab, chip or date | Previous rows stay until the new ones arrive (S9-R7) | C10006386, C10008065 (Invoiced then Completed clicked quickly) |
| Export PDF or CSV | No rows: a warning and no file; too large: a red message | C10006375 (a running export cannot be clicked again, S8-R20), S8-20, D-28 and the Story 8 size tests |
| Date range over 366 days | Not applied on screen; refused in a link | S5-05, S9-08 |
| My Timesheets | Loading placeholder, never old figures (S11-R13) | C10006406, C10008066 (two date ranges picked quickly) |
| Opening a technician (lines load after the click since v26.52.3-c7d8395) | Loading dots, then lines 500 at a time; a failed load says so with Retry; a filter change closes everything (S6-E1) | C10008146, C10008147, C10008148, C10008149 |
| Report cannot load | Message above the table with Retry (since v26.52.3-c7d8395) | C10008150 (staging) |
| Deleting a technician (Settings → Staff) | Refused while the technician has any clock record; after it, finished lines go to "Deleted technician", unfinished ones to who is left | S4-E5 to S4-E6 tests, S4-55, S4-58, S4-59 (28 Dec 2026 drafts) |
| Edit Line on a reopened line | "Deleted technician" with an X, "Save & close" | S4-58, S4-59 (on hold for SV-15130) |
| Download while the report still loads | The file must match the filters on screen | Story 8 tests, S8-32 to S8-42 (28 Dec 2026 drafts) |
| Parts → Part Sales (the shared price code changes) | Total Price stays the same | INV-33 (10008667), staging, before and after |

`timing_coverage_check.py` passes since 25 Dec 2026. No question on double-clicking a download: S8-R20 settles it and C10006375 tests it.
