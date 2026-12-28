# FM - Sales by Technician: full check of 28 Dec 2026, part E
Stories 8 (exports) and 11 (My Timesheets summary card), against PRD v43, tech plan v11, Chris Ward's answers and the design. Read only: nothing was changed in TMS, Jira, Confluence, the design or git.

## A. Reading coverage

| Source | Lines | Read |
|---|---|---|
| full-check-2026-12-28/BRIEF.md | 36 | all |
| tests-E.txt (58 tests, 3 of them not ours) | 1,975 | all |
| live-tests.txt | - | every title; about 45 other tests in full (the design tests for exports and My Timesheets, the staging and run-at-the-end ones, and the ones the findings compare with); searches over the rest |
| sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md (PRD v43) | 710 | all |
| sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt | 2,575 | lines 1 to 760 and 2539 to 2575. **Not read line by line: 761 to 2538**, the table that links each requirement to code and test files; its opening was read and it holds no behaviour |
| po-answers-2026-12-14, -25, -26, -27, -28 | - | all; 14 Dec is Chris Ward's answers 1 to 13 |
| PRD-VALIDATION-ANSWER-LEDGER.md, PATH-MAP.md, DESIGN-DIVERGENCE-REGISTER.json, TECH-PLAN-IMPACT-SHEET, source-check-2026-12-28 | - | read; PROJECT-STATE.md nearly all |
| authoring/tp_lib.py, NOT_TESTABLE list | - | read |
| Design: text of the My Timesheets and Exports boards | - | all (ts-before, ts-forgotten, ts-full-light, ts-full-dark, ts-phone, ts-tech-view, exports-menu, -pdf, -expanded, -csv, expand-forgotten) |
| Design: pictures | - | six opened (Expanded and Summary CSV, Completed Expanded and Summary PDF, forgotten row, running export). **Not opened as pictures:** the menu, the Invoiced Summary PDF, the PDF limit message and the four My Timesheets card pictures; their text was read and agrees with the tests |
| Product code (develop, 14 Dec, before this feature) | - | only for how My Timesheets opens (E-14, and see below) and for button names; never for an expected result |

Checks by script over our 55 tests: every title is 80 characters or fewer with no semicolon, and every step has one result. Recalculated by hand: every figure in the 58 tests. All sums are right; the wrong figures are a wrong format only (E-01).

**One suspicion dropped.** I first suspected that My Timesheets tests read the wrong dates because the page keeps the last Date Range. The code shows it opens on "Today" every time, so 10006397, 10006398, 10006400, 10006401, 10006403, 10006408, 10006413, 10006463 (D-36) and 10008089 (D-104) read the right day. Only the sentence in 10008396 is wrong (E-14).

## B. Findings

Order: wrong, not runnable as written, wording, partly covered, gaps, questions, not ours. New test keys are suggestions; the next free ones are S8-32 and S11-31. The full text of each new test is below the table.

