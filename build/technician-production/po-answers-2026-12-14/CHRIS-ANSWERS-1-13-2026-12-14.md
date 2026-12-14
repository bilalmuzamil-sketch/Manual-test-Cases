# Chris Ward's answers to the FM - Sales by Technician (Technician Production) question page, copied verbatim (read 14 Dec 2026)

Page https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci, database answers/u_lN27UdEKyPOrfdXGWTexdQ/log (QA lead 14 Dec 2026: shared with Chris; same answerer id as the WO/Schedule Update page). Option text is the page's own.

## Question 1: Which icon does Technician Production use in the Reports menu?
- Answered 2026-12-14T18:00:01.000Z: **(a)** The PRD's "work_history" icon (a briefcase with a clock), used by no other report.
- Note: "The build already uses it. The design pictures with the wrench are wrong; the wrench is Internal Work Orders' icon."
- Held cases: 10006476 (keys D-90)

## Question 2: At what window width does the table start to scroll sideways?
- Answered 2026-12-14T18:00:02.000Z: **(a)** About 1,640 px, as the PRD says; below that the table scrolls sideways with Subtotal pinned.
- Note: "About 40px of sideways scroll at 1,600px was accepted on 2026-12-10. The design picture is not pixel-exact at that width."
- Held cases: 10006477 (keys D-91)

## Question 3: On the Completed tab, is the number column "Work Order" or "Invoice"?
- Answered 2026-12-14T18:00:03.000Z: **(a)** "Work Order", showing the work order number, as the PRD says ("Invoice" only on the Invoiced tab).
- Note: "The build already does this. The design pictures heading it "Invoice" are wrong."
- Held cases: 10006478 (keys D-92)

## Question 4: Filter panels: "All technicians" or "Select all"?
- Answered 2026-12-14T18:00:04.000Z: **(c)** Something else (please say).
- Note: "As built: the top row reads "All technicians", "All labor rates" or "All locations", with the app's shared grey "N selected" count on the right (every report's panels have it), and there is no "Clear selection" link (the shared panel hides it when an "All ..." row exists, since it would do the same thing). The PRD will say so."
- Held cases: 10006479 (keys D-93)

## Question 5: How do names that start with a bracket or an asterisk sort?
- Answered 2026-12-14T18:00:05.000Z: **(a)** As the design draws them: a name starting with a bracket before one starting with an asterisk (character order).
- Note: "The reports' standard name order ignores capitals and accents but not punctuation, so names starting with punctuation come before digits and letters, "(" before "*". The build does this. The PRD will say so."
- Held cases: 10006480 (keys D-94)

## Question 6: Is the Technician chip white or light blue?
- Answered 2026-12-14T18:00:06.000Z: **(c)** Something else (please say).
- Note: "The chips follow the app's shared filter chip look in every state; this report has no colors of its own. A chip's fill shows whether it currently narrows anything, so with no technicians in the range the Technician chip has nothing to narrow. Test that each chip looks like any report's chip in the same state, not a fixed color. The PRD will say so."
- Held cases: 10006481 (keys D-95)

## Question 7: Is Subtotal bold in the Summary PDF?
- Answered 2026-12-14T18:00:07.000Z: **(a)** Yes, bold, as the PRD says ("the pinned column bold").
- Note: "Bold in both PDFs (header, rows and Totals), as on every report. A developer is checking the PDF now and will fix it if it renders regular."
- Held cases: 10006482 (keys D-96)

## Question 8: What does the pinned technician row show while scrolling?
- Answered 2026-12-14T18:00:08.000Z: **(c)** Something else (please say).
- Note: "The pinned row shows the chevron and the technician's name in bold, with no figures. That is the same shared pinned row the A/R and A/P aging reports use. S6-R3 will say so plainly; the design picture's weight is wrong."
- Held cases: 10006483 (keys D-97)

## Question 9: Is a 367-day range sent in a link refused?
- Answered 2026-12-14T18:00:09.000Z: **(a)** Yes: "Date range cannot be over one year.", for this report now.
- Note: "Built on 14 Dec 2026: the report and the My Timesheets card both refuse 367 days (366 is accepted). Engineering note E5 is out of date."
- Held cases: 10006387 (keys S9-08)

## Question 10: Do work orders with no customer stay in the report?
- Answered 2026-12-14T18:00:10.000Z: **(a)** They stay in the report with "(No company)" in Customer, as the PRD says.
- Note: "The build does this, using the shared "(No company)" label. Engineering note E6 is out of date."
- Held cases: none (keys none)

## Question 11: A part discount on one line: does it stay on that line?
- Answered 2026-12-14T18:00:11.000Z: **(b)** It stays on Line A (Line A $260.00, Line B $100.00), like a labor discount stays on its line.
- Note: "A part-line discount stays on the line its part is on, like a labor discount, so it never moves another technician's credit: Line A $260.00, Line B $100.00. S4-R15 is being reworded and a developer is changing the build. The Invoiced totals still match Sales By Customer."
- Held cases: 10006258 (keys S4-15)

## Question 12: "Clocked lines only" and work clocked by another organization's staff
- Answered 2026-12-14T18:00:12.000Z: **(a)** Yes: the line was clocked, so it stays and its Unassigned row shows; S5-R7's "no Unassigned row" covers lines nobody clocked.
- Note: "S5-R7 will be clarified. A developer is confirming the build keeps it."
- Held cases: none (keys none)

## Question 13: How is an invoiced work order reopened while its invoice stays valid?
- Answered 2026-12-14T18:00:13.000Z: **(c)** Something else (please say).
- Note: "You're right: in today's app an invoiced or paid work order can't be reopened while its invoice stays valid. Line status changes lock once a work order is invoiced, reopening only happens from Complete, and a line added to a paid work order goes on a new work order. Both rules stay as a safety net for any record already in that state, and S4-R20 now says so (PRD v23). Please don't write click steps for them: mark both cases as needing an existing record in that state, and skip them if none exists on the QA site."
- Held cases: 10006237, 10006263 (keys S3-13, S4-20)

