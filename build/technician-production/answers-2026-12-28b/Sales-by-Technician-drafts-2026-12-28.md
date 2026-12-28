# Sales by Technician: 3 changes and 6 new tests from Chris's answers of 28 Dec 2026

Drafts only. Nothing is in TMS yet.

## Change: A part credited back on its own keeps its minus amount
https://tms.shopview.com/cases/10008587
Why: Chris, question 35: "Yes, the full minus amount". Only the waiting line goes; the figures were already right.

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports', on staging, after this feature is deployed to staging.
- Switch to the location "Staging Lethbridge - 4310" (your name at the top right → the button under "Change Location:").
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).
- Work order S3-11305 of Nov 13, 2025 is already on staging. Its only line, "CREDIT WIPER BLADE 22"", has no technician, no labor and a credited part of -$19.09, so the work order as a whole is below $0.00. Do not change it.

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab.
3. Click the Date chip.
   - The Date panel opens.
4. With the arrows beside the month and the year, show November 2025 in the calendar.
   - The calendar shows November 2025.
5. In the calendar, click November 13, 2025.
   - The start date is set.
6. In the calendar, click November 14, 2025.
   - The end date is set.
7. Click "Apply".
   - The report shows November 13 to 14, 2025.
8. Click the chevron on the "Unassigned" row.
   - The line of S3-11305 is listed with Labor Earned $0.00, Parts Earned (-$19.09) and Subtotal (-$19.09).

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-13757, S4-R18, SC-4

