# REPORT D. Stories 6 (technician lines) and 7 (columns and sorting)

Checked 2026-12-28, by reading only. Nothing was changed in TMS, Jira, Confluence, Slack, the design or git.

## A. Reading coverage

| File (P = build/technician-production) | Read |
|---|---|
| P/full-check-2026-12-28/BRIEF.md | 36 of 36 lines, 100% |
| P/sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md (PRD v43) | lines 1 to 710, 100% |
| P/sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt | 130,786 bytes, 100% |
| P/PRD-VALIDATION-ANSWER-LEDGER.md | 57 of 57 lines |
| P/po-answers-2026-12-14, -25, -26, -27 (2 files), -28 (2 files) | 7 files, 183 lines, 100% |
| P/full-check-2026-12-28/tests-D.txt | 2,171 lines, all 67 tests in full |
| P/full-check-2026-12-28/live-tests.txt | searched for every statement below. Read in full: S2-01, S2-04, S2-05, S2-07, S2-11, S3-01, S3-02, S3-10, S3-11, S3-16, S4-04, S4-09, S4-24, S4-33, S4-34, S5-22, S5-31, S5-49, S5-50, S6-17, S6-42, S6-43, S6-45, S6-46, S8-05, S9-05 and D-02, D-12, D-14, D-16 to D-23, D-40, D-41, D-44 to D-47, D-94, D-97, D-103 |
| P/authoring/tp_lib.py | lines 95 to 130 only (the NOT_TESTABLE list) |
| P/PATH-MAP.md | all |
| P/tms-2026-12-28b/snap-after.json | last run notes of 14 of my tests, used only to see how testers carried out a step |
| Design | text of 12 boards on expanding and columns. Pictures opened: c_loc_lines, e_one, c_all_left, c_all_right, e_forgotten, c_select_on, k_customer_width, e_unclocked. The other pictures were not opened by me |

**Figures and orders.** I recalculated every figure in the 67 tests and re-sorted every expected order by S7-R13 to S7-R21. No figure is wrong. One expected order is wrong (FD-17). No title is over 80 characters or has a semicolon. Every step has one expected result with the same number.

## B. Findings

The number in square brackets is our test code. Every fix is a proposal.

**Standard start lines (used by FD-02, FD-03, FD-04 and every new test):**

- S-TAB: `Make sure the report opens on Completed: open it once, click the Completed tab, then leave the report.`
- S-SORT: `Make sure the table is sorted by Technician A to Z: click the Technician header until its up arrow shows.`
- S-COL: `Make sure Column Selection is on its default (Jobs and Billed Labor Rate off, every other column on).`