| Id | Kind | Tests | Source sentence | What is wrong | Exact fix |
|---|---|---|---|---|---|
| E-01 | WRONG | 10008406 (S8-31) step 11; 10008169 (S5-50) step 16 | S8-R15: *The CSV holds plain numbers (no "$", "/hr" or thousands separators)* | Both tests expect a dollar sign inside a CSV: "Labor Earned $300.00" and "Labor Earned $100.00". A correct file would be marked Failed. | 10008406 step 11, old: "TP-S8-31 Ana reads Estimated Hrs 3.00 and Labor Earned $300.00: both lines." New: "TP-S8-31 Ana reads Estimated Hrs 3.00 and Labor Earned 300.00 (plain numbers, no $): both lines." 10008169 step 16, old: "The TP-S5-50 Ana row has Labor Earned $100.00." New: "The TP-S5-50 Ana row has Labor Earned 100.00." (10008169 is a Story 5 test, reported here because the step reads a CSV.) |
| E-02 | WRONG | 10006361 (S8-05) steps 8 and 11 | S8-R3: *An export carries the screen's tab, filters, sort and shown columns* | The sort part can never fail. Sorted by Subtotal, Ana ($250.00) comes before Ben ($100.00); in the default A to Z order Ana also comes first. A file that ignores the sort passes. | Swap the clocking in the preconditions: "TP-S8-5 Ben clocked into "TP-S8-5 Line 1" …" and "TP-S8-5 Ana clocked into "TP-S8-5 Line 2" …". Step 8, old: "The table sorts by Subtotal, TP-S8-5 Ana first." New: "The table sorts by Subtotal, TP-S8-5 Ben ($250.00) before TP-S8-5 Ana ($100.00)." Step 11, old: "TP-S8-5 Ana's row comes before TP-S8-5 Ben's, as on screen." New: "TP-S8-5 Ben's row comes before TP-S8-5 Ana's, as on screen." |
| E-03 | UNRUNNABLE | 10006370 (S8-14) step 5; 10006452 (D-27) step 5; 10006372 (S8-16) step 5; 10008406 (S8-31) step 11 | S8-R15: *Labor Delta keeps its sign (+1.50, -1.50, 0.00)*<br>S8-R17: *Exports trim spaces before and after each text value* | A tester opens a CSV in Excel or Google Sheets, and D-27 even says so. Those programs show +0.50 as 0.5, 1500.00 as 1500 and 0.00 as 0, and spaces after a name cannot be seen in a cell. A correct file looks wrong (S8-14, D-27, S8-31) and a wrong file looks right (S8-16). | Step, old: "Open the downloaded file." (D-27: "Open the downloaded file in a spreadsheet app.") New: "Open the downloaded file in a plain text editor (for example Notepad or TextEdit)." S8-16 result, new: "The customer reads TP-S8-16 Spaced Customer with no space between the name and the comma or quote mark on either side." D-27: "is an empty cell" becomes "is empty (two commas with nothing between them)". |
| E-04 | UNRUNNABLE | All Story 8 tests, step 2, plus 10006400 (S11-05) step 4 and D-24 to D-28, D-43, D-48, D-50 | S3-R1: *The tab last shown in this browser is selected; Completed the first time*<br>S7-R22: *The column choice, sort and tab are remembered in the browser.* | Step 2 expects the Completed tab, but no test makes sure of it. After S8-04, S8-29, S8-30, D-48 or S11-06 the browser opens on Invoiced, where the uninvoiced test work is missing. S8-05 leaves Labor Delta off and the Subtotal sort on, and S8-27 leaves Labor Delta off, which breaks S8-13, S8-14, S8-24 and S8-05 itself when run again. Some tests have a Column Selection line (S8-02, S8-27, D-25 to D-27, D-43, D-48, D-50); none has the tab or the sort. | Add to the preconditions of each, in place of the Column Selection line where there is one: "Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three." Other stories' tests start the same way; the same line fits there. |
| E-05 | UNRUNNABLE | 10006364 (S8-08) step 5 | S8-R12: *"All locations" means every location the user can access.* | The result needs "the Locations line naming this location". For a user with only one location, that location is also every location they can access, so "Locations: All locations" would be right by the letter (question E-43). The user's locations are not stated. | Precondition, old: "Sign in as a user whose role has 'Page Access → Reports', at the test location." New: "Sign in as a user whose role has 'Page Access → Reports', at the test location. This user can also open at least one other location." |
| E-06 | UNRUNNABLE | 10006411 (S11-16) step 6 | S11-N3: *With only one date picked on the calendar, nothing is applied* | "Click one day of last month in the calendar": the calendar opens on this month (S8-20 and S11-26 both need the arrow first), so the step cannot be done as written. | Add before it a step "With the arrow beside the month, show last month in the calendar." with the result "The calendar shows last month." Then "Click one day of last month." |
| E-07 | UNRUNNABLE | 10008084 (S11-21), 10008094 (S11-24) | S11-R5a: *A finished clock-in that reaches or passes midnight at the location has one row per day* | The result depends on the location's midnight, but the times are typed on the tester's computer. A tester in another time zone gets another split (S11-21: not 1.00). S11-26 and S11-28 already carry the missing line. | Add the precondition: "Set your computer's time zone to the location's time zone. Every day named below is the location's own date." S11-24 can also state the two rows: 16.00 and 10.00. |
| E-08 | UNRUNNABLE | 10006378 (S8-22, folder "Run at the end") | S8-N3: *A CSV over 50,000 rows is refused*<br>Section 8: *fades after 5 seconds* | The actions that make it work (Date chip, This year, every location) sit in the preconditions as "After step 2 …", so the numbered steps alone download a small file. The result also does not say that the message is a toast that fades. | Move them into steps after step 2: "Click the Date chip." / "Click "This year"." / "Click the Location chip." / "Click "Select all"." / "Press Escape to close the panel." with the results "The Date panel opens." / "The report shows this year." / "The Location panel opens." / "Every location is selected." / "The table shows all locations." Last result, new: "No file downloads. A red toast shows "This report is too large to export. Narrow the date range or filters, then try again." and fades after about 5 seconds." |
| E-09 | WORDING | 10008161 (S11-28) steps 2 and 3 | S11-R5a: *Any other clock-in, one still running included, is one row with its whole time.* | Step 3 is two actions with an "if" ("Click the running time in the top bar (again if it opens the work order first), then Clock Out."). Step 2 reads a row that started yesterday without saying which dates the page shows. | After step 2 add "Click the Date Range chip." and "Click "This month"." and move the row result there. Step 3 becomes "Click the running time in the top bar until the Clock Out window opens." and "Click Clock Out." |
| E-10 | WORDING | 10006413 (S11-18) | S11-E1b: *A clock running for less than 24 hours counts up to now.* | The line is marked Complete and then the technician clocks into it again. That is not needed for WO Hours and is an odd state to set up. | Remove "TP-S11-18 Line 1 is marked Complete today." |
| E-11 | WORDING | 10008406 (S8-31), 10008407 (S11-30) | S8-R3: *If the data changed after the report was loaded, the export has the newer rows and figures* | Both end with "AUTOMATION: Not available on Build to test Yet". Our own notes of 28 Dec say otherwise: CHANGE-LIST section 4 calls the S8-R3 test "runnable today", and PROJECT-STATE (16:40 UTC) says the QA site v26.52.3-86f0bef no longer has the on/off switch S11-30 waited for (10006205 was set to READY for it). | Set both to "AUTOMATION: READY" after one look at the QA site, as was done for 10006205. 10008396 (S11-29) stays as it is: it needs staging. |
| E-12 | WORDING | 10006363 (S8-07) step 5; 10006366 (S8-10) step 8 | S8-R7: *Unassigned is the first row in every export, then "Deleted technician"*<br>S8-R11: *listing the kept options ("No labor rate" first, then A to Z)* | The results read as the full list. On a shared test site other technicians and labor rates stand between them. | S8-07, new: "The first row is "Unassigned" and the second "Deleted technician", labelled as on screen. The other technicians follow A to Z, TP-S8-7 Ana among them." S8-10, new: "A "Labor Rates:" line lists "No labor rate" first and the other rates A to Z. It names TP-S8-10 Rate-A before TP-S8-10 Rate-B, and does not name TP-S8-10 Rate-C." |
| E-13 | WORDING | 10008085 (S11-22) steps 4 and 5; 10008095 (S11-25) step 4 | S11-R5a: *has one row per day, for the days inside the date range, each with that day’s hours* | Both speak of one row and one tag, but a clock-in of 24 hours or more, clocked out, always covers two days and so has two rows. S11-24 already says two rows. A tester may report the second row as a fault. | S11-22 step 4, new: "The "TP-S11-22 Line 1" clock-in is listed on two rows, one for each day, both with the "Forgotten" tag. The hours of both are struck through, with "Not counted" under them." Step 5: "Point at one of the "Forgotten" tags." S11-25 step 4, new: "The entry is listed on two rows, one for each day, with no "Forgotten" tag. The hours of the two rows add up to the new hours you noted. They are not struck through and there is no "Not counted"." |
| E-14 | WORDING | 10008396 (S11-29) precondition | no source sentence says this | It says of the My Timesheets date range "ShopView remembers it". No source says so, and the product code (develop, 14 Dec) says the opposite: the range lives only in the page address and the page opens on "Today" each time. The test still works; the sentence would mislead. | Old: "The Date Range of My Timesheets is "Today": open My Timesheets, pick "Today" and leave the page. ShopView remembers it." New: "My Timesheets opens on "Today" by itself. If it does not, stop and tell your QA lead." Better still: check once on staging and drop the line. |
| E-15 | PARTLY | 10006365 (S8-09) step 8 | S8-R3: *An export carries the screen's tab, filters, sort and shown columns* | Only the "Technicians:" line is read. A file that still holds Ana's row passes. | Add to step 8: "The file holds only the TP-S8-9 Ben row and Totals; there is no TP-S8-9 Ana row. Totals has the same figures as that row." |
| E-16 | PARTLY | 10006366 (S8-10) | S8-R3: *An export carries the screen's tab, filters, sort and shown columns* | No line uses the cleared rate (Rate-C), so nothing shows that the file leaves its work out. | Precondition: add "Have work order 2 for "TP-S8-10 Customer" with one approved line, "TP-S8-10 Line 2": Estimated time 1.00 hours, labor $90.00 and no parts, on labor rate TP-S8-10 Rate-C. TP-S8-10 Ana is assigned to it, nobody clocked it, and it is marked Complete today." Step 8, add: "TP-S8-10 Ana reads Labor Earned $100.00, not $190.00." |
| E-17 | PARTLY | 10006359 (S8-03) step 5 | S8-R2: *Summary holds technician rows and Totals. Expanded also holds every line under its technician.* | Totals in the Expanded file is never checked. | Add to step 5: "The last row is Totals, with the same figures as on screen." |
| E-18 | PARTLY | 10006402 (S11-07) step 2 | S11-R8: *the report's figure with Hours "Tech time"* | Only the label is checked, not the figure. For a Tech view user the card could show the 2.00 estimated hours under "Tech Time". | Add to step 2: "Completed Hours reads Tech Time 1.50 and Invoiced Hours reads Tech Time 0.00." |
| E-19 | PARTLY | 10006404 (S11-09) | S11-R11: *Changing the Date Range updates every figure on the card.* | Invoiced Hours is 0.00 before and after the change, and step 2 names no figures, so two of the figures never change in view. | Precondition: add "Work order 1 is invoiced today (status Invoiced)." Step 2, new: "My Timesheets opens. WO Hours reads 2.25. Completed Hours and Invoiced Hours each read Tech Time 1.50 and Estimated Time 2.00." |
| E-20 | PARTLY | 10006408 (S11-13) step 2 | S11-E2: *In Completed and Invoiced Hours, a line shared with other technicians counts only this user's share* | The share is checked under Completed Hours only. | Precondition: add "Work order 1 is invoiced today (status Invoiced)." Step 2, add: "Invoiced Estimated Time also reads 2.00." (3.00 × 2.00 ÷ 3.00 = 2.00.) |
| E-21 | PARTLY | 10006412 (S11-17) | S11-N4: *A user without the "Time Clock" toggle cannot open My Timesheets, as today.* | Only the missing menu entry is checked. "Cannot open" also covers a saved address. | Precondition: add "Have the address of My Timesheets ready, copied while signed in as a user with Time Clock on." Steps: add "Paste the copied address into the address bar." (the address is in the bar) and "Press Enter." with the result "My Timesheets does not open." |
| E-22 | PARTLY | 10006377 (S8-21) | S8-N2: *A PDF over 1,000 rows (technician plus line rows; Totals not counted) is refused* | It does not show that the limit counts the rows of that file. The Summary of the same year has few rows and must still download. | Add steps "Click the three dots at the top right of the report." / "Click "Download Summary (PDF)"." with the result "A PDF downloads: it has fewer than 1,000 rows." |
| E-23 | PARTLY | 10008085 (S11-22) | S4-E2: *A clock-in flagged as a forgotten clock-out counts in full*<br>S11-R6: *Completed Hours is the user's own hours on this report's Completed tab for the same dates* | The two halves of the card treat a forgotten clock-in differently: WO Hours leaves it out, Completed Hours follows the report. No test shows both at once. | Precondition: add ""TP-S11-22 Line 1" is marked Complete today, after the clock-out." Step 4, add: "Completed Hours reads Estimated Time 1.00: the finished line still counts." |
| E-24 | PARTLY | 10006397 (S11-02) step 2 | S11-R5: *shows the whole date range's WO Hours, Internal Hours and Total Hours (WO Hours plus Internal Hours)* | The only test with known internal time does not read the Totals row; S11-04 checks only that the sum fits. | Add to step 2: "The Totals row reads WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25." |
| E-25 | GAP | none | S8-R9: *"Lines: All lines" or "Lines: Clocked lines only"*<br>S8-R3: *An export carries the screen's tab, filters, sort and shown columns* | No live test downloads a file with Lines on "Clocked lines only", so neither the header value nor the filter in the file is checked. | New test S8-32: "An export of clocked lines only says so and leaves the other lines out" |
| E-26 | GAP | none | S8-R10: *a "Technicians:" line follows, listing the shown rows (Unassigned first, then Deleted technician, then A to Z)* | The only test of this line (S8-09, 10006365) leaves one technician on, so the order and the two special names are never checked. | New test S8-33: "The Technicians line starts with Unassigned, then Deleted technician" |
| E-27 | GAP | none | S8-R5: *Summary leaves out the line-only columns: Date, Work Order or Invoice, Customer, WO Line, Location and Billed Labor Rate.* | S8-02 (10006358) says the Summary has no Location or Billed Labor Rate column, but neither is on screen there, so the check passes even if the rule is broken. S8-11 has two locations but does not look at the columns. | New test S8-34: "The Summary leaves out Location and Billed Labor Rate shown on screen" |
| E-28 | GAP | none | S8-R4: *Export columns use the screen's order, headers and rules*<br>S6-R13: *Jobs is blank on a line; Billed Labor Rate is blank on a technician row.*<br>S8-R16: *In the CSV, a figure with no value is an empty cell.* | No export is made with the two hidden columns turned on. | New test S8-35: "In the Expanded CSV lines have no Jobs and technicians no labor rate" |
| E-29 | GAP | none | S8-R12: *The last header line is "Locations: All locations" or "Locations:" with the covered location names.* | Only one location (S8-08) and all locations (S8-11) are tested, never some of them. | New test S8-36: "The Locations line names the two locations picked out of three" |
| E-30 | GAP | none | S8-N1: *With no rows on screen, no file is made; a warning toast shows "Empty export"*<br>S5-N5: *Deselecting every technician, every labor rate or every location shows the empty state (S9-R1).* | S8-20 (10006376) only tests an empty date range. The tech plan says why this one is dangerous: "an empty list on the wire would mean "all"". A slip here gives a file with everybody in it. | New test S8-37: "With every technician cleared a download makes no file" |
| E-31 | GAP | none | S8-R15: *The CSV holds plain numbers (no "$", "/hr" or thousands separators)*<br>S8-R14: *The PDF reads like the screen*<br>S4-R18: *A work order whose parts net below $0.00 keeps the negative amount* | Negative money is tested on screen (S4-17, 10006260) but in no file. | New test S8-38: "Negative parts keep their minus amount in the PDF and the CSV" |
| E-32 | GAP | none | S8-R14: *the pinned column bold*<br>S7-R7: *The last shown labor, parts or Subtotal column (Subtotal when shown) is pinned at the right and bold in the header, every row and Totals.* | Every PDF test has Subtotal as the pinned column. Low risk. | New test S8-39: "With Subtotal hidden the PDF shows Parts Earned in bold" |
| E-33 | GAP | none | Story 8, Error handling: *If an export fails for any other reason, a toast shows the reports' shared wording "This report is too large to export. Narrow the date range or filters, then try again." and fades after 5 seconds.* | tp_lib marks this EH-S8 NOT_TESTABLE ("a tester cannot make the server fail by hand"). The sentence says "for any other reason", not "on the server": a lost connection is one, and S11-29 (10008396) and the Story 6 tests already use the same internet-off trick. Try it once on the QA site before writing it. | New test S8-40: "A download that fails shows a message that fades" |
| E-34 | GAP | none | Tech plan v11, security: *CSV text cells are protected against spreadsheet formulas.* | The PRD is silent and the tech plan promises it; no test opens a CSV with such a name. | New test S8-41: "A customer name that looks like a formula shows as text in the CSV" |
| E-35 | GAP | none | S8-R3: *An export carries the screen's tab, filters, sort and shown columns, and the same figures for the same data.*<br>Tech plan v11, decisions: *Exports run only from a settled screen and only under the location the report was read at.* | S9-R7 keeps the old rows on screen while the new tab loads. No test downloads in that moment, when a file could carry one tab's header and the other's figures. | New test S8-42: "A download right after a tab change has the new tab's figures" |
| E-36 | GAP | none | S11-R3: *the user's own time clocked on work orders in the date range at the signed-in location*<br>S11-R6: *with only the signed-in location selected*<br>S11-R13: *the card never shows a figure from a previous date range, location or role* | S11-19 (10006414) only checks that a switch goes to Work Orders. No test has work at a second location, so a card that adds up both locations passes everything. | New test S11-31: "The summary card leaves out work at another location" |
| E-37 | GAP | none | S11-R3: *the user's own time clocked on work orders in the date range*<br>S3-R4: *Completed counts a line marked Complete on its completion date, invoiced or not.*<br>S3-R3: *dated by the invoice date* | In every live My Timesheets test the clocking, the Complete mark and the invoice are on the same day, so a card that uses the wrong date passes. | New test S11-32: "The card counts clocked, completed and invoiced work each on its own day" |
| E-38 | GAP | none | S11-R6: *Lines "All lines"*<br>S4-R2: *A line nobody clocked goes to the technicians assigned to it, split evenly*<br>S11-E2: *a line shared with other technicians counts only this user's share* | Only 10008172, which is not ours and has no steps, touches this. | New test S11-33: "The card counts lines assigned to the technician that nobody clocked" |
| E-39 | GAP | none | S11-R5: *Only hours inside the date range count.*<br>S11-E1b: *A clock running for less than 24 hours counts up to now.*<br>S11-R4: *WO Hours always equals the WO Hours figure in the table's Totals row.* | S11-28 (10008161) has the running clock over midnight but checks only the row, never the card or the Totals. S11-18 stays inside one day. | New test S11-34: "A clock running since yesterday counts only today's hours for Today" |
| E-40 | GAP | none | S11-R5a: *A finished clock-in that reaches or passes midnight at the location has one row per day* | No My Timesheets test uses a computer set to another time zone, though technicians and testers often have one. | New test S11-35: "The day changes at the location's midnight, not the computer's" |
| E-41 | GAP | none | Section 4, decision: *My Timesheets Totals count what Timesheet Activities counts.*<br>Section 4, rationale: *both pages then give the same hours* | The PO's own reason for the change is that the two pages agree; no test puts them side by side. | New test S11-36: "My Timesheets and Timesheet Activities give the same totals" |
| E-42 | GAP | none | S11-R13: *the card never shows a figure from a previous date range, location or role*<br>S11-R15: *A user only ever sees their own figures.* | Shop computers are shared. The app keeps report answers for 30 seconds, and no test signs in a second person in the same browser. | New test S11-37: "The next user on the same computer sees only their own figures" |
| E-43 | QUESTION | 10006364 (S8-08) | S8-R12: *The last header line is "Locations: All locations" or "Locations:" with the covered location names. "All locations" means every location the user can access.* | FM - Sales by Technician: what does the last header line say for a user who has only one location? By the letter it is "Locations: All locations"; the design's PDF names the location. This decides the file of every single-location shop, and no test covers it. | Ask Chris Ward. Recommended: name the location ("Locations: Main Street"), because a reader of the file then knows which shop it is, and it matches the design. Then one new test with a one-location user. |
| E-44 | QUESTION | 10008084 (S11-21) | S11-R5a: *A finished clock-in that reaches or passes midnight at the location has one row per day* | FM - Sales by Technician: a clock-out at exactly 12:00 AM "reaches" midnight. Is there a second row of 0.00 for the next day? Low. | Ask only if a question goes to Chris Ward anyway. Recommended: no second row, because nobody worked that day. |
| E-45 | NOT OURS | 10008171, 10008172, 10008173 | - | Made by another person, not ours: report only. None has steps or results per step, so a tester cannot run them by hand; they describe the automated check. Their "TechnicianProduction feature flag on" precondition is out of date (Chris Ward, question 27, 28 Dec: there is no switch). The title of 10008173 has 84 characters. The arithmetic in all three is right. | Tell the owner. No change by us. |