## Change: Names that look like formulas get an apostrophe in the CSV, not in the PDF
https://tms.shopview.com/cases/10008620
Why: Chris, question 42: an apostrophe goes in front of text that starts with =, +, - or @. Numbers stay as they are and the PDF shows the name as on the screen.

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).
- Have a technician "TP-S8-41 Ana": active staff member at this location with Time Clock on.
- Have four customers named exactly "=2+3 TP-S8-41", "+1 Trucking TP-S8-41", "-Fleet TP-S8-41" and "@Hauling TP-S8-41".
- Have work order 1 for "=2+3 TP-S8-41", work order 2 for "+1 Trucking TP-S8-41", work order 3 for "-Fleet TP-S8-41" and work order 4 for "@Hauling TP-S8-41", all at this location. Work orders 1, 3 and 4 each have one approved line (Estimated time 1.00 hours, labor $100.00, no parts).
- Work order 2 has a first approved line, "TP-S8-41 Line 2": Estimated time 1.00 hours, no labor, and one $100.00 part with a $117.61 discount on it (the part's three-dot menu → Add Part Fee / Discount), so its parts net -$17.61 (100.00 - 117.61). It also has a second approved line assigned to nobody: Estimated time 1.00 hours, labor $100.00 and no parts. It keeps the whole work order above $0.00.
- The line of work orders 1, 3 and 4 and "TP-S8-41 Line 2" are assigned to TP-S8-41 Ana. Nobody clocked them. All lines are marked Complete today.

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab.
3. Click the three dots at the top right of the report.
   - The menu opens.
4. Click "Download Expanded View (CSV)".
   - A CSV downloads.
5. Open the downloaded file in a plain text editor (for example Notepad or TextEdit).
   - The four names each start with an apostrophe: '=2+3 TP-S8-41, '+1 Trucking TP-S8-41, '-Fleet TP-S8-41 and '@Hauling TP-S8-41.
   - The Parts Earned of "TP-S8-41 Line 2" is the minus amount -17.61, with no apostrophe in front.
6. In the report, click the three dots at the top right.
   - The menu opens.
7. Click "Download Expanded View (PDF)".
   - A PDF downloads.
8. Open the downloaded PDF.
   - The four names read as on the screen, with no apostrophe: =2+3 TP-S8-41, +1 Trucking TP-S8-41, -Fleet TP-S8-41 and @Hauling TP-S8-41.

AUTOMATION: READY
References: SV-13761, S8-R4, Tech plan v11 section 9

## Change: When the report cannot load, it says so and Retry loads it
https://tms.shopview.com/cases/10008150
Why: Chris, question 36: with the correction of 20:39 UTC (table empty, no "No record matches these filters"): when a load for new filters fails, "figures from the old filters must not stay beside the message, so the table is empty". The live test did not look at the old rows.

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports', on staging, after this feature is deployed to staging.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).
- Use a location with finished work this month and last year (for example Staging Heavy Duty - 9919).
- Know how to turn off your computer's internet connection (for example the Wi-Fi switch).

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab and lists this month's technicians.
3. Click the Date chip.
   - The Date panel opens.
4. Turn off your internet connection.
   - The connection is off. The Date panel is still open.
5. Click "Last year".
   - "Last year" is picked and the report tries to load last year.
6. Press Escape to close the panel.
   - The panel closes.
   - Above the table, "Something went wrong loading this report. Please try again." shows with a "Retry" button.
   - The message is red text that starts at the left edge of the table, between the filter chips and the column headers. Right after it is a blue round arrow with a blue "Retry". The column headers still show, and nothing covers the chips or the headers.
   - The table is empty: the technicians and figures of this month are gone, so no old figures stay beside the message.
   - The table does not say "No record matches these filters".
   - Compare only the message and "Retry" with the attached picture; the rest of the picture is not judged here.
7. Turn the internet connection on again.
   - The connection is back.
8. Click "Retry".
   - The message goes away and the technicians and the Totals row of last year show.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-13762, S9

## New: A line whose Tech time was never filled in counts 0.00 Tech Hrs

Why: Chris, question 41: "Yes, 0.00. It never falls back to the Estimated time." No live test has an empty Tech time.

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports' and 'Work orders → View mode → Full View', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).
- Have a technician "TP-S4-62 Ana": active staff member at this location with Time Clock on.
- Have a customer named "TP-S4-62 Customer".
- Have work order 1 for "TP-S4-62 Customer" at this location with one approved line, "TP-S4-62 Line 1": Estimated time 2.00 hours, labor $200.00 and no parts. ShopView copies the Estimated time into Tech Time when you create a line, so clear Tech Time before you save. Open the line again and check that Tech Time is empty or 0.
- TP-S4-62 Ana clocked into "TP-S4-62 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart).
- "TP-S4-62 Line 1" is marked Complete today.

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab.
   - On the TP-S4-62 Ana row Estimated Hrs reads 2.00.
3. Click the Hours chip.
   - The Hours panel opens.
4. Click "Tech time".
   - TP-S4-62 Ana still shows, and Tech Hrs reads 0.00, not the 2.00 of the Estimated time.
5. Click the chevron on the TP-S4-62 Ana row.
   - On "TP-S4-62 Line 1" Tech Hrs reads 0.00 too.

AUTOMATION: READY
References: SV-13757, S4-R6

## New: A link made with no location ticked opens with No locations

Why: Chris, question 40: the link opens the same view and "doesn't fall back to the reader's own location".

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).
- Have a technician "TP-S5-62 Ana": active staff member at this location with Time Clock on.
- Have work order 1 for "TP-S5-62 Customer" at this location with one approved line, "TP-S5-62 Line 1": Estimated time 1.00 hours, labor $100.00 and no parts.
- TP-S5-62 Ana clocked into "TP-S5-62 Line 1" for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart), and the line is marked Complete today.
- Use a second browser, signed in as another user whose role has 'Page Access → Reports', with the same location active, to open the link.

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab.
   - TP-S5-62 Ana is listed.
3. Click the Location chip.
   - The Location panel opens.
4. Untick the test location.
   - No location is ticked.
5. Press Escape to close the panel.
   - The Location chip reads "No locations" and no technician row shows.
6. Copy the page link from the address bar.
   - The link is copied.
7. In the second browser, paste the link.
   - The link is in the address bar.
8. Press Enter.
   - The Location chip reads "No locations" here too, not the name of the second user's location.
   - The table shows "No record matches these filters" and "Try changing filters to widen your results.". TP-S5-62 Ana is not listed.

