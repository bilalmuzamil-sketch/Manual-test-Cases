# Review of the changed tests (74 with new content, 89 with clearer words), 28 Dec 2026

Read in full: `review-content.txt`, `review-wording.txt`, PRD v43. Tech plan v11: only the parts a test leans on. Every figure was worked out again; none is wrong.
Product code was used only for "can this be set up / clicked", never for an expected result.

## Problems, most serious first

Format: key | problem | exact old words | exact new words

### Serious: the test cannot be done as written, or a right product fails

D-31 | Set-up cannot be made: ShopView refuses to delete a technician who has any clock record, and work order 4 has TP-D-31 Dan clock in and then be deleted. | `TP-D-31 Dan clocked into it for exactly 1.00 hour yesterday (Reports → Timesheet Activities → New, with Start and End exactly that long apart), and it was marked Complete yesterday.` | `Only TP-D-31 Dan is assigned to it, nobody clocks into it, and it was marked Complete yesterday.`
D-31 | Same cause, step 5 result. | `The Technician cell reads "Not clocked" on "TP-D-31 Line 2" and is blank on "TP-D-31 Line 4".` | `The Technician cell reads "Not clocked" on both lines.`
S5-49 | Step 21 clicks "All lines" in a panel that is no longer open: a pick-one panel (Hours, Lines) closes on the pick, on every report, and S5-R1 says the chips behave like those. | `21. Click "All lines".  =>  The TP-S5-49 Cal row shows again: TP-S5-49 Cal was left selected.` | `21. Click the Lines chip.  =>  The Lines panel opens.` then `22. Click "All lines".  =>  The TP-S5-49 Cal row shows again: TP-S5-49 Cal was left selected.`
D-104 | My Timesheets opens on "Today", where only today's row of the clock-in shows. The new text expects one row for each day, so a right product looks wrong. | `2. Click My Timesheets.  =>  On each row of the forgotten clock-in (one row for each day), an orange box …` | `2. Click My Timesheets.  =>  My Timesheets opens.` then `3. Click the Date Range chip.  =>  The Date Range panel opens.` then `4. Click "This month".  =>  On each row of the forgotten clock-in (one row for each day), an orange box …` (rest of the result unchanged)

### The check proves less than it says, or pass/fail is unclear

INV-11 | Technician Efficiency's "Invoiced Tech Hrs" is the line's Tech time, not its estimate. Step 7 reads 2.5 only when Tech time is 2.50, which the set-up does not say. | `Estimated time 2.50 hours, labor $250.00 and no parts.` | `Estimated time 2.50 hours, Tech time 2.50 hours, labor $250.00 and no parts.`
INV-11 | Same cause, step 7 result. | `The TP-INV-11 Ana row reads Invoiced Tech Hrs 2.5, the same 2.50 hours.` | `The TP-INV-11 Ana row reads Invoiced Tech Hrs 2.5: the line's Tech time, set here to the same 2.50 hours as the estimate.`
S4-19 | Step 8 says work order 1 is "in both", but no step looks at it in Sales By Customer. | `Note its Labor and Parts totals for today.` | `Note its Labor and Parts totals for today, and the Labor and Parts of the "TP-S4-19 Customer" row.`
S4-19 | Same cause, step 8 result. | `Work order 1 is in both: $250.00 labor ($300.00 less $50.00) and $125.00 parts ($100.00 plus $25.00).` | `The "TP-S4-19 Customer" row you noted reads Labor $250.00 ($300.00 less $50.00) and Parts $125.00 ($100.00 plus $25.00).`
INV-09 (wording list) | $375.00 stands nowhere on the Sales screen: a credit memo is a row of its own there. The tester cannot tell what to read. | `Sales takes the $40.00 credit memo off, which leaves $375.00 for this work (415.00 - 40.00).` | `The credit memo has a row of its own that takes $40.00 off. The two rows together make $375.00 (415.00 - 40.00).`
S6-07 | Does not say where to put the discount. ShopView has three places and another one gives other figures (the reason given for the same change in S4-29). | `A $20.00 labor discount is put on "TP-S6-7 Line 1".` | `A $20.00 labor discount is put on "TP-S6-7 Line 1" (the three-dot menu on the line's Labor row → Add Labor Fee / Discount, Flat Amount).`
S10-07 | At 900 px the chips of a user with one location may all fit, so step 5 has nothing to scroll and pass/fail is unclear. | `Use a browser window about 900 px wide, in light mode.` | `Use a browser window about 700 px wide, in light mode. If all the chips still fit in one row, make it narrower.`
D-27 | In a text editor a header line that holds a comma (the dates do) normally stands in quote marks, so "starts with" can fail a right file. | `The first line starts with "Date Range:", then` | `The first line starts with "Date Range:" (a quote mark before it is fine), then`