### New tests in full

All end with "AUTOMATION: READY" once a tester has seen the steps work on the QA site; none has been tried on a build. S8-40 (E-33) needs one trial first.

#### E-25 · S8-32 · An export of clocked lines only says so and leaves the other lines out

Refs: SV-13761, S8-R3, S8-R9

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have technicians "TP-S8-32 Ana", "TP-S8-32 Ben": active staff members at this location with Time Clock on.
- Have a customer named "TP-S8-32 Customer".
- Have work order 1 for "TP-S8-32 Customer" at this location with one approved line, "TP-S8-32 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- TP-S8-32 Ana clocked into "TP-S8-32 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S8-32 Line 1" is marked Complete today.
- Have work order 2 for "TP-S8-32 Customer" at this location with one approved line, "TP-S8-32 Line 2": Estimated time 2.00 hours, labor $200.00 and no parts.
- "TP-S8-32 Line 2" is assigned to TP-S8-32 Ben and nobody clocked it.
- "TP-S8-32 Line 2" is marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the Lines chip. | The Lines panel opens. |
| 4 | Click "Clocked lines only". | TP-S8-32 Ana's row shows. There is no TP-S8-32 Ben row. |
| 5 | Click the three dots at the top right of the report. | The menu opens. |
| 6 | Click "Download Expanded View (CSV)". | A CSV downloads. |
| 7 | Open the downloaded file in a plain text editor (for example Notepad or TextEdit). | The header has the line "Lines: Clocked lines only". "TP-S8-32 Line 1" is in the file; "TP-S8-32 Line 2" and TP-S8-32 Ben are not. |