AUTOMATION: READY
References: SV-13758, S5-R21, S5-N5, S9-R1

## New: My Timesheets does not apply a date range over 366 days

Why: Chris, question 43: the same panel, limit and words as on the report. No live test tries a range that is too long on My Timesheets.

**Preconditions**
- Sign in as "TP-S11-39 Ana", a technician at this location whose staff record has Time Clock on, whose role has 'Work orders → View mode → Full View'.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.

**Steps and expected results**
1. Click your name at the top right.
   - The profile menu opens.
2. Click My Timesheets.
   - My Timesheets opens.
3. Click the Date Range chip.
   - The Date Range panel opens.
4. Click "This month".
   - The Date Range chip reads "This month".
5. Click the Date Range chip.
   - The Date Range panel opens.
6. With the arrows beside the month and the year, show January 2025 in the calendar.
   - The calendar shows January 2025.
7. Click January 1, 2025.
   - The start date is set.
8. With the arrow beside the year, show January 2026 in the calendar.
   - The calendar shows January 2026.
9. Click January 2, 2026.
   - The panel shows "Range: 367 days (max 366)".
10. Try to click "Apply".
   - "Apply" cannot be clicked. The Date Range chip still reads "This month".
11. Click January 1, 2025 again (go back with the arrow beside the year).
   - The start date is set again.
12. With the arrow beside the year, show January 2026 in the calendar.
   - The calendar shows January 2026.
13. Click January 1, 2026.
   - The panel no longer shows "Range: 367 days (max 366)".
14. Click "Apply".
   - The range is applied: the Date Range chip no longer reads "This month".

AUTOMATION: READY
References: SV-14146, S11-N3, S5-N4

## New: (No company) sorts as text, first from A to Z in Customer

Why: Chris, question 38: "It sorts as the text it shows: first from A to Z, last from Z to A."

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports'.
- Work at the location "Test-SV-13755 Location D": click the name at the top right → the button under "Change Location:" → Test-SV-13755 Location D.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on).
- Invoice S-19920 is already on the test site. Do not make it again and do not change it: it cannot be made on the screens. Its work order has no customer, and its line "Test-SV-13755 No Company Line" is credited to technician "Test-SV-13755 No Company Tech". It is dated Dec 26, 2026.
- Have two work orders created for this test at this location, one for customer "3 Kings TP-S7-36" and one for customer "Alpha TP-S7-36". Each has one approved line (Estimated time 1.00 hours, labor $100.00, no parts) that Test-SV-13755 No Company Tech clocked into for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), marked Complete today.
- The report opens on This month. If you run this test after December 2026, first click the Date chip and pick a range that covers both Dec 26, 2026 and today.

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab.
3. Click the chevron on the Test-SV-13755 No Company Tech row.
   - The three lines show. "Test-SV-13755 No Company Line" shows "(No company)" in Customer.
4. Click the Customer column header.
   - The lines read, in order: "(No company)", "3 Kings TP-S7-36", "Alpha TP-S7-36".
5. Click the Customer column header again.
   - The lines read, in order: "Alpha TP-S7-36", "3 Kings TP-S7-36", "(No company)".

AUTOMATION: READY
References: SV-13760, S7-R21, S6-N6

## New: A line with no labor rate shows a long dash in Billed Labor Rate, sorted last

Why: Chris, question 39: "The long dash, sorted last in both directions, on the screen and in the exports ... Please hold that check until I tell you it is there."

**Preconditions**
- Sign in as a user whose role has 'Page Access → Reports', at the test location.
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Make sure Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection showing every default column and Billed Labor Rate.
- Have a technician "TP-S6-47 Ana": active staff member at this location with Time Clock on.
- Have a customer named "TP-S6-47 Customer".
- Have labor rates "TP-S6-47 Rate-A" at $100.00 per hour and "TP-S6-47 Rate-Free" at $0.00 per hour at this location.
- Have three work orders for "TP-S6-47 Customer" at this location, each with one approved line with Estimated time 1.00 hours and no parts: "TP-S6-47 Line A" on TP-S6-47 Rate-A (labor $100.00), "TP-S6-47 Line Free" on TP-S6-47 Rate-Free (labor $0.00), and "TP-S6-47 Line None" with no labor rate (a line with a fixed price, labor $80.00).
- TP-S6-47 Ana clocked into each line for exactly 1.00 hour today (Reports → Timesheet Activities → New, with Start and End exactly that long apart, no two records of one person overlapping), and all three are marked Complete today.