| id | Kind | Test | Source sentence | What is wrong | Exact fix |
|---|---|---|---|---|---|
| FD-01 | UNRUNNABLE | 10006319 [S6-16], 10006330 [S7-01], 10006339 [S7-10], 10006350 [S7-21] | S2-R1: "Opened from the Reports menu, the report shows … the active location." S7-R22: "The other filters are not; they live in the page link only." S7-R3: "Location shows only when more than one location is selected" | The precondition asks for both locations to be selected, but steps 1 and 2 then open the report from the menu, which puts Location back to the active one. No Location column shows. In S7-21 only one of the two work orders is listed. A tester following the text gets a false Fail. (The last run passed all four, so the locations must have been picked after opening, which the text does not say.) | Delete the precondition line that starts "Make sure both locations are selected on the Location chip". After step 2 add three steps: `Click the Location chip.` / `Click "Select all".` / `Press Escape to close the panel.` Results: `The Location panel opens.` / `Both locations are selected.` / `The panel closes and a Location column shows.` Renumber the rest. In S7-01 the header check moves from step 2 to the new step 5, and step 2 reads `The "Technician Production" report opens on the Completed tab.` |
| FD-02 | UNRUNNABLE | The 61 tests of my part whose step 2 says the report "opens on the Completed tab", plus 10006330 [S7-01]. The same line is missing in other parts: 257 live tests say this and 2 of them ask for a fresh browser | S3-R1: "The tab last shown in this browser is selected; Completed the first time" | The browser remembers the tab. 10006311 [S6-08] ends on Invoiced, so the next test, 10006312 [S6-09], opens on Invoiced: step 2 fails, and lines not invoiced are missing. The same happens after S6-13, S6-18, S6-19, S6-25, S6-33, S6-34, S6-38, S7-02, S7-10 and S7-25. No test sets the tab. | Add S-TAB to the preconditions. |
| FD-03 | UNRUNNABLE | Certain false Fail when run in order: 10006343 [S7-14], 10006348 [S7-19], 10006351 [S7-22], 10008097 [S7-29]. At risk: 10006309 [S6-06], 10006327 [S6-24], 10008147 [S6-40], 10006340 [S7-11], 10006345 [S7-16], 10006346 [S7-17], 10006347 [S7-18], 10006349 [S7-20], 10006350 [S7-21], 10006352 [S7-23], 10006353 [S7-24], 10006354 [S7-25], 10008096 [S7-28] | S7-R22: "The column choice, sort and tab are remembered in the browser." S7-R13: "A second click reverses." | Apart from 10008146 [S6-39] and the fresh-browser tests, no test sets the sort. S7-11 leaves Subtotal highest first, so the first Subtotal click of S7-14 gives lowest first. S7-18 leaves Subtotal, so the first Technician click of S7-19 gives A to Z where the test expects Z to A. S7-21 leaves Work Order ascending, so the click of S7-22 gives descending. S7-28 leaves Customer, so the click of S7-29 gives A to Z where the test expects Z to A. | Add S-SORT to the preconditions of these 17 tests. |
| FD-04 | UNRUNNABLE | 10006334 [S7-05], 10006336 [S7-07], 10006338 [S7-09], and every test of my part that reads a column but has no Column Selection line | S7-R22, as above. S7-R5: "Billed Labor Rate and Jobs start hidden; every other column starts shown" | The columns are remembered too. S7-08 leaves every column on, so "Turn on Billed Labor Rate" (S7-09 step 7) cannot be done. The same for "Turn on Jobs" (S7-05 step 5). S7-07 leaves Subtotal hidden, S7-25 leaves Customer hidden and S7-27 leaves WO Line hidden, so later tests look for a column that is not there. | Add S-COL to the preconditions, except in S7-04 and S7-15 (fresh browser) and in S6-11, S7-01, S7-08, S7-10, S7-12, S7-13, S7-26 and S7-27 (own line). In 10006310 [S6-07] replace "Make sure Billed Labor Rate is shown (Column Selection)." with `Make sure every column is turned on in Column Selection, except Jobs.` |
| FD-05 | PARTLY | 10006319 [S6-16] | S6-R17: "Technician, Customer, WO Line and Location stay on one line with an ellipsis; the full text shows on hover." | Only the WO Line is hovered. Customer is hovered in D-41. Technician and Location are never hovered in any test. The location name "TP-S6-16 Location-A" is short enough to fit, and the notes of the last run say the technician name and the location fitted and were not cut, so the ellipsis on those two was never seen. | Old: "at two locations, TP-S6-16 Location-A and TP-S6-16 Location-B". New: `at two locations, "TP-S6-16 North Industrial Heavy Truck Service Center Location-A" and "TP-S6-16 Location-B"`. In the technician line add `(if the name is not cut on screen, make it longer)`. Old step 3 result: "end in an ellipsis where cut". New: `end in an ellipsis`. Add steps: `Hover the technician name.` / `Hover the customer name of the line.` / `Hover the location of the line.` Result each: `The full name shows on hover.` |
| FD-06 | PARTLY | 10006336 [S7-07] | S7-R7: "The last shown labor, parts or Subtotal column (Subtotal when shown) is pinned at the right and bold in the header, every row and Totals." | Labor as the pinned column is never tested. | After step 5 add: `Click Column Selection.` / `Turn off Parts Earned.` / `Press Escape to close the panel.` Results: `The Column Selection list opens.` / `The Parts Earned column disappears.` / `Labor Earned is now the last column, held at the right and bold in its header, every row and Totals.` |
| FD-07 | PARTLY | 10006354 [S7-25] (also S3-11, 10006235) | S7-R22: "remembered in the browser" | The tester only goes to Work Orders and back. An app that forgets everything when the page is reloaded or closed would pass. No live test reloads or reopens the browser to check this. | After step 12 add: `Close every ShopView tab.` / `Open ShopView in a new tab of the same browser.` / `Click Reports in the top menu.` / `Click Technician Production in the Performance group.` Results: `ShopView is closed.` / `ShopView opens.` / `The Reports menu opens.` / `The report opens on Invoiced, sorted by Subtotal highest first, with Customer hidden. Date is "This month".` Also make steps 6 and 12 read `sorted by Subtotal, highest first`. |
| FD-08 | PARTLY | 10006310 [S6-07] | S6-R12: "Billed Labor Rate is the line's labor rate per hour, as money." | $200.00 labor ÷ 2.00 hours is also $100.00, so an app that shows labor ÷ hours instead of the rate passes. This is the only test that checks the value. | Add precondition: `A $20.00 labor discount is put on "TP-S6-7 Line 1" before it is marked Complete.` New figures in step 3: Labor Earned $180.00, ELR $112.50/hr (180.00 ÷ 1.60), Subtotal $230.00 (180.00 + 50.00). (S4-R10 and S4-R13: a labor discount on a line comes off its labor, also before it is invoiced.) Billed Labor Rate stays $100.00 (the wrong formula would show $90.00). The others do not change. |
| FD-09 | PARTLY | 10006325 [S6-22] | S6-N5: "A line where the technician clocked under 0.01 hours shows the empty-value dash in ELR." Section 5: "0.01 hours (36 seconds)" | Only "under 15 seconds" is tried, where Clocked Hrs shows 0.00. Between 18 and 35 seconds the time is still under 0.01 hours but rounds to 0.01 on screen. An app that decides from the rounded number would show a very large ELR (about $14,400.00/hr) and no test would see it. | Add a second work order with "TP-S6-22 Line 2", same figures, `clocked for about 25 seconds, not less than 20 and not more than 30`. Add to step 3: `"TP-S6-22 Line 2" also shows a dash in ELR.` |
| FD-10 | PARTLY | 10006343 [S7-14], 10006346 [S7-17], 10006347 [S7-18], 10006350 [S7-21], 10006352 [S7-23], 10006353 [S7-24] | S7-R13, S7-R17, S7-R18, S7-R20, S7-R21 | The expected order is the same as the order before the click, so the test passes even if the click does nothing. S7-23 and S7-24: Ana above Ben is the default. S7-14 step 5: the order is already Ana, Ben after step 4. S7-17 and S7-18: Line 2 is finished after Line 1, so it is already on top (newest first). S7-17 also cannot show that technicians stay A to Z, because both have an Alpha customer. In S7-21 the order before the click is not stated. | **S7-14:** Ana $300.00, Ben $100.00. Step 3 `Ana ($300.00) is above Ben ($100.00)`, step 4 `Ben is now above Ana`, step 5 `Ana is above Ben`. **S7-17:** add step `Click the Customer column header again.` with result `Under TP-S7-17 Ana the "TP-S7-17 Zeta Co" line is now above the "TP-S7-17 Alpha Co" line. TP-S7-17 Ana is still above TP-S7-17 Ben.` **S7-18:** add step `Click the Subtotal column header again.` with result `"TP-S7-18 Line 1" ($100.00) is now above "TP-S7-18 Line 2" ($300.00).` **S7-21:** add step `Click the Work Order column header again.` with result `The larger number is now above the smaller.` **S7-23:** swap the two: Ana is assigned and not clocked (dash), Ben is clocked ($100.00/hr). Steps 3 and 4: `Ben ($100.00/hr) is above Ana (dash).` **S7-24:** add a third technician "TP-S7-24 Cal" with one line of $200.00. Step 3: `TP-S7-24 Cal ($200.00) is first of the three, then TP-S7-24 Ana and TP-S7-24 Ben ($100.00 each).` |
| FD-11 | PARTLY | 10008147 [S6-40] | S7-R18: "Figure columns a line also shows sort its lines too." S6-R2a: "loads their first 500 lines; scrolling to the end loads the next 500" | Only the one highest Subtotal is compared. With about 690 lines, the highest is among the 500 newest in roughly 7 of 10 cases. An app that sorts only the loaded lines then passes. | Old step 13: "In the CSV, find the highest Subtotal among the line rows." New: `In the CSV, sort the line rows by Subtotal from highest to lowest.` New result: `The first 20 lines on screen show the same 20 Subtotals, in the same order.` |
| FD-12 | GAP | new test N1 | S7-R16: "Technician-row figures (hours, Clocked Hrs, Labor Delta, ELR, Jobs, money) sort the technicians." | Only Subtotal sorting is tested for technicians, and ELR only for where the dash goes. No test clicks Estimated Hrs, Labor Delta, Jobs, Labor Earned or Parts Earned. | N1 below |
| FD-13 | GAP | new test N2 | S7-R18: "Figure columns a line also shows sort its lines too." S7-R21: "Empty values sort last in both directions." | Lines are sorted by Subtotal only. A dash inside a technician's lines is never sorted. | N2 below |
| FD-14 | GAP | new test N3 | S7-R17: "Line columns (Date, Work Order or Invoice, Customer, WO Line, Location, Billed Labor Rate) sort lines inside each technician; technicians stay A to Z." | Sorting by WO Line, Location and Billed Labor Rate is never tested. | N3 below |
| FD-15 | GAP | new tests N4 and N5 | S7-R21: "Ties fall back to technician name, or for lines to the invoice number (Invoiced) or work order number (Completed), then the default line order." S7-R19: "Dates sort by the day shown." | No test has lines that tie. S7-20 uses two different days, so it cannot show that the clock time is ignored. | N4 and N5 below |
| FD-16 | GAP | new test N6 | S7-R20: "Invoice (Invoiced) and Work Order (Completed) sort by the number after the location prefix, in number order" | S7-21 and S7-22 are on Completed. The Invoice header is never clicked. | N6 below |
| FD-17 | WRONG | 10006345 [S7-16] | S7-R15: "Unassigned stays first and "Deleted technician" second, whatever the sort." S7-R13: "figures start descending" | Step 3 says "Unassigned is first and Deleted technician second, then TP-S7-16 Ana." Any other technician at the location with more than $500.00 this month comes before Ana. In the last run the third row was another technician and the step was still marked as seen. | New step 3: `Unassigned is first and Deleted technician second, although TP-S7-16 Ana ($500.00) earned more on this test's lines. TP-S7-16 Ana is somewhere below them.` |
| FD-18 | QUESTION | 10008069 [S6-31] | S6-R14a: "A line with a clock-in flagged as a forgotten clock-out (S4-E2) shows the "Forgotten" tag in its Technician cell" | The test expects no tag on the line under Ben, who did not forget. The PRD says the **line** shows the tag, and the tech plan (D23) says the report "tags the line". No source says that only the person who forgot gets it. The same choice decides Clock Status in the Expanded CSV. | Ask the PO: "On a line two technicians clocked, where only Ana forgot to clock out, does the line under Ben also show Forgotten?" My recommendation: only under Ana, because the tooltip says "Edit the timesheet to fix it" and Ben has nothing to fix. Until answered, add a hold line to this test. |
| FD-19 | QUESTION | 10006326 [S6-23] | S6-N6: "shows "(No company)" in Customer". S7-R21: "Empty values sort last in both directions." Section 4: "names in character order, so "(" … come before digits and letters" | When a manager sorts by Customer, is "(No company)" an empty value (always last) or a text (first from A to Z)? Two rules give two answers. | Ask the PO. My recommendation: last in both directions, because there is no customer. |
| FD-20 | QUESTION | none | S6-R12: "Billed Labor Rate is the line's labor rate per hour, as money." | A line can have no labor rate (S5-22 uses one). The PRD does not say what the column shows then: dash, blank or $0.00. | Ask the PO. My recommendation: the empty-value dash, sorted last (section 5: "a cell that has no value"). Then add it to N3. |
| FD-21 | QUESTION | 10006353 [S7-24] | S7-R21: "Ties fall back to technician name"; S7-R13: "A second click reverses." | After a second click, are tied technicians still A to Z, or Z to A? Not stated. Low importance: it decides the order of the many $0.00 rows. | Ask the PO. My recommendation: always A to Z. |
| FD-22 | QUESTION | 10006327 [S6-24], 10006328 [S6-25], 10006329 [S6-26] | S6-E1: "Changing the date, tab, Hours, Lines, Labor Rate or Location collapses every technician. Sorting does not." | The Technician filter is not named. Does changing it collapse the open technicians? A tester cannot judge what they see. | Ask the PO. My recommendation: it does not collapse them, because their lines do not change. |
| FD-23 | WORDING | 10006340 [S7-11] | S7-R11 | "Take a screenshot of the table before the steps" is a precondition, but the table is only open after step 2. | Delete that precondition. Add after step 2: `Take a screenshot of the table.` Result: `The screenshot shows every column edge.` Renumber. |
| FD-24 | WORDING | 10006338 [S7-09] | S7-R9: "no column is pinned". S2-R9: Totals row "all figures bold" | Step 8 says no column is "bold", but the Totals figures are always bold. | New step 8: `No figure column is held at the right: ELR and Billed Labor Rate scroll like the others. Apart from the headers, the technician names and the Totals row, no figure is bold.` |
| FD-25 | WORDING | 10008148 [S6-41] | S6-E1, S6-R8 | "Fewer lines this month" may mean none. Then the technician has no row and step 11 cannot be done. "The technician row" does not say which one. | Old: "That technician has fewer lines this month than last year." New: `That technician has at least one line this month, and fewer than last year.` New step 11: `Click the chevron on that technician's row.` |
| FD-26 | WORDING | 10006322 [S6-19], 10006329 [S6-26], 10006330 [S7-01], 10006332 [S7-03], 10006339 [S7-10], 10006342 [S7-13] | Rule 137 | "at this location", but the test names two locations, so the tester cannot tell where to make the technician, the work order or the rate. In S6-19 the work order is at Location-B. | S6-19: technician `at both locations`. The others: replace "at this location" with `at Location-A, where you are signed in` (with the test's own location name). |
| FD-27 | WORDING | 10008146 [S6-39], 10008147 [S6-40] | Rule 135 (one action per step) | "leave only the technician … selected" is several clicks in a list of many names. | Two steps: `Click "Select all" to untick every technician.` / `Tick the technician with more than 500 lines.` Results: `No technician is selected.` / `Only that technician is selected.` |

### New tests

All begin with: `Sign in as a user whose role has 'Page Access → Reports', at the test location.` / `Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.` / S-TAB / S-SORT / S-COL, unless the test says otherwise. Every "clocked" entry is made in Reports → Timesheet Activities → New, with no two records of one person overlapping. Steps 1 and 2 are always `Click Reports in the top menu.` (The Reports menu opens.) and `Click Technician Production in the Performance group.` (The "Technician Production" report opens on the Completed tab.)

**N1. Each figure column sorts the technicians, highest first** (S7-R13, S7-R16, S7-R21)

Preconditions: `Make sure every column is turned on in Column Selection` (in place of S-COL). Active technicians "TP-S7-30 Ana", "TP-S7-30 Ben", "TP-S7-30 Cal" with Time Clock on. Customer "TP-S7-30 Customer". Every line is approved, clocked today by the named technician only, and marked Complete today.

| Work order | Technician | Estimated | Clocked | Labor | Parts |
|---|---|---|---|---|---|
| 1 | Ana | 2.00 | 3.00 | $200.00 | none |
| 2 | Ben | 1.50 | 0.50 | $75.00 | $15.00 |
| 3 | Ben | 1.50 | 0.50 | $75.00 | $15.00 |
| 4 | Cal | 1.00 | 1.50 | $300.00 | $10.00 |

Rows: Ana 2.00 / 3.00 / -1.00 / $66.67/hr / 1 job / $200.00 / $0.00. Ben 3.00 / 1.00 / +2.00 / $150.00/hr / 2 jobs / $150.00 / $30.00. Cal 1.00 / 1.50 / -0.50 / $200.00/hr / 1 job / $300.00 / $10.00.

| Step | Order of the three, top to bottom |
|---|---|
| 3. Click the Estimated Hrs column header. | Ben 3.00, Ana 2.00, Cal 1.00 |
| 4. Click the Clocked Hrs column header. | Ana 3.00, Cal 1.50, Ben 1.00 |
| 5. Click the Labor Delta column header. | Ben +2.00, Cal -0.50, Ana -1.00 |
| 6. Click the Labor Delta column header again. | Ana -1.00, Cal -0.50, Ben +2.00 |
| 7. Click the ELR column header. | Cal $200.00/hr, Ben $150.00/hr, Ana $66.67/hr |
| 8. Click the Jobs column header. | Ben 2, then Ana 1 and Cal 1 (equal, so by name) |
| 9. Click the Labor Earned column header. | Cal $300.00, Ana $200.00, Ben $150.00 |
| 10. Click the Parts Earned column header. | Ben $30.00, Cal $10.00, Ana $0.00 |

**N2. A technician's lines sort by each figure and a dash stays last** (S7-R18, S7-R21)

Preconditions: technician "TP-S7-31 Ana" with Time Clock on. Customer "TP-S7-31 Customer". Three work orders with one approved line each, no parts, all marked Complete today: "TP-S7-31 Line 1" (Estimated 1.00, labor $100.00, clocked 2.00 by Ana), "TP-S7-31 Line 2" (Estimated 1.00, labor $300.00, assigned to Ana, nobody clocked it), "TP-S7-31 Line 3" (Estimated 1.00, labor $200.00, clocked 0.50 by Ana).

| Step | Expected |
|---|---|
| 3. Click the chevron on the TP-S7-31 Ana row. | The three lines show. |
| 4. Click the ELR column header. | Line 3 ($400.00/hr), Line 1 ($50.00/hr), Line 2 (dash) |
| 5. Click the ELR column header again. | Line 1 ($50.00/hr), Line 3 ($400.00/hr), Line 2 (dash, still last) |
| 6. Click the Labor Delta column header. | Line 2 (+1.00), Line 3 (+0.50), Line 1 (-1.00) |
| 7. Click the Clocked Hrs column header. | Line 1 (2.00), Line 3 (0.50), Line 2 (0.00) |
| 8. Click the Labor Earned column header. | Line 2 ($300.00), Line 3 ($200.00), Line 1 ($100.00) |

**N3. WO Line, Location and Billed Labor Rate sort lines inside each technician** (S7-R13, S7-R17)

Preconditions: role also has 'Work orders → View mode → Full View', at two locations "TP-S7-32 Location-A" (signed in) and "TP-S7-32 Location-B". `Make sure every column is turned on in Column Selection` (in place of S-COL). Technicians "TP-S7-32 Ana" and "TP-S7-32 Ben", active at both locations with Time Clock on. Customer "TP-S7-32 Customer". Three work orders with one approved line each, Estimated 1.00, no parts, clocked 1.00 hour today, marked Complete today: "TP-S7-32 Brake check" at Location-A, rate $100.00, clocked by Ana; "TP-S7-32 Alignment" at Location-B, rate $150.00, clocked by Ana; "TP-S7-32 Air test" at Location-A, rate $200.00, clocked by Ben. (Each location has its own labor rate at the price named.)

| Step | Expected |
|---|---|
| 3. Click the Location chip. | The Location panel opens. |
| 4. Click "Select all". | Both locations are selected. |
| 5. Press Escape to close the panel. | The panel closes and a Location column shows. |
| 6. Click the double chevron in the column header row. | Every technician is expanded. |
| 7. Click the WO Line column header. | Under Ana: Alignment, then Brake check. Ana is still above Ben. |
| 8. Click the Location column header. | Under Ana: Brake check (Location-A), then Alignment (Location-B). Ana is still above Ben. |
| 9. Click the Billed Labor Rate column header. | Under Ana: Alignment ($150.00), then Brake check ($100.00). Ana is still above Ben, although Ben's line has the highest rate. |
| 10. Click the Billed Labor Rate column header again. | Under Ana: Brake check, then Alignment. Ana is still above Ben. |

**N4. Lines finished on the same day sort by work order number, not by time** (S7-R19, S7-R21)

Preconditions: technician "TP-S7-33 Ana" with Time Clock on. Customer "TP-S7-33 Customer". Work orders 1, 2 and 3, made in that order at this location so that their numbers go up, with one approved line each ("TP-S7-33 Line 1", "Line 2", "Line 3": Estimated 1.00, labor $100.00, no parts, clocked 1.00 hour today by Ana). All are marked Complete today, a few minutes apart, in this order: Line 2, Line 3, Line 1.

| Step | Expected |
|---|---|
| 3. Click the chevron on the TP-S7-33 Ana row. | The three lines show, all with today's date. |
| 4. Click the Date column header. | Line 1, Line 2, Line 3: the smallest work order number first, not the line finished first. |

**N5. Equal lines of one work order keep the newest first** (S7-R21, S6-R6)

Preconditions: prepare over two days of the same month, finishing the lines at about midday. Technician "TP-S7-34 Ana" with Time Clock on. Customer "TP-S7-34 Customer". One work order with three approved lines, Estimated 1.00, no parts, each clocked 1.00 hour by Ana: "TP-S7-34 Line 1" (labor $100.00, marked Complete yesterday), "TP-S7-34 Line 2" (labor $100.00, marked Complete today), "TP-S7-34 Line 3" (labor $300.00, marked Complete yesterday).

| Step | Expected |
|---|---|
| 3. Click the chevron on the TP-S7-34 Ana row. | Line 2 (today) is above Line 1 and Line 3 (yesterday). |
| 4. Click the Subtotal column header. | Line 3 ($300.00), then Line 2, then Line 1: the two $100.00 lines keep the newest first. |

**N6. On Invoiced the Invoice column sorts by the number after the prefix** (S7-R17, S7-R20)

Preconditions: role also has 'Work orders → View mode → Full View', at two locations "TP-S7-35 Location-A" and "TP-S7-35 Location-B" whose prefixes differ. Technician "TP-S7-35 Ana", active at both with Time Clock on. Customer "TP-S7-35 Customer". One work order at each location with one approved line clocked 1.00 hour today by Ana, marked Complete and invoiced today. The invoice whose prefix comes **first** in the alphabet has the **larger** number (for example S2-10000 and S3-9999).

| Step | Expected |
|---|---|
| 3. Click the Location chip. | The Location panel opens. |
| 4. Click "Select all". | Both locations are selected. |
| 5. Press Escape to close the panel. | The panel closes. |
| 6. Click the Invoiced tab. | The Invoiced tab shows. |
| 7. Click the chevron on the TP-S7-35 Ana row. | The two lines show. |
| 8. Click the Invoice column header. | The smaller number (for example S3-9999) is above the larger (S2-10000). |
| 9. Click the Invoice column header again. | The larger number is above the smaller. |

## C. Coverage, statement by statement

"COVERED" means the named step would fail if the app did it wrong. Most tests named here also need the start lines of FD-02 to FD-04.

| Statement | Verdict |
|---|---|
| S6-R1 | COVERED: S6-01 steps 3 and 4. Unassigned row: S2-04 step 3. Deleted technician row: S4-27 |
| S6-R2 | COVERED: S6-02 steps 3 and 4 |
| S6-R2a | COVERED: S6-39 steps 11 and 12, S6-45 |
| S6-R2b | Up to 10,000 lines: COVERED on staging, S6-43. Above, screen order: COVERED, S6-44. "A line shared by two technicians counts twice": NOT BY HAND (needs between 5,001 and 10,000 shared lines) |
| S6-R3 | COVERED: S6-03, D-16, D-97 |
| S6-R4 | COVERED: S6-04 |
| S6-R5 | COVERED: S6-05 |
| S6-R6 | COVERED: S6-06 step 3 (at risk until FD-03 is fixed) |
| S6-R7 | COVERED: S6-07 and S6-08. Location value: D-21, S6-30 |
| S6-R8 | COVERED: S6-07 (format), S6-30 (time zone of the line's location; both dates recalculated and right) |
| S6-R9 | COVERED: S6-08 step 4 |
| S6-R9a | COVERED: S6-07, S6-09, S6-37, S6-38. Exports: S8-29, S8-30 |
| S6-R10 | COVERED: S6-07 (+0.40), S6-10 (+1.00) |
| S6-R11 | COVERED: S6-07 ($125.00/hr) |
| S6-R12 | PARTLY: a wrong formula passes (FD-08). No labor rate: question FD-20 |
| S6-R13 | COVERED: S6-11 |
| S6-R14 | COVERED: S6-12 |
| S6-R14a | Tag, style and tooltip: COVERED, S4-24, S4-33, S4-34, D-103. No tag when under 24 hours, corrected or typed in: COVERED, S6-32, S6-35, S6-36. Shared line: question FD-18 |
| S6-R15 | COVERED: S6-13. Each missing permission: see S6-N2 |
| S6-R15a | COVERED: S6-14 |
| S6-R16 | COVERED: S6-15 |
| S6-R17 | PARTLY: technician and location never hovered or surely cut (FD-05). WO Line: S6-16, D-14. Customer: D-41 |
| S6-R18 | COVERED: S6-17 and S6-44 (loading sign). The 1 second is measured by a script in S6-17 |
| S6-R18a | COVERED on staging: S6-43 |
| S6-R18b | COVERED on staging: S6-46. Over 50,000 lines: NOT BY HAND (no site has that many lines for one technician) |
| S6-R18c | COVERED: S6-43 and S6-46 are placed on staging |
| S6-N1a | NOT BY HAND: the app always gives a work order a number. I agree with the reason given |
| S6-N2 | COVERED, one permission each: S6-18, S6-33, S6-34 |
| S6-N3 | COVERED: S6-19 steps 6 and 8, D-21 |
| S6-N3a | COVERED: S6-20 |
| S6-N4 | COVERED: S6-21 |
| S6-N5 | PARTLY: only under 15 seconds (FD-09) |
| S6-N6 | COVERED: S6-23. Its place when sorted: question FD-19 |
| S6-E1 | COVERED: date and sorting S6-24; tab, Hours, Lines S6-25; Labor Rate, Location S6-26; while still loading S6-41. Technician filter: question FD-22 |
| Story 6 error 1 (over 50,000 lines) | NOT BY HAND: no such data and it cannot be made on the screens |
| Story 6 error 2 (lines cannot load) | COVERED: S6-42 and S6-45 (message, Retry, loaded lines stay). The error toast after a server error: NOT BY HAND for the lines (a tester can cut the connection, but cannot make the server fail) |
| S7-R1 | COVERED: S7-01 (Completed). Unrunnable as written (FD-01). Invoice header: S6-08 |
| S7-R2 | COVERED: S7-02, D-18 |
| S7-R3 | COVERED: S7-03, S7-02 |
| S7-R4 | COVERED: S7-02, D-18 |
| S7-R5 | COVERED: S7-04 |
| S7-R6 | COVERED: S7-05 (needs FD-04) |
| S7-R7 | PARTLY: Subtotal S7-06, parts S7-07. Labor never (FD-06) |
| S7-R8 | COVERED: S7-08, D-20 |
| S7-R9 | COVERED: S7-09 (needs FD-04 and FD-24) |
| S7-R10 | COVERED: S7-10 (needs FD-01), D-02, D-40 |
| S7-R11 | COVERED: S7-11, D-44 to D-47 |
| S7-R12 | COVERED: S7-12, D-40. Large values: S2-11 |
| S7-R13 | Text: COVERED, S7-17 (weak, FD-10), S7-28. Dates: COVERED, S7-20. Work order numbers: COVERED, S7-21, S7-22. Invoice numbers: GAP (FD-16). Figures and second click: COVERED, S7-14 |
| S7-R14 | COVERED: S7-15 |
| S7-R15 | COVERED: S7-16 (step 3 wrong, FD-17), S2-05, S2-07 |
| S7-R16 | Subtotal: COVERED, S7-14. Clocked Hrs: only that the two special rows stay on top, S2-07. Hours, Clocked Hrs order, Labor Delta, ELR order, Jobs, labor, parts: GAP (FD-12) |
| S7-R17 | Date, Work Order, Customer: COVERED, S7-20, S7-21, S7-17. "Technicians stay A to Z": PARTLY (FD-10). WO Line, Location, Billed Labor Rate: GAP (FD-14). Invoice: GAP (FD-16) |
| S7-R18 | Subtotal: PARTLY, S7-18 and S6-40 (FD-10, FD-11). Other figures: GAP (FD-13) |
| S7-R19 | Capitals and accents: COVERED, S7-19. Only an accent differs: COVERED, S7-28, S7-29. "Dates sort by the day shown": PARTLY, the time of day is never excluded (FD-15) |
| S7-R20 | Work Order: COVERED, S7-21, S7-22. Invoice: GAP (FD-16) |
| S7-R21 | Dash last, technicians: PARTLY, S7-23 (FD-10). Dash last, lines: GAP (FD-13). Tie by technician name: PARTLY, S7-24 (FD-10). Tie for lines: GAP (FD-15). Direction of a tie: question FD-21 |
| S7-R22 | PARTLY: S7-25 and S3-11, only without closing the page (FD-07). Other filters not remembered: Date only, S7-25. A page link keeps them: S5-49, S5-50 |
| S7-R23 | COVERED: S7-26, D-23 |
| S7-R24 | COVERED: S7-12 with S7-26 step 4 |
| S7-R25 | COVERED: S7-27 |
| S7-N1 | COVERED: narrow window S7-12, S7-08; optional column and Location S7-13 |

Reasons for "not testable" in tp_lib.py that belong to my part (a work order with no number, over 50,000 lines): I agree with both.

## D. Every test of my part

FD-02 and FD-04 are missing start lines, not faults in what the test checks. "Content" says whether the test is right apart from them.

| Test | Title | Content | Findings |
|---|---|---|---|
| 10006304 [S6-01] | A technician's chevron shows and hides that technician's lines | OK | FD-02, FD-04 |
| 10006305 [S6-02] | The header chevron expands and collapses every technician | OK | FD-02, FD-04 |
| 10006306 [S6-03] | An expanded technician's row stays pinned while their lines scroll | OK | FD-02, FD-04 |
| 10006307 [S6-04] | The next technician's row pushes the pinned row off | OK | FD-02, FD-04 |
| 10006308 [S6-05] | The pinned row's chevron collapses that technician | OK | FD-02, FD-04 |
| 10006309 [S6-06] | Lines show newest first | see findings | FD-02, FD-03, FD-04 |
| 10006310 [S6-07] | A line on Completed shows Date, Work Order and every shown column | see findings | FD-02, FD-04, FD-08 |
| 10006311 [S6-08] | A line on Invoiced shows the invoice number in the Invoice column | OK | FD-02, FD-04 |
| 10006312 [S6-09] | Completed shows the work order number on invoiced and open lines alike | OK | FD-02, FD-04 |
| 10006313 [S6-10] | Labor Delta on a line nobody clocked equals its hours | OK | FD-02, FD-04 |
| 10006314 [S6-11] | Jobs is blank on lines and Billed Labor Rate is blank on technician rows | OK | FD-02 |
| 10006315 [S6-12] | A line nobody clocked shows the Not clocked tag in its Technician cell | OK | FD-02, FD-04 |
| 10006316 [S6-13] | On Invoiced the invoice number opens the work order's Finance page | OK | FD-02, FD-04 |
| 10006317 [S6-14] | On Completed the work order number opens the work order's Lines page | OK | FD-02, FD-04 |
| 10006318 [S6-15] | The customer name opens the customer | OK | FD-02, FD-04 |
| 10006319 [S6-16] | Long technician, customer, line and location names end in an ellipsis | see findings | FD-01, FD-02, FD-04, FD-05 |
| 10006321 [S6-18] | Without See Financial Data the invoice number is plain text | OK | FD-02, FD-04 |
| 10006322 [S6-19] | A line at another location shows its number as plain text | see findings | FD-02, FD-04, FD-26 |
| 10006323 [S6-20] | Without Work Orders → View the work order number is plain text | OK | FD-02, FD-04 |
| 10006324 [S6-21] | Without Customers → View the customer name is plain text | OK | FD-02, FD-04 |
| 10006325 [S6-22] | A line clocked for under 36 seconds shows a dash in ELR | see findings | FD-02, FD-04, FD-09 |
| 10006326 [S6-23] | A work order with no customer shows (No company) as plain text | see findings | FD-02, FD-04, FD-19 |
| 10006327 [S6-24] | Changing a filter collapses every technician but sorting does not | see findings | FD-02, FD-03, FD-04, FD-22 |
| 10006328 [S6-25] | Switching tab, Hours or Lines collapses every technician | see findings | FD-02, FD-04, FD-22 |
| 10006329 [S6-26] | Changing Labor Rate or Location collapses every technician | see findings | FD-02, FD-04, FD-22, FD-26 |
| 10008053 [S6-30] | A line's Date shows the day at its own location | OK | FD-02, FD-04 |
| 10008069 [S6-31] | On a shared line only the technician who forgot gets the Forgotten tag | see findings | FD-02, FD-04, FD-18 |
| 10008070 [S6-32] | A clock-in just under 24 hours shows no Forgotten tag | OK | FD-02, FD-04 |
| 10008071 [S6-33] | Without Invoicing & Payments → View the invoice number is plain text | OK | FD-02, FD-04 |
| 10008072 [S6-34] | Without Work Orders → View the invoice number is plain text | OK | FD-02, FD-04 |
| 10008091 [S6-35] | A corrected entry still over 24 hours long shows no Forgotten tag | OK | FD-02, FD-04 |
| 10008092 [S6-36] | A 26-hour entry typed in by hand counts in full with no Forgotten tag | OK | FD-02, FD-04 |
| 10008101 [S6-37] | Work Order shows the number as saved at a location with no Shop Id | OK | FD-02, FD-04 |
| 10008102 [S6-38] | Invoice shows the number as saved at a location with no Shop Id | OK | FD-02, FD-04 |
| 10008146 [S6-39] | A technician with over 500 lines shows every line as you scroll | see findings | FD-02, FD-04, FD-27 |
| 10008147 [S6-40] | Sorting a technician with over 500 lines sorts all of their lines | see findings | FD-02, FD-03, FD-04, FD-11, FD-27 |
| 10008148 [S6-41] | Changing the date while lines are still loading leaves no old lines behind | see findings | FD-02, FD-04, FD-25 |
| 10008159 [S6-44] | Expand all above 10,000 lines loads the technicians on screen first | OK | FD-02, FD-04 |
| 10006330 [S7-01] | The columns run in a fixed order from Technician to Subtotal | see findings | FD-01, FD-02, FD-26 |
| 10006331 [S7-02] | Column Selection names the number column by tab and the hours column by Hours | OK | FD-02, FD-04 |
| 10006332 [S7-03] | The Location column shows only when two or more locations are selected | see findings | FD-04, FD-26 |
| 10006333 [S7-04] | Jobs and Billed Labor Rate start hidden and every other column shown | OK | OK |
| 10006334 [S7-05] | Turning a column off and on keeps the column order | OK | FD-02, FD-04 |
| 10006335 [S7-06] | Subtotal is pinned at the right and bold | OK | FD-04 |
| 10006336 [S7-07] | The last money column is pinned when Subtotal is hidden | see findings | FD-02, FD-04, FD-06 |
| 10006337 [S7-08] | Columns scroll under the pinned Subtotal | OK | FD-02 |
| 10006338 [S7-09] | With labor, parts and Subtotal hidden no column is pinned | see findings | FD-02, FD-04, FD-24 |
| 10006339 [S7-10] | No column header wraps onto a second line | see findings | FD-01, FD-02, FD-26 |
| 10006340 [S7-11] | Expanding, sorting and filtering never shift a column | see findings | FD-02, FD-03, FD-04, FD-23 |
| 10006341 [S7-12] | The default columns fit a 1,640 px window without scrolling | OK | OK |
| 10006342 [S7-13] | An optional column or the Location column makes the table scroll | see findings | FD-02, FD-26 |
| 10006343 [S7-14] | Text and numbers sort ascending first, figures descending first | see findings | FD-02, FD-03, FD-04, FD-10 |
| 10006344 [S7-15] | The report opens sorted by Technician A to Z | OK | OK |
| 10006345 [S7-16] | Unassigned and Deleted technician stay on top whatever the sort | see findings | FD-02, FD-03, FD-04, FD-17 |
| 10006346 [S7-17] | A line column sorts lines inside each technician only | see findings | FD-02, FD-03, FD-04, FD-10 |
| 10006347 [S7-18] | A figure column sorts lines inside each technician too | see findings | FD-02, FD-03, FD-04, FD-10 |
| 10006348 [S7-19] | Names sort ignoring capitals and accents | see findings | FD-02, FD-03, FD-04 |
| 10006349 [S7-20] | Dates sort by the day shown | see findings | FD-02, FD-03, FD-04 |
| 10006350 [S7-21] | Numbers sort by the number after the location prefix | see findings | FD-01, FD-02, FD-03, FD-04, FD-10 |
| 10006351 [S7-22] | Shorter numbers sort before longer ones | see findings | FD-02, FD-03, FD-04 |
| 10006352 [S7-23] | Empty values sort last both ways | see findings | FD-02, FD-03, FD-04, FD-10 |
| 10006353 [S7-24] | Ties fall back to the technician name | see findings | FD-02, FD-03, FD-04, FD-10, FD-21 |
| 10006354 [S7-25] | Column choice, sort and tab are remembered but other filters are not | see findings | FD-02, FD-03, FD-04, FD-07 |
| 10006355 [S7-26] | Spare width goes to Customer first, up to about 28 characters | OK | FD-02 |
| 10006356 [S7-27] | With WO Line hidden Customer does not grow | OK | FD-02 |
| 10008096 [S7-28] | Customers that differ only in an accent are not mixed when sorted | see findings | FD-02, FD-03, FD-04 |
| 10008097 [S7-29] | Of two technicians that differ only in an accent, the plain name is first | see findings | FD-02, FD-03, FD-04 |

34 of 67 tests are right apart from the start lines. 3 have no finding at all (S7-04, S7-12, S7-15).

## Counts

UNRUNNABLE 4, PARTLY 7, GAP 5, WRONG 1, QUESTION 5, WORDING 5. Total 27.