#### E-26 · S8-33 · The Technicians line starts with Unassigned, then Deleted technician

Refs: SV-13761, S8-R10

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Use a location where no other line was marked Complete this month, so only the rows below show.
- Have technicians "TP-S8-33 Ana", "TP-S8-33 Ben", "TP-S8-33 Cal", "TP-S8-33 Dan": active staff members at this location with Time Clock on.
- Have a customer named "TP-S8-33 Customer".
- Have work order 1 for "TP-S8-33 Customer" at this location with one approved line, "TP-S8-33 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-33 Line 1" is assigned to TP-S8-33 Ben and nobody clocked it.
- Have work order 2 for "TP-S8-33 Customer" at this location with one approved line, "TP-S8-33 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-33 Line 2" is assigned to TP-S8-33 Ana and nobody clocked it.
- Have work order 3 for "TP-S8-33 Customer" at this location with one approved line, "TP-S8-33 Line 3": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-33 Line 3" is assigned to TP-S8-33 Cal and nobody clocked it.
- Have work order 4 for "TP-S8-33 Customer" at this location with one approved line, "TP-S8-33 Line 4": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-33 Line 4" is assigned to nobody and nobody clocked it.
- Have work order 5 for "TP-S8-33 Customer" at this location with one approved line, "TP-S8-33 Line 5": Estimated time 1.00 hours, labor $100.00 and no parts.
- Only TP-S8-33 Dan is assigned to "TP-S8-33 Line 5", and nobody clocks into it.
- All five lines are marked Complete today.
- After that, the staff record of TP-S8-33 Dan was deleted (Settings → Staff, Delete).

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the Technician chip. | The Technician panel opens with every technician selected. |
| 4 | Clear TP-S8-33 Cal. | TP-S8-33 Cal is not selected. |
| 5 | Press Escape to close the panel. | The panel closes. |
| 6 | Click the three dots at the top right of the report. | The menu opens. |
| 7 | Click "Download Summary (CSV)". | A CSV downloads. |
| 8 | Open the downloaded file in a plain text editor (for example Notepad or TextEdit). | The "Technicians:" line lists, in this order: Unassigned, Deleted technician, TP-S8-33 Ana, TP-S8-33 Ben. TP-S8-33 Cal is not named and has no row. |

#### E-27 · S8-34 · The Summary leaves out Location and Billed Labor Rate shown on screen

Refs: SV-13761, S8-R5, S8-R6

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at two locations, TP-S8-34 Location-A and TP-S8-34 Location-B.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have a technician "TP-S8-34 Ana": active staff member at both locations with Time Clock on.
- Have a customer named "TP-S8-34 Customer".
- Have work order 1 for "TP-S8-34 Customer" at TP-S8-34 Location-A with one approved line, "TP-S8-34 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- TP-S8-34 Ana clocked into "TP-S8-34 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S8-34 Line 1" is marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click Column Selection. | The Column Selection list opens. |
| 4 | Turn on Jobs. | The Jobs column shows. |
| 5 | Turn on Billed Labor Rate. | The Billed Labor Rate column shows. |
| 6 | Press Escape to close the panel. | The list closes. |
| 7 | Click the Location chip. | The Location panel opens. |
| 8 | Click "Select all". | Both locations are selected. |
| 9 | Press Escape to close the panel. | The panel closes. The Location column shows. |
| 10 | Click the three dots at the top right of the report. | The menu opens. |
| 11 | Click "Download Summary (CSV)". | A CSV downloads. |
| 12 | Open the downloaded file in a plain text editor (for example Notepad or TextEdit). | The column headers read, in this order: Technician, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned, Parts Earned, Subtotal. There is no Location and no Billed Labor Rate. |

#### E-28 · S8-35 · In the Expanded CSV lines have no Jobs and technicians no labor rate

Refs: SV-13761, S8-R4, S8-R16, S6-R13

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have a technician "TP-S8-35 Ana": active staff member at this location with Time Clock on.
- Have a customer named "TP-S8-35 Customer".
- Have a labor rate named "TP-S8-35 Rate" at $100.00 per hour at this location.
- Have work order 1 for "TP-S8-35 Customer" at this location with one approved line, "TP-S8-35 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts, on labor rate TP-S8-35 Rate.
- TP-S8-35 Ana clocked into "TP-S8-35 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S8-35 Line 1" is marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click Column Selection. | The Column Selection list opens. |
| 4 | Turn on Jobs. | The Jobs column shows. |
| 5 | Turn on Billed Labor Rate. | The Billed Labor Rate column shows. |
| 6 | Press Escape to close the panel. | The list closes. |
| 7 | Click the three dots at the top right of the report. | The menu opens. |
| 8 | Click "Download Expanded View (CSV)". | A CSV downloads. |
| 9 | Open the downloaded file. | The TP-S8-35 Ana technician row has 1 under Jobs and an empty cell under Billed Labor Rate. The "TP-S8-35 Line 1" row has an empty cell under Jobs and 100 under Billed Labor Rate, with no "$" and no "/hr". |

#### E-29 · S8-36 · The Locations line names the two locations picked out of three

Refs: SV-13761, S8-R12

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at three locations, TP-S8-36 Location-A, TP-S8-36 Location-B and TP-S8-36 Location-C.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have a technician "TP-S8-36 Ana": active staff member at the three locations with Time Clock on.
- Have a customer named "TP-S8-36 Customer".
- Have work order 1 for "TP-S8-36 Customer" at TP-S8-36 Location-A with one approved line, "TP-S8-36 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-36 Line 1" is assigned to TP-S8-36 Ana and nobody clocked it.
- "TP-S8-36 Line 1" is marked Complete today.
- Have work order 2 for "TP-S8-36 Customer" at TP-S8-36 Location-B with one approved line, "TP-S8-36 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-36 Line 2" is assigned to TP-S8-36 Ana and nobody clocked it.
- "TP-S8-36 Line 2" is marked Complete today.
- Have work order 3 for "TP-S8-36 Customer" at TP-S8-36 Location-C with one approved line, "TP-S8-36 Line 3": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-36 Line 3" is assigned to TP-S8-36 Ana and nobody clocked it.
- "TP-S8-36 Line 3" is marked Complete today.
- Switch to TP-S8-36 Location-A.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the Location chip. | The Location panel opens. Only TP-S8-36 Location-A is selected. |
| 4 | Tick TP-S8-36 Location-B. | TP-S8-36 Location-A and TP-S8-36 Location-B are selected. |
| 5 | Press Escape to close the panel. | The panel closes. |
| 6 | Click the three dots at the top right of the report. | The menu opens. |
| 7 | Click "Download Expanded View (CSV)". | A CSV downloads. |
| 8 | Open the downloaded file in a plain text editor (for example Notepad or TextEdit). | The last header line starts with "Locations:" and names TP-S8-36 Location-A and TP-S8-36 Location-B only, not "All locations". "TP-S8-36 Line 1" and "TP-S8-36 Line 2" are in the file, "TP-S8-36 Line 3" is not. |

#### E-30 · S8-37 · With every technician cleared a download makes no file

