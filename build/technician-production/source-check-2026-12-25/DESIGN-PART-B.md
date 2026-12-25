# FM - Sales by Technician (Technician Production): design check, part B

Checked 25 Dec 2026. Design artifact 34d904d4-02c9-4c87-a805-9adcbd92f8a6 (https://claude.ai/artifact/7XW1BTKejUkiwrjgyqxrBf), version 1797284261-8520, changed 14 Dec 2026 21:37 UTC. Compared with PRD v29, the PO answers of 14 Dec 2026 and the 283 tests in authoring/FINAL-DRAFTS.json. Nothing was changed in TMS, Jira or the design.

## 1. Result in short

- 21 boards read. 16 changed (new pictures; five of them also new captions), 5 My Timesheets boards unchanged (files byte-identical to the 14 Dec copy).
- 27 new pictures and the 6 unchanged My Timesheets pictures looked at, all 33.
- The design now agrees with PRD v29 and the PO's answers on the points that were open: "Work Order" heading on Completed (question 3), briefcase-with-clock icon (1), pinned row with chevron and bold name only (8), bold Subtotal in the PDF (7).
- The tests for these screens were already written to the PRD, so the redraw itself makes almost no test text wrong. What needs changing: 22 tests change text (section 3), 104 test-and-picture links are replaced (section 4), and 8 tests attach a picture that never fitted (section 5).
- 5 new tests proposed (section 6). No test should be deleted (section 7). No design point contradicts a PRD requirement outright. Section 8 lists 5 differences: 2 are questions for the PO, 1 is for the designer, 2 need nothing.

## 2. Coverage

Pictures are in sources/design-7XW1BTKe-2026-12-14b/img/, board text in sources/design-7XW1BTKe-2026-12-14b/project/.

| Board | Pictures read | Tests that cover it | Verdict |
|---|---|---|---|
| expand-one | e_one.png | S6-01, S6-02, S6-06, S6-07, S6-09, S6-13 to S6-16, D-12, D-41, D-44 | Covered. New caption matches S6-07, S6-09, S6-14. D-12 has one wrong phrase (chevron colour) |
| expand-pinned | e_pin_a.png, e_pin_c.png, e_pin_b.png | S6-03, S6-04, S6-05, D-16, D-97 | Covered. Design now shows what the PO answered; S6-03 should state it too |
| expand-unclocked | e_unclocked.png | S4-02, S6-10, S6-12, S10-06, D-13 | Covered, no text change |
| expand-all | e_all.png | S2-04, S4-03, S6-02, D-17, D-45 | Covered. S4-03 names a row that does not exist |
| expand-shared | e_shared_a.png, e_shared_b.png | S4-01, D-14, D-41 | Covered, no text change. The board's captions disagree with its own pictures (section 8) |
| expand-negative | e_negative.png | S4-17, D-15 | Look covered. "Taken off the totals" is not tested: new test N3 |
| columns-select | c_select.png, c_select_on.png | S7-01, S7-02, S7-04, S7-05, S7-10, D-18, D-19 | Covered, but the order of the list is not checked: add to D-18 |
| columns-pinned | c_all_left.png, c_all_right.png | S6-07, S6-11, S7-06, S7-08, D-19, D-20, D-40 | Covered, no text change |
| columns-location | c_loc.png, c_loc_lines.png | S6-19, S7-03, S7-13, S8-06, D-13, D-21, D-49 | Covered except the new sentence "Each line is dated on its own location's day": S5-03 is now wrong, new test N1. "All locations" row is now "Select all" |
| columns-sort | c_sort_1.png, c_sort_2.png | S2-05, S7-14 to S7-16, D-22, D-46 | Covered, no text change |
| columns-customer-width | k_customer_width.png (1920 × 1080) | S7-26, S7-27, D-23 | Covered, but S7-26 and S7-27 use a customer name too long to pass. The picture also shows S5-01 needs a wider window |
| exports-menu | x_menu.png | S8-01, D-24 | Covered; new caption lists the same four names in the same order |
| exports-pdf | x_pdf_completed_summary-1.png, x_pdf_invoiced_summary-1.png | S8-02, S8-08, S8-13, D-25, D-48 | Covered. Every Subtotal is now bold, as D-25 already says |
| exports-csv | x_csv_summary.png | S8-12, S8-14, S8-15, D-27 | Covered, no text change |
| exports-expanded | x_pdf_completed_expanded-1.png, x_csv_expanded.png, x_expanded_cap.png | S8-03, S8-04, S8-13, S8-21, S8-23, D-26, D-27, D-28, D-43, D-50 | Covered. D-28 misses "Close"; D-26 wording can mislead |
| dark-expand | d_expand.png, d_menu.png | S10-04, S10-05, D-33, D-34 | Covered except the pinned name in dark mode: new test N4 |
| ts-before | af16605b… (unchanged) | D-35 | Unchanged. Shows the page before the feature; nothing to test |
| ts-full-light | 32b90845…, e6a948a3… (unchanged) | S11-01 to S11-04, S11-10, D-35, D-36 | Unchanged. Comma in figures of 1,000 or more is not tested: new test N2 |
| ts-full-dark | 17f6e7fd… (unchanged) | D-37 | Unchanged, covered |
| ts-phone | 8b63ba2f… (unchanged) | S11-12, D-38 | Unchanged. S11-12 cannot be started as written |
| ts-tech-view | f43b15eb… (unchanged) | S11-07, D-39 | Unchanged, covered |

## 3. Tests whose text must change (22 tests)

### 3.1 Because the design, the PRD or the PO changed, or the design shows something the test misses

| Test | Where | Exact old text | Exact new text | Why |
|---|---|---|---|---|
| S6-19 (TMS 10006322) | Step 4 | Click "All locations". | Click "Select all". | PRD v29 S5-R18: "Select all" selects them all; the panel no longer has an "All locations" row (PO correction, evening of 14 Dec). |
| S6-26 (TMS 10006329) | Step 9 | Click "All locations". | Click "Select all". | PRD v29 S5-R18: "Select all" selects them all; the panel no longer has an "All locations" row (PO correction, evening of 14 Dec). |
| S7-03 (TMS 10006332) | Step 4 | Click "All locations". | Click "Select all". | PRD v29 S5-R18: "Select all" selects them all; the panel no longer has an "All locations" row (PO correction, evening of 14 Dec). |
| S7-13 (TMS 10006342) | Step 8 | Click "All locations". | Click "Select all". | PRD v29 S5-R18: "Select all" selects them all; the panel no longer has an "All locations" row (PO correction, evening of 14 Dec). |
| S8-06 (TMS 10006362) | Step 7 | Click "All locations". | Click "Select all". | PRD v29 S5-R18: "Select all" selects them all; the panel no longer has an "All locations" row (PO correction, evening of 14 Dec). |
| S8-11 (TMS 10006367) | Step 4 | Click "All locations". | Click "Select all". | PRD v29 S5-R18: "Select all" selects them all; the panel no longer has an "All locations" row (PO correction, evening of 14 Dec). |
| S6-03 (TMS 10006306) | Step 4 result | The TP-S6-3 Ana row stays pinned just under the column headers while the lines scroll under it. | The TP-S6-3 Ana row stays pinned just under the column headers while the lines scroll under it. It shows only the chevron and the name in bold, with no figures. | S6-R3 second sentence; the design now draws it. Only D-97 says it today. |
| D-18 (TMS 10006443) | Step 3 result | Every other column is on: blue knob on the right, light blue track. | Every other column is on: blue knob on the right, light blue track. \| The list reads, top to bottom: Date, Work Order, Customer, WO Line, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, Labor Earned, Parts Earned, Subtotal (scroll the list to see the last ones). | New picture c_select.png shows this order down to Labor Earned; the last two come from S7-R1 and S7-R4. No test checks the order. |
| D-28 (TMS 10006453) | Step 6 result | A solid red toast with white text and a white warning triangle on its left shows | A solid red toast at the bottom right, with white text, a white warning triangle on its left and "Close" in white on its right, shows | x_expanded_cap.png shows "Close"; no test mentions it. The rest of the sentence stays. |
| D-26 (TMS 10006451) | Step 5 result | "Not clocked" shows in regular grey text in the Technician column | "Not clocked" shows in the same text as the other values of that line in the Technician column | In the new PDF picture the words have the same size and colour as the rest of the line; "grey" reads like the small muted tag on the screen. |
| D-12 (TMS 10006437) | Step 3 result | TP-D-12 Ana's chevron turns blue and points down. | TP-D-12 Ana's chevron points down; it is blue, like the chevron on every other row. | Every chevron in the design is blue, collapsed or expanded, so nothing "turns" blue. |

### 3.2 S5-03 (TMS 10006274): rewrite the whole test

The columns-location board now says "Each line is dated on its own location's day", and PRD v29 S5-R3 says "Each line is dated in the time zone of its work order's location, so it counts on the same day whoever runs the report". The test expects the opposite: step 8 expects the line on "Today" for a reader at Location-B. Under v29 it must not be there.

- Old title: The date range follows the time zone of the signed-in location
- New title: A line keeps its own location's day whoever reads the report
- Preconditions: keep all; replace the last one with: "The time "TP-S5-3 Line 1" was marked Complete is fixed above, so between the steps only the signed-in location changes." Add: "Do not prepare this test on the first or last day of a month at TP-S5-3 Location-A."
- Steps 1 to 7: no change. From step 8:

| Step | New step | New result |
|---|---|---|
| 8 | Click "Today". | "TP-S5-3 Line 1" is not listed: it counts on the day it was finished at TP-S5-3 Location-A, which has not started yet at TP-S5-3 Location-B. |
| 9 | Click the Date chip. | The Date panel opens. |
| 10 | Click "This month". | TP-S5-3 Ana's row shows. |
| 11 | Click the chevron on the TP-S5-3 Ana row. | "TP-S5-3 Line 1" shows the date it was finished at TP-S5-3 Location-A. |
| 12 | Switch to TP-S5-3 Location-A in the top bar. | TP-S5-3 Location-A is the active location. |
| 13 | Reload the page. | The report still shows "This month" for both locations. |
| 14 | Click the chevron on the TP-S5-3 Ana row. | "TP-S5-3 Line 1" shows the same date as in step 11. |
| 15 | Click the Date chip. | The Date panel opens. |
| 16 | Click "Yesterday". | TP-S5-3 Ana's row shows: the line was finished yesterday at TP-S5-3 Location-A. |

This is a PRD v29 change too, so the PRD check may also report it. Use one rewrite.

### 3.3 Faults I found while reading these tests against the pictures (not caused by the redraw)

| Test | Where | Exact old text | Exact new text | Why |
|---|---|---|---|---|
| S7-26 (TMS 10006355) | Precondition 5 (customer name) | TP-S7-26 Customer Name Of 28 Letters | TP-S7-26 Harbor Trucks | The old name has 36 characters. Customer stops at 190 px, about 28 characters (S7-R23), and the new picture cuts "Tega Cay Truck & Trailer Repair" (31). Step 3 "reads in full" would fail on a correct build. The new name has 22. |
| S7-27 (TMS 10006356) | Precondition 5 (customer name) | TP-S7-27 Customer Name Of 28 Letters | TP-S7-27 Harbor Trucks | Same as S7-26. |
| S5-01 (TMS 10006272) | Precondition 2 | Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode. | Use a desktop browser window about 1,920 px wide with the sidebar open, in light mode. | With the Location chip shown, the six chips and the tabs need about 1,490 px (measured on k_customer_width.png); a 1,700 px window leaves about 1,390 px, so the chips would wrap as S5-E3 allows and the test would fail on a correct build. At 1,920 px the design shows them on one row. My measurement, not a PRD figure. Part A's board, reported because my picture shows it. |
| S4-03 (TMS 10006246) | Step 3 | Click the chevron on the TP-S4-3 Unassigned row. | Click the chevron on the Unassigned row. | The row is called "Unassigned"; there is no "TP-S4-3 Unassigned" row. |
| S4-27 (TMS 10006270) | Step 3 | Click the chevron on the TP-S4-27 Deleted technician row. | Click the chevron on the "Deleted technician" row. | The row is called "Deleted technician". |
| S6-19 (TMS 10006322) | Step 7 result, plus a new step 8 | Click the Invoiced tab. / On Invoiced, "TP-S6-19 Line 1"'s invoice number is plain text. "TP-S6-19 Customer" is still a link. | Step 7 "Click the Invoiced tab." → "The Invoiced tab shows." Step 8 "Click the chevron on the TP-S6-19 Ana row." → "On Invoiced, "TP-S6-19 Line 1"'s invoice number is plain text. "TP-S6-19 Customer" is still a link." | Changing the tab collapses every technician (S6-E1), so the line is not on screen after step 7. |
| S4-21 (TMS 10006264) | Step 5 result, plus a new step 6 | Click "Tech time". / "TP-S4-21 Line 1" reads Tech Hrs 0.00, Clocked Hrs 1.50 and Labor Delta -1.50. | Step 5 "Click "Tech time"." → "The hours column reads "Tech Hrs"." Step 6 "Click the chevron on the TP-S4-21 Ana row." → ""TP-S4-21 Line 1" reads Tech Hrs 0.00, Clocked Hrs 1.50 and Labor Delta -1.50." | Changing Hours collapses every technician (S6-E1). |
| S4-16 (TMS 10006259) | Step 8 result, plus a new step 9; old step 9 becomes 10 | Reload the page. / "TP-S4-16 Line 1" still reads Parts Earned $90.00 on Completed. | Step 8 "Reload the page." → "The report shows on Completed." Step 9 "Click the chevron on the TP-S4-16 Ana row." → ""TP-S4-16 Line 1" still reads Parts Earned $90.00 on Completed." Step 10 is the old step 9, unchanged. | Open rows are not in the list of things the report remembers (S7-R22), so the line is most likely collapsed after a reload. |
| S11-05 (TMS 10006400) | Step 2 and step 3 results | My Timesheets opens. / My Timesheets opens. / Completed Hours reads Tech Time 1.50 and Estimated Time 2.00. | Step 2 result: "My Timesheets opens. \| Completed Hours reads Tech Time 1.50 and Estimated Time 2.00." Step 3 result: "The Reports menu opens." | The card is read on My Timesheets, not on opening the Reports menu. |
| S11-06 (TMS 10006401) | Step 2 and step 3 results | My Timesheets opens. / Invoiced Hours reads Tech Time 1.50 and Estimated Time 2.00. | Step 2 result: "My Timesheets opens. \| Invoiced Hours reads Tech Time 1.50 and Estimated Time 2.00." Step 3 result: "The Reports menu opens." | Same as S11-05. |
| S11-12 (TMS 10006407) | Step 1 and its result | Click your name at the top right. / The profile menu opens. | Step 1 "Open the menu with the three-line icon at the top left." → "The menu opens." | The phone picture has no name at the top right, only the three-line icon. D-38 already starts this way. |

"All ..." rows are also clicked in tests of part A's screens: S5-11 (TMS 10006282), S5-17 (TMS 10006288), S5-23 (TMS 10006294), S5-24 (TMS 10006295), S9-03 (TMS 10006382), S9-05 (TMS 10006384). D-93 (TMS 10006479) expects the opposite of the PO's correction ("All technicians", no "Clear selection"). Part A owns these texts.

## 4. Pictures to replace

Every one of these tests attaches the old picture. New files are in sources/design-7XW1BTKe-2026-12-14b/img/.

| Old picture | New picture | Tests that attach it |
|---|---|---|
| 4c7381a3….png | e_one.png | S6-01 (TMS 10006304), S6-07 (TMS 10006310), S6-13 (TMS 10006316), S6-14 (TMS 10006317), S6-16 (TMS 10006319), D-12 (TMS 10006437), D-41 (TMS 10006468), D-44 (TMS 10006471) |
| 28c7a5e0….png | e_pin_a.png | S6-03 (TMS 10006306), S6-05 (TMS 10006308), D-16 (TMS 10006441), D-97 (TMS 10006483) |
| 532da8fb….png | e_pin_c.png | S6-03 (TMS 10006306), D-13 (TMS 10006438), D-16 (TMS 10006441), D-97 (TMS 10006483) |
| bcd53b0d….png | e_pin_b.png | S6-04 (TMS 10006307), D-16 (TMS 10006441), D-97 (TMS 10006483) |
| 4d564df3….png | e_unclocked.png | S4-02 (TMS 10006245), S6-10 (TMS 10006313), S6-12 (TMS 10006315), S10-06 (TMS 10006394), D-13 (TMS 10006438) |
| a0032ece….png | e_all.png | S2-04 (TMS 10006209), S4-03 (TMS 10006246), S6-02 (TMS 10006305), D-17 (TMS 10006442), D-45 (TMS 10006472) |
| 145e032e….png | e_shared_a.png | S4-01 (TMS 10006244), D-14 (TMS 10006439), D-41 (TMS 10006468) |
| 8e08bfc1….png | e_shared_b.png | S4-01 (TMS 10006244), D-14 (TMS 10006439) |
| 7ff05760….png | e_negative.png | S4-17 (TMS 10006260), D-15 (TMS 10006440) |
| e6d99d1f….png | c_select.png | S7-01 (TMS 10006330), S7-02 (TMS 10006331), S7-04 (TMS 10006333), S7-10 (TMS 10006339), D-18 (TMS 10006443) |
| 71c58132….png | c_select_on.png | S7-01 (TMS 10006330), S7-10 (TMS 10006339), D-19 (TMS 10006444) |
| 92c944f9….png | c_all_left.png | S6-07 (TMS 10006310), S6-11 (TMS 10006314), D-19 (TMS 10006444), D-20 (TMS 10006445), D-40 (TMS 10006467) |
| 02e94e27….png | c_all_right.png | S6-11 (TMS 10006314), S7-06 (TMS 10006335), S7-08 (TMS 10006337), D-20 (TMS 10006445) |
| fe90cd54….png | c_loc.png | S7-03 (TMS 10006332), S7-13 (TMS 10006342), D-21 (TMS 10006446), D-49 (TMS 10006455) |
| 2b62a8f1….png | c_loc_lines.png | S7-03 (TMS 10006332), S7-13 (TMS 10006342), D-13 (TMS 10006438), D-21 (TMS 10006446) |
| 049e1d2c….png | c_sort_1.png | S2-05 (TMS 10006210), S7-14 (TMS 10006343), S7-16 (TMS 10006345), D-22 (TMS 10006447), D-46 (TMS 10006473) |
| 6493ec6b….png | c_sort_2.png | S2-05 (TMS 10006210), S7-14 (TMS 10006343), S7-21 (TMS 10006350), D-22 (TMS 10006447), D-46 (TMS 10006473) |
| 4041aaf2….png | k_customer_width.png | S7-26 (TMS 10006355), D-23 (TMS 10006448) |
| 26bda3cf….png | x_menu.png | S8-01 (TMS 10006357), D-24 (TMS 10006449) |
| b4b69131….png | x_pdf_completed_summary-1.png | S8-02 (TMS 10006358), S8-08 (TMS 10006364), D-25 (TMS 10006450) |
| 35a02fdb….png | x_pdf_invoiced_summary-1.png | S8-02 (TMS 10006358), S8-13 (TMS 10006369), D-25 (TMS 10006450), D-48 (TMS 10006454) |
| 323432e7….png | x_csv_summary.png | S8-04 (TMS 10006360), S8-14 (TMS 10006370), S8-15 (TMS 10006371), D-27 (TMS 10006452) |
| 473ff51f….png | x_pdf_completed_expanded-1.png | S8-03 (TMS 10006359), D-26 (TMS 10006451), D-43 (TMS 10006470) |
| 58284177….png | x_csv_expanded.png | S8-03 (TMS 10006359), S8-13 (TMS 10006369), S8-23 (TMS 10006379), D-27 (TMS 10006452), D-43 (TMS 10006470), D-50 (TMS 10006475) |
| 897653ac….png | x_expanded_cap.png | S8-06 (TMS 10006362), S8-21 (TMS 10006377), D-28 (TMS 10006453) |
| 1035103b….png | d_expand.png | S10-04 (TMS 10006392), S10-05 (TMS 10006393), D-34 (TMS 10006461), D-97 (TMS 10006483) |
| 033536e4….png | d_menu.png | S10-04 (TMS 10006392), D-33 (TMS 10006460) |

That is 104 links on 73 tests. The six My Timesheets pictures (af16605b, 32b90845, e6a948a3, 17f6e7fd, 8b63ba2f, f43b15eb) did not change and stay attached.

## 5. Pictures that never fitted their test

Do not carry the new version of the old picture over for these; use this instead.

| Test | Attached now | Problem | Use instead |
|---|---|---|---|
| S6-13 (TMS 10006316) | e_one (Completed tab) | The test is about the Invoiced tab | The new Invoiced-tab picture from part A |
| S7-21 (TMS 10006350) | c_sort_2 (sorting by Subtotal) | The test sorts by number prefix | c_loc_lines.png (shows S2- and S3- numbers) |
| S8-04 (TMS 10006360) | x_csv_summary (Summary, Completed) | The test is the Expanded CSV on Invoiced | x_pdf_invoiced_summary-1.png for the Invoiced headings; the design has no Invoiced Expanded file |
| S8-06 (TMS 10006362) | x_expanded_cap (red "too large" message) | The test is about the Location column | c_loc.png |
| S8-13 (TMS 10006369) | x_pdf_invoiced_summary-1, x_csv_expanded | The test opens the Expanded PDF | x_pdf_completed_expanded-1.png |
| S8-15 (TMS 10006371) | x_csv_summary | The test opens the Expanded CSV | x_csv_expanded.png |
| S10-07 (TMS 10006395) | 8b63ba2f (My Timesheets on a phone) | Wrong page; the design has no phone picture of the report | No picture |
| S5-01 (TMS 10006272) | a67b8b1f (1,600 px, chips under the tabs) | The test expects one row | k_customer_width.png |

## 6. New tests proposed

Titles are 80 characters or fewer. Each has one result per step.

**N1. Each line shows the date of its own location** (S5-R3, S6-R8; board columns-location; picture c_loc_lines.png)
Preconditions:
- Sign in as a user whose role has 'Page Access → Reports' and 'Work Orders → View mode → Full View', at two locations: "TP-N1 Location-A" with time zone UTC+14 (for example Pacific/Kiritimati) and "TP-N1 Location-B" with time zone UTC-11 (for example Pacific/Pago_Pago). TP-N1 Location-B is the active location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Have a technician "TP-N1 Ana": active staff member at both locations with Time Clock on. Have a customer named "TP-N1 Customer".
- Have one work order for "TP-N1 Customer" at each location, each with one approved line (Estimated time 1.00 hours, labor $100.00, no parts): "TP-N1 Line A" at TP-N1 Location-A and "TP-N1 Line B" at TP-N1 Location-B. TP-N1 Ana clocked into each for exactly 1.00 hour (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given).
- Both lines were marked Complete between 12:00 and 12:50 UTC on the same day (02:00 to 02:50 the next day at TP-N1 Location-A, 01:00 to 01:50 that day at TP-N1 Location-B). Do not use the last day of a month.

| Step | Do | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The report opens on the Completed tab. |
| 3 | Click the Location chip. | The Location panel opens. |
| 4 | Click "Select all". | Both locations are selected. |
| 5 | Press Escape to close the panel. | A Location column shows. |
| 6 | Click the chevron on the TP-N1 Ana row. | "TP-N1 Line A" shows a date one day later than "TP-N1 Line B", although both were finished in the same hour. |

**N2. Design: Card hours of 1,000 or more show a comma** (S11-R10; board ts-full-light; pictures 32b90845, e6a948a3)
The PRD only asks for two decimals; the comma comes from the design (1,668.56 on the card, 2,611.36 in Totals). See question 2 in section 8 before adding it.
Preconditions:
- Sign in as a technician whose staff record has Time Clock on, whose role has 'Work Orders → View mode → Full View', and who clocked more than 1,000 hours on work orders at this location last year.
- Use a desktop browser window about 1,700 px wide, in light mode.

| Step | Do | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "Last year". | WO Hours on the card has a comma and two decimals, for example 1,668.56. |
| 5 | Scroll to the bottom of the table. | WO Hours in the Totals row reads the same, comma included. |

**N3. A credited part is taken off the Totals row** (S4-R18, S2-R10; board expand-negative; picture e_negative.png)
S4-17 and D-15 check only the technician's own row.
Preconditions:
- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Have technicians "TP-N3 Ana" and "TP-N3 Ben": active staff members at this location with Time Clock on. Have a customer named "TP-N3 Customer".
- Have work order 1 for "TP-N3 Customer" with one approved line, Estimated time 1.00 hours, no labor, parts $100.00. TP-N3 Ana clocked into it for exactly 1.00 hour today (clock in and out on the line with Clock In in the top bar, then in Reports → Timesheet Activities edit that record so it runs exactly the time given).
- Have work order 2 for "TP-N3 Customer" with one approved line, Estimated time 1.00 hours, no labor, and one part credited back (quantity -1 at $17.61). TP-N3 Ben clocked into it for exactly 1.00 hour today, set the same way.
- Both lines are marked Complete today.

| Step | Do | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The report opens on the Completed tab. |
| 3 | Click the Technician chip. | The Technician panel opens. |
| 4 | Leave only TP-N3 Ana and TP-N3 Ben selected. | Only those two are ticked. |
| 5 | Press Escape to close the panel. | TP-N3 Ana's Parts Earned reads $100.00, TP-N3 Ben's (-$17.61) and Totals $82.39. |

**N4. Design: In dark mode the pinned technician name stays readable** (S6-R3, S10-R4; board dark-expand; picture d_expand.png)
D-97 attaches this picture but runs only in light mode. D-34 never scrolls.
Preconditions:
- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in dark mode.
- Have a technician "TP-N4 Ana" with Time Clock on, who has 30 counted work order lines finished this month (each clocked and marked Complete), enough to fill more than one screen.

| Step | Do | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The report opens on the Completed tab. |
| 3 | Click the chevron on the TP-N4 Ana row. | TP-N4 Ana's lines show. |
| 4 | Scroll down through TP-N4 Ana's lines. | TP-N4 Ana's row stays under the column headers on the dark background, with a blue chevron, the name in bold white and no figures. No line shows through it. |

**N5. A part fee on one line stays on that line** (S4-R15, S4-R17, S4-E9; PRD v29 only, no picture)
Not a design point: v29 now says "fees and discounts" and S4-15 (TMS 10006258) covers only the discount. Skip this one if the PRD check already proposes it.
Preconditions: as in S4-15, with "TP-N5" names, but a $20.00 part fee on "TP-N5 Line A"'s part instead of the $40.00 discount.

| Step | Do | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The report opens on the Completed tab. |
| 3 | Click the Invoiced tab. | The Invoiced tab shows. |
| 4 | Click the chevron on the TP-N5 Ana row. | "TP-N5 Line A" reads Parts Invoiced $320.00 and "TP-N5 Line B" reads $100.00. |

## 7. Tests that no longer make sense

None should be removed. S5-03 (TMS 10006274) makes no sense in its present form and is rewritten (3.2). D-97 (TMS 10006483) no longer contradicts the design, so it can stand as an ordinary design test. It overlaps D-16 (TMS 10006441), but D-16 checks the solid background and D-97 the missing figures, so keep both.

## 8. Design against PRD v29 and the PO answers

| # | Design | PRD v29 or PO answer | What to do |
|---|---|---|---|
| 1 | expand-shared captions: "he clocked 0.80 of the 0.92 hours, so he gets 0.87 estimated hours, $130.98 labor and $27.53 parts" and "0.12 clocked, so 0.13 hours, $18.97 labor and $3.99 parts … ($31.52)". The new pictures under them read $29.44 parts for the first technician and 0.11 clocked and $4.26 parts for the second, so $33.70 parts in all | S4-R19: "each work order's shares add back exactly to its total". The pictured shares of hours and money do add up | The captions are out of date. Tell the designer. No test quotes these figures |
| 2 | My Timesheets shows 1,668.56 with a comma. The report shows 20002.57 without one | S11-R10: "Every figure has two decimals". The report's columns: "2 decimals, no thousands separator". Nothing on commas for the card | Ask the PO whether the comma is intended. I recommend yes, because the design draws it both on the card and in the Totals row. N2 depends on it |
| 3 | "Not clocked" in the Expanded PDF has the same size and colour as the rest of the line | S8-R14: "The PDF reads like the screen". S10-R6: "shows in the muted text color, smaller than the row text" | Ask the PO if the PDF may differ. I recommend yes, because S8-R14 lists what must match and the tag is not in that list. D-26 follows the picture |
| 4 | The red "too large for PDF" message has a "Close" button | S8-N2 describes only the text, the colour and fading after 5 seconds | Not a conflict. D-28 gets the look. What "Close" does is not written anywhere, so I propose no test for clicking it |
| 5 | The PDF shows the company name and the location name above "Date Range:", and a footer | S8-R9 lists header lines from "Date Range:" on | Not a conflict in practice; D-25 already covers it. No action |

Settled and now the same in both: question 1 (icon), question 3 ("Work Order"), question 7 (bold Subtotal), question 8 (pinned row). Question 4 (filter panels): the PO's first answer (no "Clear selection" link) is replaced by the same evening's correction, which PRD v29 S5-R8 carries. At 1,600 px the pictures cut Parts Earned under Subtotal; the PO accepted that in question 2.

## 9. What I could not read or prove

- At 1,600 px the right edge of Parts Earned, and in some pictures Labor Earned, is hidden under Subtotal, so its last digit cannot be read.
- Column Selection is cut below Labor Earned in both pictures. Parts Earned and Subtotal in the D-18 list come from the PRD, not the picture.
- The exports are drawn as page 1 only (1 of 2 and 1 of 5). Later pages, the Totals row of the Expanded PDF and file names are not in the design.
- No picture shows two locations whose lines fall on different days, so N1 and S5-03 rest on the caption and the PRD.
- Pictures are still images. Hover, sorting and scrolling behaviour is taken from the captions and the PRD.
- The img folder also holds pictures of part A's boards, downloaded by the other check. I did not review those, except the Location panel (c_loc_menu.png): "Select all" at the top, a grey "2 selected" on the right and "Clear selection" at the bottom.
- The five unchanged boards were compared by file hash with the 14 Dec copy.
- I did not open the app. The faults in 3.3 come from reading the tests against the PRD and the pictures.
