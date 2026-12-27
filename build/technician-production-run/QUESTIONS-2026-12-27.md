# Questions for the QA lead from the first night on run 90 (exact old and new words; nothing is changed before his yes)
Checked against the live rules of the writing and build sessions with `case_edit_guard.py lanes` before sending (see the bottom).
| # | Tests | Section | Words there now | Words I propose | Why |
|---|---|---|---|---|---|
| Q1 | 10006399, 10006411, 10008085, 10008086, 10008094, 10008095 | Steps | (no step) | new step after "Click My Timesheets.": "Click the Date Range chip and click "This month"." | My Timesheets opens on Today |
| Q2 | 10006254 | Title; Expected 4 | Title "A labor fee not tied to a line spreads by labor price"; "~Line A reads Labor Invoiced $330.00 (300 + 3/4 of 40) and ~Line B reads $110.00 (100 + 1/4 of 40)." | Title "A labor fee on the whole work order stays out of the report"; "~Line A reads Labor Invoiced $300.00 and ~Line B reads $100.00: the $40.00 fee on the whole work order is in none of the figures." | S4-R14; a fee on the whole job is left out on purpose, as on Sales By Customer; the spread of S4-R11 cannot be made from the screen (F1) |
| Q2b | 10008057 | whole test | – | retire it | nothing a tester can make on the screen shares a fee over two days (F1) |
| Q3 | 10006259 | Preconditions, Expected 3, 10, 11 | "$95.00 (2 × $50.00 plus $5.00 less $10.00)" | "$90.00 (2 × $50.00, plus 2 × $5.00, less 2 × $10.00)" | a flat part fee or discount counts per piece, on the job too |
| Q4 | 10006310 | Expected 3 | "Billed Labor Rate $100.00/hr" | "Billed Labor Rate $100.00" | requirement: "as money" |
| Q5 | 10006391 | Expected 3 | "is the same as on Sales By Customer (24 px)" | "is 24 px" | 13 px on Sales By Customer; 24 px here, as required |
| Q6 | 10006450 | Expected 5 | "with the ShopView logo" | "with the shop's logo" | the PDF carries the shop's own logo |
| Q7 | 10006468 | Expected 2 | "Each long technician name stays on one line inside its cell, cut with three dots; no name runs over the next column or the next row." | "Each long technician name stays on one line and covers no other text; it may use the empty cells beside it." | the name shows in full because the cells beside it are empty |
| Q8 | 10006469 | Preconditions | "… heavy duty fleet rate with a long name" | "… heavy duty fleet rate long" | the site allows 60 characters |
| Q9 | 10006382 | Preconditions | (nothing about last month) | "Work order 1 is invoiced, with last month's date as the invoice date." | without work last month the Technician list is empty |
| Q10 | 10006407, 10006465 | Steps | "Click My Timesheets." | "Click Timesheets." | the phone menu says Timesheets |
| Q11 | 10006395 | Steps | "Click Reports in the top menu." | "Open the menu with the three-line icon at the top left and click Reports, then click the small list icon beside the page title." | no top menu at 900 px |
| Q12 | 10008096 | Preconditions | "Have two customers whose names differ only in the accent …" and the four work orders | names the records that stand on the test site | the site refuses the second name |
| Q13 | 10008090 | Expected 7 and 11 | "the entry reads 2.00 hours" / "reads Clocked Hrs 2.00" | "the entry reads 1.99 or 2.00 hours" / "reads Clocked Hrs 1.99 or 2.00" | the window shows minutes only, the seconds of the first clock-in stay |
| Q11b | 10006199 | Steps | "Open Reports in the phone menu." | "Open Reports in the phone menu, then click the small list icon beside the page title." | on a phone Reports opens Timesheet Activities; the list of reports is behind that icon (order right, seen 27 Dec 01:28 UTC) |
For Chris: F11 (10008084), F12 (10008079). 10006229: see FINDINGS.