Refs: SV-13761, S8-N1, S5-N5

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have a technician "TP-S8-37 Ana": active staff member at this location with Time Clock on.
- Have a customer named "TP-S8-37 Customer".
- Have work order 1 for "TP-S8-37 Customer" at this location with one approved line, "TP-S8-37 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S8-37 Line 1" is assigned to TP-S8-37 Ana and nobody clocked it.
- "TP-S8-37 Line 1" is marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. TP-S8-37 Ana has a row. |
| 3 | Click the Technician chip. | The Technician panel opens. |
| 4 | Click "Select all" to untick every technician. | No technician is selected. |
| 5 | Press Escape to close the panel. | The table shows "No record matches these filters". |
| 6 | Click the three dots at the top right of the report. | The menu opens. |
| 7 | Click "Download Summary (CSV)". | No file downloads. A warning toast shows "Empty export" with "Export didn't yield any results". |
| 8 | Click the three dots at the top right of the report. | The menu opens. |
| 9 | Click "Download Expanded View (PDF)". | No file downloads. The same warning toast shows. |

#### E-31 · S8-38 · Negative parts keep their minus amount in the PDF and the CSV

Refs: SV-13761, S8-R14, S8-R15, S4-R18

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have technicians "TP-S8-38 Ana", "TP-S8-38 Ben": active staff members at this location with Time Clock on.
- Have a customer named "TP-S8-38 Customer".
- Have work order 1 for "TP-S8-38 Customer" at this location with a first approved line, "TP-S8-38 Line 1": Estimated time 1.00 hours, no labor, and one $100.00 part with a $117.61 discount on it (the part's three-dot menu → Add Part Fee / Discount), so its parts net -$17.61 (100.00 - 117.61).
- Work order 1 also has a second approved line, "TP-S8-38 Line 2", assigned to TP-S8-38 Ben: Estimated time 1.00 hours, labor $100.00 and no parts. Nobody clocks into it.
- TP-S8-38 Ana clocked into "TP-S8-38 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- Both lines are marked Complete today.
- Work order 1 is invoiced today (status Invoiced).

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the Invoiced tab. | The Invoiced tab shows. TP-S8-38 Ana's Parts Invoiced reads (-$17.61). |
| 4 | Click the three dots at the top right of the report. | The menu opens. |
| 5 | Click "Download Summary (CSV)". | A CSV downloads. |
| 6 | Open the downloaded file in a plain text editor (for example Notepad or TextEdit). | On the TP-S8-38 Ana row Parts Invoiced and Subtotal both read -17.61, with no "$" and no brackets. |
| 7 | Go back to the report. | The report shows. |
| 8 | Click the three dots at the top right of the report. | The menu opens. |
| 9 | Click "Download Summary (PDF)". | A PDF downloads. |
| 10 | Open the PDF. | TP-S8-38 Ana's Parts Invoiced and Subtotal read (-$17.61), as on screen. |

#### E-32 · S8-39 · With Subtotal hidden the PDF shows Parts Earned in bold

Refs: SV-13761, S8-R14, S7-R7

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have a technician "TP-S8-39 Ana": active staff member at this location with Time Clock on.
- Have a customer named "TP-S8-39 Customer".
- Have work order 1 for "TP-S8-39 Customer" at this location with one approved line, "TP-S8-39 Line 1": Estimated time 1.00 hours, labor $100.00 and parts $50.00.
- TP-S8-39 Ana clocked into "TP-S8-39 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S8-39 Line 1" is marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click Column Selection. | The Column Selection list opens. |
| 4 | Turn off Subtotal. | Subtotal disappears. Parts Earned is the last column, in bold. |
| 5 | Press Escape to close the panel. | The list closes. |
| 6 | Click the three dots at the top right of the report. | The menu opens. |
| 7 | Click "Download Expanded View (PDF)". | A PDF downloads. |
| 8 | Open the downloaded file. | There is no Subtotal column. On the "TP-S8-39 Line 1" row Parts Earned $50.00 is bold and Labor Earned $100.00 is not. The Parts Earned header and its Totals figure are bold. |
| 9 | Go back to the report. | The report shows. |
| 10 | Click Column Selection. | The Column Selection list opens. |
| 11 | Turn on Subtotal. | Subtotal is back. |

#### E-33 · S8-40 · A download that fails shows a message that fades

Refs: SV-13761, Story 8 error handling

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Use a location and year with several thousand lines, so the download takes several seconds.
- Be ready to turn off your computer's internet connection quickly (for example the Wi-Fi switch).

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the Date chip. | The Date panel opens. |
| 4 | Click "Last year". | The table shows last year. |
| 5 | Click the three dots at the top right of the report. | The menu opens. |
| 6 | Click "Download Expanded View (CSV)". | The menu item shows a spinner. |
| 7 | Turn off your internet connection while the spinner still shows. | No file downloads. A toast shows "This report is too large to export. Narrow the date range or filters, then try again." and fades after about 5 seconds. |
| 8 | Turn the internet connection on again. | The connection is back. |
| 9 | Click the three dots at the top right of the report. | The menu opens. |
| 10 | Click "Download Expanded View (CSV)". | The item can be clicked again and a CSV downloads. |

#### E-34 · S8-41 · A customer name that looks like a formula shows as text in the CSV

Refs: SV-13761, tech plan v11 section 9

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Have a technician "TP-S8-41 Ana": active staff member at this location with Time Clock on.
- Have a customer named "=1+1 TP-S8-41".
- Have a customer named "=2+3".
- Have work order 1 for "=2+3" at this location with one approved line, "TP-S8-41 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- Have work order 2 for "=1+1 TP-S8-41" at this location with one approved line, "TP-S8-41 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts.
- Both lines are assigned to TP-S8-41 Ana, nobody clocked them, and both are marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the three dots at the top right of the report. | The menu opens. |
| 4 | Click "Download Expanded View (CSV)". | A CSV downloads. |
| 5 | Open the downloaded file in a spreadsheet app. | The Customer cell of "TP-S8-41 Line 1" shows the text =2+3 (an added ' in front is fine), not 5. The Customer cell of "TP-S8-41 Line 2" shows the name as text, not an error. |

#### E-35 · S8-42 · A download right after a tab change has the new tab's figures

Refs: SV-13761, S8-R3

**Preconditions**

- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left in this browser on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on). The browser remembers all three.
- Use a location with about a year of work, so a tab change takes a moment to load.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click Reports in the top menu. | The Reports menu opens. |
| 2 | Click Technician Production in the Performance group. | The "Technician Production" report opens on the Completed tab. |
| 3 | Click the Date chip. | The Date panel opens. |
| 4 | Click "Last year". | The table shows last year. Note the Subtotal in Totals. |
| 5 | Click the Invoiced tab. | The Invoiced tab is selected. The old rows may still show. |
| 6 | Click the three dots at the top right of the report at once, before the new rows show. | The menu opens, or it cannot be opened yet. If it cannot, keep clicking until it opens. |
| 7 | Click "Download Summary (CSV)". | A CSV downloads. |
| 8 | Wait until the Invoiced figures show. | The Totals row shows the Invoiced figures. Note the Subtotal. |
| 9 | Open the downloaded file. | The header reads "Tab: Invoiced", and Subtotal on the Totals row is the figure you noted for Invoiced, not the one for Completed. |

#### E-36 · S11-31 · The summary card leaves out work at another location

Refs: SV-14146, S11-R3, S11-R6, S11-R7

**Preconditions**

- Sign in as "TP-S11-31 Ana", a technician at two locations, TP-S11-31 Location-A and TP-S11-31 Location-B, whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Have a customer named "TP-S11-31 Customer".
- Have work order 1 for "TP-S11-31 Customer" at TP-S11-31 Location-A with one approved line, "TP-S11-31 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.
- Have work order 2 for "TP-S11-31 Customer" at TP-S11-31 Location-B with one approved line, "TP-S11-31 Line 2": Estimated time 4.00 hours, labor $400.00 and no parts.
- TP-S11-31 Ana clocked into "TP-S11-31 Line 1" for exactly 1.00 hour and into "TP-S11-31 Line 2" for exactly 3.00 hours today (Reports → Timesheet Activities → New, at each location, no two records overlapping).
- Both lines are marked Complete and both work orders are invoiced today.
- Switch to TP-S11-31 Location-A.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "This month". | WO Hours reads 1.00. Estimated Time reads 2.00 under Completed Hours and under Invoiced Hours. |
| 5 | Switch to TP-S11-31 Location-B (your name at the top right → the button under "Change Location:" → the location's name). | Work Orders opens at TP-S11-31 Location-B. |
| 6 | Click your name at the top right. | The profile menu opens. |
| 7 | Click My Timesheets. | My Timesheets opens. The figures of the first location do not show. |
| 8 | Click the Date Range chip. | The Date Range panel opens. |
| 9 | Click "This month". | WO Hours reads 3.00. Estimated Time reads 4.00 under Completed Hours and under Invoiced Hours. |

#### E-37 · S11-32 · The card counts clocked, completed and invoiced work each on its own day

Refs: SV-14146, S11-R3, S11-R6, S11-R7

**Preconditions**

- Sign in as "TP-S11-32 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Set your computer's time zone to the location's time zone.
- Prepare this case over two days and run it on the second.
- Have a customer named "TP-S11-32 Customer".
- Have work order 1 for "TP-S11-32 Customer" at this location with one approved line, "TP-S11-32 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.
- TP-S11-32 Ana clocked into "TP-S11-32 Line 1" for exactly 2.25 hours yesterday (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S11-32 Line 1" is marked Complete today.
- Have work order 2 for "TP-S11-32 Customer" at this location with one approved line, "TP-S11-32 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts.
- "TP-S11-32 Line 2" is assigned to TP-S11-32 Ana and nobody clocked it.
- "TP-S11-32 Line 2" is marked Complete yesterday.
- Work order 2 is invoiced today. Work order 1 is not invoiced.
- TP-S11-32 Ana has no other work yesterday or today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "Today". | WO Hours reads 0.00. Completed Hours: Estimated Time 2.00 (line 1). Invoiced Hours: Estimated Time 1.00 (line 2). |
| 5 | Click the Date Range chip. | The Date Range panel opens. |
| 6 | Click "Yesterday". | WO Hours reads 2.25. Completed Hours: Estimated Time 1.00 (line 2). Invoiced Hours: Estimated Time 0.00. |

#### E-38 · S11-33 · The card counts lines assigned to the technician that nobody clocked

Refs: SV-14146, S11-R6, S11-E2

**Preconditions**

- Sign in as "TP-S11-33 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Have a technician "TP-S11-33 Ben": active staff member at this location with Time Clock on.
- Have a customer named "TP-S11-33 Customer".
- Have work order 1 for "TP-S11-33 Customer" at this location with one approved line, "TP-S11-33 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.
- "TP-S11-33 Line 1" is assigned to TP-S11-33 Ana and nobody clocked it.
- "TP-S11-33 Line 1" is marked Complete today.
- Have work order 2 for "TP-S11-33 Customer" at this location with one approved line, "TP-S11-33 Line 2": Estimated time 3.00 hours, labor $300.00 and no parts.
- "TP-S11-33 Line 2" is assigned to TP-S11-33 Ana and TP-S11-33 Ben and nobody clocked it.
- "TP-S11-33 Line 2" is marked Complete today.
- Work order 2 is invoiced today. Work order 1 is not.
- TP-S11-33 Ana has no other work today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "Today". | WO Hours reads 0.00. Completed Hours: Estimated Time 3.50 (2.00 + half of 3.00). Invoiced Hours: Estimated Time 1.50 (half of 3.00). |

#### E-39 · S11-34 · A clock running since yesterday counts only today's hours for Today

Refs: SV-14146, S11-R5, S11-E1b

**Preconditions**

- Sign in as "TP-S11-34 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Set your computer's time zone to the location's time zone.
- Have a customer named "TP-S11-34 Customer".
- Have work order 1 for "TP-S11-34 Customer" at this location with one approved line, "TP-S11-34 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts.
- TP-S11-34 Ana clocked into "TP-S11-34 Line 1" yesterday evening at 6:00 PM with Clock In in the top bar and has not clocked out. Run the test the next morning, less than 24 hours after that.
- TP-S11-34 Ana has no other clock record yesterday or today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "Today". | WO Hours on the card is the time since midnight, for example about 9.00 at 9:00 AM, not 15.00. WO Hours and Total Hours in the Totals row read the same. |
| 5 | Click the Date Range chip. | The Date Range panel opens. |
| 6 | Click "Yesterday". | WO Hours on the card and in the Totals row read about 6.00 (6:00 PM to midnight). |

#### E-40 · S11-35 · The day changes at the location's midnight, not the computer's

Refs: SV-14146, S11-R5a, S11-R5

**Preconditions**

- Sign in as "TP-S11-35 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Have a customer named "TP-S11-35 Customer".
- Have work order 1 for "TP-S11-35 Customer" at this location with one approved line, "TP-S11-35 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- With the computer on the location's time zone, TP-S11-35 Ana got one clock record on "TP-S11-35 Line 1" from 11:00 PM yesterday to 1:00 AM today, 2.00 hours (Reports → Timesheet Activities → New).
- TP-S11-35 Ana has no other clock record yesterday or today.
- After that, set the computer to a time zone about 5 hours ahead of the location's, and restart the browser. Run the test at a time when both have the same date.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "Today". | WO Hours on the card and in the Totals row read 1.00: only the hour after midnight at the location. They do not read 2.00. |
| 5 | Click the Date Range chip. | The Date Range panel opens. |
| 6 | Click "Yesterday". | WO Hours on the card and in the Totals row read 1.00. |

#### E-41 · S11-36 · My Timesheets and Timesheet Activities give the same totals

Refs: SV-14146, S11-R5, S11-E1

**Preconditions**

- Sign in as "TP-S11-36 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Page Access → Reports' and 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Set your computer's time zone to the location's time zone.
- Prepare this case over two days of the same month.
- Have a customer named "TP-S11-36 Customer".
- Have work order 1 for "TP-S11-36 Customer" at this location with one approved line, "TP-S11-36 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- Have work order 2 for "TP-S11-36 Customer" at this location with one approved line, "TP-S11-36 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts.
- TP-S11-36 Ana clocked into "TP-S11-36 Line 1" for exactly 2.25 hours yesterday (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- After that, TP-S11-36 Ana clocked into "TP-S11-36 Line 2" yesterday with Clock In in the top bar, and clocked out today with Clock Out in the top bar, at least 24 hours after clocking in, so it carries the "Forgotten" tag.
- TP-S11-36 Ana also has 1.00 hour of internal time today, not overlapping (Clock In on an internal activity, or New with an internal activity).
- TP-S11-36 Ana has no other clocked work this month.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | My Timesheets opens. |
| 3 | Click the Date Range chip. | The Date Range panel opens. |
| 4 | Click "This month". | Totals reads WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25. The card reads WO Hours 2.25. |
| 5 | Click Reports in the top menu. | The Reports menu opens. |
| 6 | Click Timesheet Activities. | Timesheet Activities opens. |
| 7 | Click the Date Range chip. | The Date Range panel opens. |
| 8 | Click "This month". | The table shows this month. |
| 9 | Click the "Filter by Staff" chip. | The staff list opens. |
| 10 | Pick TP-S11-36 Ana only. | Only TP-S11-36 Ana's records are listed. |
| 11 | Press Escape to close the panel. | Totals reads WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25, the same as on My Timesheets. |

#### E-42 · S11-37 · The next user on the same computer sees only their own figures

Refs: SV-14146, S11-R13, S11-R15

**Preconditions**

- Sign in as "TP-S11-37 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Have a second technician "TP-S11-37 Ben" at this location, whose staff record has Time Clock on, whose role has 'Work orders → View mode → Tech view'. Have that sign-in ready.
- Have a customer named "TP-S11-37 Customer".
- Have work order 1 for "TP-S11-37 Customer" at this location with one approved line, "TP-S11-37 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts, Tech time 1.50 hours.
- TP-S11-37 Ana clocked into "TP-S11-37 Line 1" for exactly 2.25 hours today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S11-37 Line 1" is marked Complete today.
- Have work order 2 for "TP-S11-37 Customer" at this location with one approved line, "TP-S11-37 Line 2": Estimated time 1.00 hours, labor $100.00 and no parts, Tech time 0.75 hours.
- TP-S11-37 Ben clocked into "TP-S11-37 Line 2" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S11-37 Line 2" is marked Complete today.

**Steps and results**

| Step | Action | Result |
|---|---|---|
| 1 | Click your name at the top right. | The profile menu opens. |
| 2 | Click My Timesheets. | WO Hours reads 2.25. Completed Hours reads Tech Time 1.50 and Estimated Time 2.00. |
| 3 | Click your name at the top right. | The profile menu opens. |
| 4 | Click Logout. | The sign-in page shows. |
| 5 | Sign in as TP-S11-37 Ben in the same browser, within 30 seconds. | ShopView opens for TP-S11-37 Ben. |
| 6 | Click your name at the top right. | The profile menu opens. |
| 7 | Click My Timesheets. | The title names TP-S11-37 Ben. WO Hours reads 1.00. Completed Hours has one row, Tech Time 0.75. The figures 2.25, 1.50 and 2.00 and an "Estimated Time" row never show, not even for a moment. |

## C. Coverage

| Code | Statement | Verdict | Where |
|---|---|---|---|
| S8-R1 | four entries, order and names | COVERED | 10006357 step 3; look: 10006449 (D-24) |
| S8-R2 | Summary holds technician rows and Totals | COVERED | 10006358 step 5; 10008082 step 5 |
| S8-R2 | Expanded holds every line | COVERED | 10006359 step 5 |
| S8-R2 | Expanded holds Totals | PARTLY | E-17 |
| S8-R3 | tab | COVERED | 10006360; 10006454 (D-48) |
| S8-R3 | Technician filter | PARTLY | header only, 10006365 (E-15) |
| S8-R3 | Labor Rate filter | PARTLY | 10008169 step 16 covers the file's figure once E-01 is fixed; 10006366 the header (E-16) |
| S8-R3 | Lines filter | GAP | E-25 |
| S8-R3 | sort | PARTLY | 10006361 cannot fail (E-02) |
| S8-R3 | shown columns | COVERED | 10006361 step 11 |
| S8-R3 | same figures for the same data | COVERED | 10006358, 10006359 step 5; right after a tab change: GAP, E-35 |
| S8-R3 | newer data in the file, screen after a fresh load | COVERED | 10008406 steps 11 and 12 (E-01) |
| S8-R4 | order, headers, "Work Order" with prefix on Completed | COVERED | 10006359 step 5; 10006361 step 11; 10008103, 10008104 (no Shop Id) |
| S8-R4 | "Invoice" with prefix on Invoiced | COVERED | 10006360 step 6 |
| S8-R4 | Jobs and Billed Labor Rate when turned on | GAP | E-28 |
| S8-R4a | name on every line row, Unassigned and Deleted technician included | COVERED | 10008080; 10006379 |
| S8-R4a | Clock Status after Technician: Not clocked, Forgotten, empty | COVERED | 10008080; 10008093; 10006475 (D-50) |
| S8-R5 | no Date, Work Order, Customer, WO Line | COVERED | 10006358 step 5 |
| S8-R5 | no Location, no Billed Labor Rate | GAP | the check exists but the columns are not on screen (E-27) |
| S8-R6 | Location with several locations, not with one | COVERED | 10006362 steps 5 and 11 |
| S8-R7 | Unassigned first, then Deleted technician, same labels | COVERED | 10006363 (PDF, wording E-12); 10006379 (CSV) |
| S8-R8 | PDF title | COVERED | 10006358 step 5 |
| S8-R9 | date range, tab, hours, "All lines", in order | COVERED | 10006364 step 5; Invoiced: 10006454; Tech time: 10006361 |
| S8-R9 | "Lines: Clocked lines only" | GAP | E-25 |
| S8-R10 | line appears when narrowed, after Lines | COVERED | 10006365 step 8 |
| S8-R10 | order: Unassigned, Deleted technician, A to Z | GAP | E-26 |
| S8-R11 | "No labor rate" first, then A to Z | COVERED | 10006366 step 8 (wording E-12) |
| S8-R12 | "All locations" is every location the user can open | COVERED | 10006367 step 8 |
| S8-R12 | one location named | COVERED | 10006364 step 5 once E-05 is fixed; one-location user: QUESTION E-43 |
| S8-R12 | some of several locations | GAP | E-29 |
| S8-R13 | same lines word for word in the CSV | COVERED | 10006368 step 7 |
| S8-R14 | landscape, portrait at seven columns | COVERED | 10006358; 10008083 steps 5 and 12 |
| S8-R14 | bold rows, bold Subtotal, green and red, ELR per hour | COVERED | 10006369 step 5; 10006450, 10006451 |
| S8-R14 | another pinned column bold | GAP | E-32 |
| S8-R14 | tags as plain text | COVERED | 10008081; 10008093 step 9 |
| S8-R14 | negative money as on screen | GAP | E-31 |
| S8-R15 | no "$", "/hr", separators; signed Labor Delta | COVERED | 10006370 step 5 once E-03 is fixed |
| S8-R15 | no color | NOT BY HAND | a CSV cannot hold color |
| S8-R15 | negative money | GAP | E-31 |
| S8-R16 | empty cell for a figure with no value | COVERED | 10006371; 10006452 |
| S8-R17 | spaces trimmed | COVERED | 10006372 once E-03 is fixed |
| S8-R18 | preset name; custom dates | COVERED | 10006373 steps 4 and 10 |
| S8-R19 | success toast, 5 seconds | COVERED | 10006374 step 4 |
| S8-R20 | spinner, not clickable again | COVERED | 10006375 steps 6 and 7 |
| S8-N1 | empty dates | COVERED | 10006376 step 9 |
| S8-N1 | every technician, rate or location cleared | GAP | E-30 |
| S8-N2 | over 1,000 rows refused, toast fades | COVERED | 10006377 step 6; look: 10006453 (D-28) |
| S8-N2 | counts only that file's rows | PARTLY | E-22 |
| S8-N2 | Totals not counted (1,000 against 1,001 rows) | NOT BY HAND | needs a location with exactly 1,000 rows |
| S8-N3 | over 50,000 rows refused | COVERED | 10006378 (E-08) |
| Story 8 errors | too many reports running | NOT BY HAND | needs five downloads or loads of one person at the same moment, and the QA site allows more. Reason accepted |
| Story 8 errors | any other failure | GAP | E-33. The NOT_TESTABLE reason for EH-S8 does not hold |
| Tech plan 9 | CSV text safe from formulas | GAP | E-34 |
| S11-R1 | one card, under title and chip, above the table | COVERED | 10006396 step 2 |
| S11-R2 | three sections, order, heading and rows | COVERED | 10006396 step 2; 10006462 (D-35) |
| S11-R3 | own work order time, internal not counted | COVERED | 10006397 step 2 |
| S11-R3 | in the date range | PARTLY | only whole-day cases; E-37 |
| S11-R3 | at the signed-in location | GAP | E-36 |
| S11-R4 | WO Hours equals Totals | COVERED | 10006398 step 2; 10006399; 10008084 |
| S11-R5 | whole range before all rows load | COVERED | 10006399 |
| S11-R5 | Total is WO plus Internal | PARTLY | sum rule in 10006399; no known figures (E-24) |
| S11-R5 | only hours inside the range | COVERED | 10008084 step 4 (finished); running clock: GAP, E-39 |
| S11-R5a | one row per day for a finished clock-in | COVERED | 10008084; 10008094; 10008161 step 7 |
| S11-R5a | running clock-in is one row | COVERED | 10008161 step 2 (E-09); 10008086 |
| S11-R5a | midnight at the location | GAP | E-40 |
| S11-R6 | same figures as the Completed tab | COVERED | 10006400 steps 2, 7, 9 |
| S11-R6 | "All lines": unclocked lines count | GAP | E-38 |
| S11-R6 | only the signed-in location | GAP | E-36 |
| S11-R6 | by completion date | GAP | E-37 |
| S11-R6 | every labor rate | COVERED | follows from 10006400; the card has no filter |
| S11-R7 | same on Invoiced | COVERED | 10006401 steps 2 and 5; by invoice date: GAP, E-37 |
| S11-R8 | Tech view: one row | COVERED | 10006402 step 2 |
| S11-R8 | the report's Tech time figure | PARTLY | E-18 |
| S11-R9 | Full View: two rows, order, figures | COVERED | 10006396; 10006400 |
| S11-R10 | two decimals, 0.00, comma | COVERED | 10006403; comma: 10008063 (D-101) |
| S11-R11 | Date Range updates every figure | PARTLY | E-19 |
| S11-R12 | hours only, nothing to click | COVERED | 10006405 |
| S11-R13 | placeholder, never an old range | COVERED | 10006406; 10008066 |
| S11-R13 | never a previous location | COVERED | 10006414 leaves the page; coming back: E-36 |
| S11-R13 | never a previous role | GAP | E-42 |
| S11-R14 | phone: stacked with dividers | COVERED | 10006407; 10006465 (D-38) |
| S11-R15 | own figures only | COVERED | 10006408 step 2; next user on the same computer: GAP, E-42 |
| S11-N1 | no view mode: Clocked Hours only | COVERED | 10006409 step 2 |
| S11-N3 | one date applies nothing | COVERED | 10006411 steps 6 and 7 (E-06) |
| S11-N4 | no Time Clock: cannot open | PARTLY | menu only (E-21) |
| S11-N5 | refused, tries again by itself | NOT BY HAND | needs three or more loads of one person at the same moment. Reason accepted |
| S11-E1 | open 24 hours or flagged: listed, not counted | COVERED | 10008085; 10008086; typed or corrected counts: 10008094, 10008095; old entry: 10008100 |
| S11-E1 | exactly 24 hours | NOT BY HAND | to the second |
| S11-E1a | tag, tooltip, struck through, "Not counted" | COVERED | 10008085 steps 4 and 5 (E-13); 10008089 (D-104) |
| S11-E1b | running clock counts up to now | COVERED | 10006413 steps 2 and 4 |
| S11-E2 | own share, Completed | COVERED | 10006408 step 2 |
| S11-E2 | own share, Invoiced | PARTLY | E-20; unclocked shared line: E-38 |
| S11-E3 | location switch goes to Work Orders | COVERED | 10006414 step 3 |
| Story 11 errors | cannot load: message, Clocked Hours stays | COVERED | 10008396 step 11 (staging, not run yet) |
| Story 11 errors | still refused after the tries | NOT BY HAND | as S11-N5 |
| Section 4 | both pages give the same hours | GAP | E-41 |
| Question 27 | no switch: a new shop has the card | COVERED | 10008407 (E-11) |

Statements: 97. COVERED 61, PARTLY 11, GAP 19, NOT BY HAND 6.

## D. Every test of this part

"OK" means no finding of its own. Every Story 8 test also needs the one precondition line of E-04.

| Test | Key | Title | Verdict |
|---|---|---|---|
| 10006357 | S8-01 | The three-dot menu offers four downloads | OK apart from E-04 |
| 10006358 | S8-02 | The Summary PDF holds technician rows and Totals with the screen's figures | OK apart from E-04 |
| 10006359 | S8-03 | The Expanded PDF holds every line under its technician | E-17, E-04 |
| 10006360 | S8-04 | The Expanded CSV on Invoiced shows the Invoice column | OK apart from E-04 |
| 10006361 | S8-05 | An export follows the screen's filters, sort and shown columns | E-02, E-04 |
| 10006362 | S8-06 | Location is in the Expanded export only when it covers several locations | OK apart from E-04 |
| 10006363 | S8-07 | Unassigned is the first row in an export, then Deleted technician | E-12, E-04 |
| 10006364 | S8-08 | Export header lines name the range, tab, hours, lines and locations | E-05, E-43, E-04 |
| 10006365 | S8-09 | A narrowed Technician filter adds a Technicians line | E-15, E-04 |
| 10006366 | S8-10 | A narrowed Labor Rate filter adds a Labor Rates line | E-12, E-16, E-04 |
| 10006367 | S8-11 | All locations in an export means every location the user can open | OK apart from E-04 |
| 10006368 | S8-12 | The CSV repeats the PDF's header lines word for word | OK apart from E-04 |
| 10006369 | S8-13 | The PDF shows bold rows, coloured Labor Delta and ELR per hour | OK apart from E-04 |
| 10006370 | S8-14 | The CSV holds plain numbers with signed Labor Delta | E-03, E-04 |
| 10006371 | S8-15 | In the CSV a figure with no value is an empty cell | OK apart from E-04 |
| 10006372 | S8-16 | Exports trim spaces around text values | E-03, E-04 |
| 10006373 | S8-17 | File names carry the preset or the custom dates | OK apart from E-04 |
| 10006374 | S8-18 | The success toast fades after 5 seconds | OK apart from E-04 |
| 10006375 | S8-19 | A running export shows a spinner and cannot be clicked again | OK apart from E-04 |
| 10006376 | S8-20 | An export with no rows makes no file and warns | OK apart from E-04 |
| 10006377 | S8-21 | A PDF over 1,000 rows is refused | E-22, E-04 |
| 10006379 | S8-23 | The Expanded CSV starts with Unassigned, then Deleted technician | OK apart from E-04 |
| 10008080 | S8-24 | The Expanded CSV repeats the technician and gives each line a Clock Status | OK apart from E-04 |
| 10008081 | S8-25 | The Expanded PDF prints Forgotten and Not clocked as plain text | OK apart from E-04 |
| 10008082 | S8-26 | The Summary CSV has no Clock Status column | OK apart from E-04 |
| 10008083 | S8-27 | A PDF with seven columns or fewer is portrait | OK apart from E-04 |
| 10008093 | S8-28 | Exports show no Forgotten for a typed entry or a corrected one | OK apart from E-04 |
| 10008103 | S8-29 | The Expanded CSV shows a number as saved when there is no Shop Id | OK apart from E-04 |
| 10008104 | S8-30 | The Expanded PDF shows a number as saved when there is no Shop Id | OK apart from E-04 |
| 10008406 | S8-31 | A download made after a change has the newer figures | E-01, E-03, E-11, E-04 |
| 10006396 | S11-01 | A summary card with three sections sits above the table | OK |
| 10006397 | S11-02 | WO Hours counts only time clocked on work orders | E-24 |
| 10006398 | S11-03 | WO Hours equals the WO Hours of the table's Totals row | OK |
| 10006399 | S11-04 | The Totals row covers the whole range before every row loads | OK |
| 10006400 | S11-05 | Completed Hours matches Technician Production's Completed tab | E-04 |
| 10006401 | S11-06 | Invoiced Hours matches Technician Production's Invoiced tab | OK |
| 10006402 | S11-07 | A Tech view user sees only Tech Time rows | E-18 |
| 10006403 | S11-08 | Every figure has two decimals and zero reads 0.00 | OK |
| 10006404 | S11-09 | Changing the Date Range updates every figure | E-19 |
| 10006405 | S11-10 | The card shows hours only and nothing on it can be clicked | OK |
| 10006406 | S11-11 | The card shows a placeholder while loading, never old figures | OK |
| 10006407 | S11-12 | On a phone the card sections stack with dividers | OK |
| 10006408 | S11-13 | The card shows only the user's own hours and share | E-20 |
| 10006409 | S11-14 | Without a Work Orders view mode only Clocked Hours shows | OK |
| 10006411 | S11-16 | With only one date picked the card and table keep the last range | E-06 |
| 10006412 | S11-17 | A user without Time Clock cannot open My Timesheets | E-21 |
| 10006413 | S11-18 | A clock running for less than 24 hours counts up to now | E-10 |
| 10006414 | S11-19 | Switching location from My Timesheets goes to Work Orders | OK |
| 10008066 | S11-20 | Picking two date ranges quickly shows the figures of the second one | OK |
| 10008084 | S11-21 | Totals count only the hours inside the range of a clock-in over midnight | E-07, E-44 |
| 10008085 | S11-22 | A forgotten clock-out is listed as Not counted and left out of the totals | E-13, E-23 |
| 10008086 | S11-23 | A clock still open after 24 hours is listed as Not counted | OK |
| 10008094 | S11-24 | My Timesheets counts a 26-hour entry typed in by hand, with no tag | E-07 |
| 10008095 | S11-25 | My Timesheets counts a forgotten clock-out again once it is corrected | E-13 |
| 10008161 | S11-28 | A clock still running past midnight stays one row until the clock-out | E-09 |
| 10008172 | OTHER | My Timesheets card shows the Full View hours and follows a range change | E-45 (not ours) |
| 10008173 | OTHER | My Timesheets card shows a technician their own Tech Time from Technician Production | E-45 (not ours) |
| 10008407 | S11-30 | A new shop sees the My Timesheets summary card with no setting to turn on | E-11 |

58 tests listed. Tests of other parts named in a finding: 10008169 (E-01), 10006452 (E-03), 10006378 (E-08), 10008396 (E-14), 10008171 (E-45, not ours), and for E-04 10006449 to 10006454, 10006470, 10006475.
