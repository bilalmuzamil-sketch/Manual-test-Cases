# This round beside 27/28 December

Run: https://tms.shopview.com/runs/90

| Test | Title | Before | Now |
|---|---|---|---|
| C10008579 | Jobs counts a work order once even when it has two lines | Untested | Passed |
| C10008580 | Labor, parts and rates show without See Financial Data | Untested | Passed |
| C10008581 | Clocked Hrs of 1,000 or more show no thousands separator | Untested | Passed |
| C10008582 | Opened again from the menu, every filter is back on its default | Untested | Passed |
| C10008583 | A work order reversed and invoiced again counts only the new invoice | Untested | Passed |
| C10006266 | A clock still running counts 0.00 hours until clock-out | Passed | every line proved |
| C10008394 | SV-15130 - Editing an unfinished line does not bring back a deleted technician | Failed | Passed |
| C10008395 | SV-15130 - A new lead technician keeps an edited line of a deleted technician | Failed | Passed |
| C10008588 | Negative parts split between technicians keep their minus amounts | Untested | Passed |
| C10008589 | A technician deleted after invoicing keeps the line on both tabs | Untested | Passed |
| C10008590 | A technician who clocks a line twice gets both times, on both tabs | Untested | Passed |
| C10008591 | A line clocked for a few minutes splits by the clock, not evenly | Untested | Passed |
| C10008594 | Parts Earned follows a part price changed before invoicing | Untested | Passed |
| C10008595 | Changing the technician on a finished line moves its credit | Untested | Passed |
| C10008647 | A line whose Tech time was never filled in counts 0.00 Tech Hrs | Untested | Passed |
| C10008596 | Each labor rate alone keeps its part of a work order's labor fee | Untested | Passed |
| C10008597 | A link to another location opens for a user who has only one location | Untested | Passed |
| C10008598 | A link with a Custom range opens on the same two dates | Untested | Passed |
| C10008599 | A link copied with nothing selected still opens on the empty state | Untested | Passed |
| C10008600 | Labor Rate, Lines and Technician filters together keep the right figures | Untested | Passed |
| C10008601 | With every technician selected, one new to the list comes in selected | Untested | Passed |
| C10008602 | A labor rate list gets its search box at nine options, not at eight | Untested | Passed |
| C10008603 | Deleted technician is offered only for a location that has such work | Untested | Passed |
| C10008604 | Week and quarter ranges cover the same dates as Sales By Customer | Untested | Passed |
| C10008648 | A link made with no location ticked opens with No locations | Untested | Passed |
| C10008146 | A technician with over 500 lines shows every line as you scroll | Passed | every line proved |
| C10008159 | Expand all above 10,000 lines loads the technicians on screen first | Passed | every line proved |
| C10008651 | A fixed-price line shows a long dash in Billed Labor Rate, sorted last | Untested | Passed |
| C10008096 | Customers that differ only in an accent are not mixed when sorted | Passed | every line proved |
| C10008605 | Each figure column sorts the technicians, highest first | Untested | Passed |
| C10008606 | A technician's lines sort by each figure and a dash stays last | Untested | Passed |
| C10008607 | WO Line, Location and Billed Labor Rate sort lines inside each technician | Untested | Passed |
| C10008608 | Lines finished on the same day sort by work order number, not by time | Untested | Passed |
| C10008609 | Equal lines of one work order keep the newest first | Untested | every line proved |
| C10008610 | On Invoiced the Invoice column sorts by the number after the prefix | Untested | Passed |
| C10008650 | (No company) sorts as text, first from A to Z in Customer | Untested | Passed |
| C10008406 | A download made after a change has the newer figures | Untested | Passed |
| C10008611 | An export of clocked lines only says so and leaves the other lines out | Untested | Passed |
| C10008612 | The Technicians line starts with Unassigned, then Deleted technician | Untested | Passed |
| C10008613 | The Summary leaves out Location and Billed Labor Rate shown on screen | Untested | Passed |
| C10008614 | In the Expanded CSV lines have no Jobs and technicians no labor rate | Untested | Passed |
| C10008615 | The Locations line names the two locations picked out of three | Untested | Passed |
| C10008616 | With every technician unticked a download makes no file | Untested | Failed |
| C10008617 | Negative parts keep their minus amount in the PDF and the CSV | Untested | Passed |
| C10008618 | With Subtotal hidden the PDF shows Parts Earned in bold | Untested | Passed |
| C10008619 | A download that fails says so and works again afterwards | Untested | Passed |
| C10008620 | Names that look like formulas get an apostrophe in the CSV, not in the PDF | Untested | Passed |
| C10008621 | A download right after a tab change has the new tab's figures | Untested | a person looks at 5.1 |
| C10008161 | A clock still running past midnight stays one row until the clock-out | Passed | stopped: TimeoutError: locator.click: Timeout 30000ms exceeded.
Call log:
[2m  - waiting for locat |
| C10008622 | The My Timesheets card counts only the location you are signed in to | Untested | Passed |
| C10008623 | The card counts clocked, completed and invoiced work each on its own day | Untested | Passed |
| C10008624 | The card counts lines assigned to the technician that nobody clocked | Untested | Passed |
| C10008625 | Yesterday leaves out a running clock until the technician clocks out | Untested | Passed |
| C10008626 | The day changes at the location's midnight, not the computer's | Untested | Passed |
| C10008627 | My Timesheets and Timesheet Activities give the same totals | Untested | Passed |
| C10008628 | The next user on the same computer sees only their own figures | Untested | Passed |
| C10008629 | A forgotten internal clock-in is left out of the Totals row | Untested | Passed |
| C10008649 | My Timesheets does not apply a date range over 366 days | Untested | every line proved |
| C10006415 | Opening and exporting the report changes no work order, timesheet or pay | Passed | every line proved |
| C10008584 | Labor Delta matches Sales By Customer for the same work | Untested | Passed |
| C10006441 | Design: The pinned technician row covers the lines scrolled under it | Passed | a person looks at 4.1 |
| C10006468 | Design: Long and special names stay on one line on the report | Passed | a person looks at 2.1 |
| C10006483 | Design: The pinned technician row shows only the name and chevron | Passed | a person looks at 4.1 |
| C10008060 | Design: In dark mode the pinned technician name stays readable | Passed | a person looks at 4.1, 4.2 |
| C10008585 | Design: The Location chip shows how many locations are ticked | Untested | Passed |
| C10008586 | Design: Three blue dots show under a technician while the lines load | Untested | Passed |
| C10008396 | When Completed and Invoiced Hours cannot load, My Timesheets says so | Untested | does not match at 14.1, 14.2 |
| C10008587 | A part credited back on its own keeps its minus amount | Untested | Passed |
| C10008848 | Timesheet Activities also leaves a running clock out of Yesterday | Untested | Passed |