### A check lost

S3-16 (wording list) | The old text said no row at all carries the $500.00 part sale. The new steps look only at TP-S3-16 Ana and Unassigned; a sale put on another technician would pass. | (nothing; add after step 5) | `6. Click the three dots at the top right of the report.  =>  The menu opens.` then `7. Click "Download Expanded View (CSV)".  =>  A CSV downloads.` then `8. Open the downloaded file and search for "TP-S3-16 Customer".  =>  It is found on one line only, "TP-S3-16 Line 1".`

### Not wording only: the change alters pass and fail

S2-17 (wording list) | Now starts the clock at the click, not when the panel closes, and says more than 5 seconds at a bigger location is not a failure. In line with S2-R13 (about 8,600 lines), so no undo; count it as a content change. | - | keep as written

### Small

S4-52 (on HOLD) | The ready-made records have no work order number, so a tester cannot find them. | - | write the work order number in when the hold is lifted
S11-26 | Does not say that Admin Shopview's staff record must have Time Clock on; without it My Timesheets cannot be opened (S11-N4). | `Sign in as Admin Shopview, whose role has` | `Sign in as Admin Shopview, whose staff record has Time Clock on and whose role has`
S5-32 | The date to pick after December 2026 is still hidden in the set-up as an action, and from January 2027 every run needs it. | `If you run this test after December 2026, first click the Date chip and pick the choice that covers that day (Last month in January 2027, Last year later in 2027).` | keep only `All of them are dated Dec 26, 2026.` in the set-up and add after step 2: `3. Click the Date chip.  =>  The Date panel opens.` then `4. Pick the choice that covers Dec 26, 2026 (Last month in January 2027, Last year later in 2027).  =>  The report shows a range with that day.`

Undo: none.

## Read and fine:

Content: S1-02, S3-06, S3-09, S3-14, S3-15, S4-04, S4-18, S4-21, S4-23, S4-26, S4-28, S5-10, S5-18, S5-19, S5-27, S5-30, S5-31, S6-16, S6-22, S7-01, S7-07, S7-10, S7-14, S7-17, S7-18, S7-21, S7-23, S7-24, S7-25, S8-03, S8-05, S8-09, S8-10, S8-14, S8-16, S8-21, S8-22, S9-02, S9-05, S9-06, S11-02, S11-07, S11-09, S11-13, S11-17, INV-01, D-12, D-29, D-41, S5-39, S4-30, S2-20, S5-42, S11-22, S11-24, S4-34, S6-40, S6-42, S9-11, S4-37, S6-43, S6-45, S5-50, S8-31

Wording: S2-01, S2-08, S2-13, S2-14, S2-15, S2-16, S3-05, S3-17, S4-07, S4-08, S4-09, S4-10, S4-11, S4-12, S4-13, S4-15, S4-16, S5-01, S5-03, S5-08, S5-13, S5-14, S5-16, S5-20, S5-21, S5-22, S5-23, S5-24, S5-25, S5-26, S5-29, S6-19, S6-26, S7-03, S7-05, S7-09, S7-11, S7-13, S7-16, S7-22, S8-07, S8-08, S9-03, S9-07, S9-09, S10-03, S10-04, S10-05, S11-16, S11-18, INV-02, INV-03, INV-04, INV-05, INV-06, INV-07, INV-08, D-22, D-49, D-32, D-33, D-34, D-37, D-47, D-95, S5-37, S5-38, S4-29, D-99, S5-43, S5-44, S5-45, S11-21, S11-25, S6-39, S6-41, S4-35, S6-44, S11-28, S5-48, S4-44, S4-45, S11-29, S5-51, S5-52
