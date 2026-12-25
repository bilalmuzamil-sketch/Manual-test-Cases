# FM - Sales by Technician: path map (Rule 147, checks 6 and 7), 25 Dec 2026

The report and the My Timesheets card only read data ("Both are read only: they change no work order, invoice, timesheet or pay setting", PRD v29).
Nothing on them saves at once and nothing starts a process (Create Invoice, Print, Split, Save), so the "before the save finishes" and
"same button clicked twice" cases have no save or process to run against. No tech plan has been received, so there is no risk map yet.

| Flow | What already sits on it | Test |
|---|---|---|
| Opening the report | Permission 'Page Access → Reports' (menu item hidden, link refused) | Story 1 and Story 9 tests |
| Changing a tab, chip or date | Previous rows stay until the new ones arrive (S9-R7) | S9-07 |
| Export PDF or CSV | No rows: a warning and no file; too large: a red message | S8-20, D-28 and the Story 8 size tests |
| Date range over 366 days | Not applied on screen; refused in a link | S5-05, S9-08 |
| My Timesheets | Loading placeholder, never old figures (S11-R13) | S11-11 |

`timing_coverage_check.py` on 25 Dec 2026: 0 immediate-save lines, 4 failure-message tests; it still says "no double-click / click-twice case".
Open proposal, needs the QA lead's yes: (1) click Invoiced and then Completed straight away, the rows are those of the tab clicked last (S9-R7);
(2) pick two date ranges quickly on My Timesheets, the card shows the last one (S11-R13); (3) double-click a download: the PRD does not say
whether one file or two is right, so this is first a question for Chris.