**Steps and expected results**
1. Click Reports in the top menu.
   - The Reports menu opens.
2. Click Technician Production in the Performance group.
   - The "Technician Production" report opens on the Completed tab.
3. Click the chevron on the TP-S6-47 Ana row.
   - Under Billed Labor Rate, "TP-S6-47 Line None" shows a long dash (—), "TP-S6-47 Line Free" shows $0.00 and "TP-S6-47 Line A" shows $100.00.
4. Click the Billed Labor Rate column header.
   - The lines read, in order: "TP-S6-47 Line A", "TP-S6-47 Line Free", "TP-S6-47 Line None".
5. Click the Billed Labor Rate column header again.
   - The lines read, in order: "TP-S6-47 Line Free", "TP-S6-47 Line A", "TP-S6-47 Line None": the dash stays last.
6. Click the three dots at the top right of the report.
   - The menu opens.
7. Click "Download Expanded View (CSV)".
   - A CSV downloads.
8. Open the downloaded CSV.
   - "TP-S6-47 Line None" has the long dash under Billed Labor Rate. "TP-S6-47 Line Free" has 0 (0 or 0.00), not a dash.
9. In the report, click the three dots at the top right.
   - The menu opens.
10. Click "Download Expanded View (PDF)".
   - A PDF downloads.
11. Open the downloaded PDF.
   - "TP-S6-47 Line None" has the long dash under Billed Labor Rate. "TP-S6-47 Line Free" has $0.00.

AUTOMATION: HOLD - waiting for the build change of question 39, Chris says when it is on the test site
References: SV-13759, S6-R12, S7-R21, S8-R4

## New: A deleted technician reads the same on the work order page as before

Why: Chris, question 44: "Those screens stay as they are today". No live test looks at the work order page itself.

**Preconditions**
- Sign in as a user whose role has 'Work orders → View' and 'Work orders → View mode → Full View', on staging, after this feature is deployed to staging.
- Switch to the location "Staging Heavy Duty - 9919".
- Use a desktop browser window about 1,700 px wide with the sidebar open, in light mode.
- Work orders S2-55003 and S2-55004 are already on staging. A technician on each line was deleted on 12/27/2026, before staging had this feature. Do not edit, reopen or invoice them.
- The two attached pictures show both work order pages on staging on 12/27/2026, after the technicians were deleted and before this feature was deployed there.
- Set your computer's time zone to Mountain Time (America/Edmonton), the time zone of Staging Heavy Duty - 9919.
- Compare under the same conditions as the pictures: the same location, the same user (Admin Shopview), and in the same sitting, with each page and its picture side by side. Keep a screenshot of both with the test result.

**Steps and expected results**
1. Click Work Orders in the top menu.
   - The Work Orders list opens.
2. In Work Orders, open work order S2-55003.
   - Next to Labor, "TP-S4-42 Line 1" shows "TP-S4-42 Ana" and under it "Deleted user".
3. Open the attached picture of S2-55003 beside it.
   - The names next to Labor and under Lead Technician are the same as in the picture. The "Started" text at the top left may differ.
4. In Work Orders, open work order S2-55004.
   - Next to Labor, "TP-S4-43 Line 1" shows "Unassigned".
5. Open the attached picture of S2-55004 beside it.
   - The names next to Labor and under Lead Technician are the same as in the picture. The "Started" text at the top left may differ.
6. Take a screenshot of each work order page.
   - The screenshots are saved for the record.

AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026
References: SV-12778, S4-E5c, NO-OTHER
