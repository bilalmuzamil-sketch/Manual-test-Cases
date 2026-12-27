# Findings, run 90 on sv13755 (v26.52.3-c7d8395), 27 Dec 2026
Each row: what was seen, what the requirement (PRD 1042710552 v38) says, what it is.
| # | Test | Seen | Requirement | Verdict |
|---|---|---|---|---|
| F1 | 10006254 (and 10008057, same set-up) | A "% of Labor Total" fee put on the whole work order ($40.00 on $300 + $100 labor, SS4-20038) is not in Labor Invoiced: the lines read $300.00 and $100.00. Sales By Customer shows the same $40.00 under Adjustments and Labor Invoiced $400.00 | S4-R14: whole-invoice fees and discounts are left out, "as on Sales By Customer"; S4-R20: totals equal Sales By Customer's. S4-R11 is only about LABOR-LINE fees whose line is gone | **Product right, the test's set-up is wrong** (a whole-job fee is not a labor-line fee). Question to the QA lead, no ticket |
## F2 — 10006259: flat part fee / discount counts per piece (test set-up, ask the QA lead)
2 × $50.00 part, $10.00 part discount, $5.00 part fee: the report AND the job itself (SS4-20020) read $90.00 (100 + 5×2 − 10×2). The test expects $95.00. The report agrees with the job, so no defect; the wording of the set-up needs his yes.
## F3 — My Timesheets opens on "Today", some tests expect "This month" (test wording, ask)
10006399, 10006411, 10008085, 10008086, 10008094, 10008095: data of yesterday / the whole month, or "chip still reads This month", without a step that picks This month. The page's range is Today on first opening (code default, as before the feature). PRD S11-N3 only says the last applied range stays.
## O1 — a column heading sorts only when its words are clicked (observation, no defect)
On Technician Production the words of a heading sort; the blank part of the heading and the small arrow beside it do nothing (27 Dec, TP Two Days, Date and Customer). The heading is the part all Sales reports share. The tests say "Click the … column header"; a tester clicks the words. Not filed; check Sales By Customer on production when convenient.
## F5 — 10006450: "with the ShopView logo" (test wording, ask)
The PDF shows the shop's own logo (this test shop has uploaded one). The requirement (v38, S8) names no logo. Proposed words: "with the shop's logo". Everything else in the test holds.
## F6 — 10006468: long technician names (test wording, ask)
The test says each long technician name is "cut with three dots; no name runs over the next column". On the screen the name stands in full on one line; on a technician's own row it may use the empty cells beside it (Date to WO Line are empty there), nothing is covered. Requirement S6-R17: "stay on one line with an ellipsis; the full text shows on hover". Customer and WO Line are cut and show in full on hover.
## F7 — 10006469: the labor rate name in the set-up is too long (test wording, ask)
"TP-D-42 Northern Territories heavy duty fleet rate with a long name" has 67 characters; the site answers "Name cannot be longer than 60 characters." Proposed: "TP-D-42 Northern Territories heavy duty fleet rate long".
## O2 — Expanded PDF: with long names the ELR column breaks "$100.00/hr" after the slash onto a second line (10006470). Readable, no rule broken; told to the QA lead only.

## F9 — 10006310 "A line on Completed shows Date, Work Order and every shown column": the test's step 3 says Billed Labor Rate reads "$100.00/hr"
Requirement S6-R12: "Billed Labor Rate is the line's labor rate per hour, as money." Only ELR is written as "$123.45/hr" (S8-R14). The screen shows "$100.00". Product right, test text too strict. Proposed: in step 3, "Billed Labor Rate $100.00/hr" becomes "Billed Labor Rate $100.00".

## F10 — 10006391 "The gap above the column headers matches Sales By Customer": the comparison in the test is not true
Measured 27 Dec 00:37 UTC: chips to column headers 24 px on Technician Production, 13 px on Sales By Customer (which has a line above its headers). Requirement S10-R3: "24px separates the last row of tabs and filters from the column headers." The product follows the requirement; the test's "the same as on Sales By Customer (24 px)" is wrong. Proposed: "The gap between the last row of tabs and filters and the column headers is 24 px."

## F11 — 10008084 "Totals count only the hours inside the range of a clock-in over midnight": the row shows only today's part
Clock record 26 Dec 11:00 PM → 27 Dec... (made as yesterday 11 PM to today 1 AM, location clock). My Timesheets, Date Range Today: the row reads Clock In 12:00 AM, Clock Out 01:00 AM, Total Hours 1.00; Totals 1.00; the card 1.00. Requirement S11-R5 (v38): "Only hours inside the date range count, while a row shows its whole clock-in." The page deliberately cuts a clock-in past midnight into one row per day (code of SV-7742, released v26.48.3, and SV-10701, released v26.48.1), the same as Timesheet Activities, and the same on every shop today. Totals are right. Two sources disagree, so a question (Rule 140/146), no ticket: keep one row per day and correct the requirement (my recommendation), or change the page.

## F12 — 10008079 "A technician who appears after a Lines change comes in unselected": comes back TICKED when they were listed once before
Seen 3 times with Lines (26 Dec 23:51 old build, 27 Dec 00:39 and 00:42 UTC on v26.52.3-5a5b6fa, fresh records at TP X5) and once with a tab change on the site's own records (South Dallas: open, look at Invoiced, back to Completed, tick only Andrew Burns, click Invoiced: Kelsey Chapman is ticked and in the Totals, chip "2 technicians").
Control: when the technician was never listed since the page was opened, they come in unticked (both ways). Scripts e2e/tests/17-lines-tick, 18-tab-tick; pictures tickets/lines-tick/.
Requirement v38 S5-E1: "When a technician filter is narrowed, technicians who appear after a date, Location, tab, Hours or Lines change come in deselected." The code does it on purpose ("One listed before (in any earlier scope) keeps the choice the reader made then").
Chris, 24 Dec, SV-14847 (Technician Utilization): "Unticking genuinely new technicians when the filter is narrowed is on purpose; losing the picks after clearing Location is not." So the newest word of the owner reads "new" as "never listed before". High risk of a ticket closed as expected: QUESTION, no ticket. A = keep and add "for the first time" to S5-E1 and change the test's set-up (open on Clocked lines only first); B = the requirement as written: file the defect. Recommendation: ask Chris; my own reading of S5-E1 is B, because the reader ticked one name only and gets others back.

## F13 — 10008096 "Customers that differ only in an accent are not mixed when sorted": holds, but a tester cannot make the two customers
The site refuses the second name ("Company with provided name already exists."). Both were saved when created at the same moment (27 Dec 00:53 UTC). Result with them: A to Z Jose, Jose, José, José; Z to A José, José, Jose, Jose (S7-R19 holds). Proposed: the test names the two customers that now stand on the test site ("TP-S7-28n Jose Trucking" and "TP-S7-28n José Trucking", location TP X1, technician TP-S7-28n Ana) instead of asking to create them.
## F14 — 10006407, 10006465: phone menu entry
At 390 px the three-line menu shows "Timesheets", not "My Timesheets"; it opens My Timesheets. Proposed: "Click Timesheets."

## F8 — 10006382 "Clear all filters …": the set-up has no work last month
With Date "Last month" and no work last month the Technician list is empty (only "Clear selection"), so step 17 "Click Select all to untick" cannot be done. Run 27 Dec 01:14 UTC with the work order invoiced with an invoice date of 24 Nov: every step holds.
## F15 — 10008090: 1.99 instead of 2.00
Edit Timesheet shows minutes only; the clock-in keeps its seconds. End set to 2 hours after the shown Start gives 1.99 on Timesheet Activities and on the report (both the same). Everything else holds. Proposed: "reads 1.99 or 2.00 hours" in steps 7 and 11.

### F1, second look (27 Dec 01:23 UTC, e2e/tests/25-declined-fee)
Can a tester make a LABOR-LINE fee that belongs to no line? No: when a line is deleted the app deletes its fee too, and a $40.00 labor fee on a DECLINED line is not billed (S13755-20496: job total labor $400.00, report $400.00). So S4-R11 and S4-E10 (the spread, and the cents between daily reports) have no route from the screen on this version.
Proposal: keep both tests and their expected results; ask the build verification session for two more ready records like S-19910 (made for 10006255, "cannot be made on the screens"): one invoiced job of $300 + $100 labor with a loose $40.00 labor fee, and one job of 2 x $100 labor completed on two days with a loose $25.01 labor fee.
## Early look, 27 Dec 01:49 UTC: the two Staging tests about a lost connection (10008149, 10008150) — nothing posted, they belong to Staging
On the QA site (South Dallas, Last year) with the request cut: "Something went wrong loading this report. Please try again." with Retry above the empty table, Retry brings all 23 rows and the message goes; for one technician's lines "Something went wrong loading these lines." with Retry, the other rows and Totals stay, Retry brings the lines. On test sites a real loss of the connection jumps to the "Environment Sleeping" page, so a tester must run them on Staging. Script e2e/tests/29-offline, reason 30-offline-why.
## F16 — 10006320 "Expand all on a year at one location shows within a second": the requirement has changed (v38, 26 Dec, owning PM)
S6-R18: "Expand all on a year at one location opens every technician within 1 second of the click. A loading indicator shows under a technician until their lines arrive." S6-R18a: up to 10,000 lines, every line within 10 seconds. S6-R18b: more than 10,000 lines, each technician on screen shows its first 500 lines within 10 seconds. The test still says every line within 1 second and "HOLD, question 29".
Measured 27 Dec 01:54 UTC, South Dallas, Last year (12,326 lines, 22 technicians), quiet site (e2e/tests/31-expand-time): the year shows after 3.1 s (limit 5), every technician open after 0.03 s, the lines of the technicians on screen after 5.2 s, the last technician's lines after 10.2 s. While another script loaded the site: 13.4 s, so measure on a quiet site. The product meets the new limits.

## 10006229 "Completed counts lines never marked Complete on the invoice date": the state cannot be made any more
S3-R5 covers lines never marked Complete on an invoiced job. The app refuses to invoice a job with an unfinished line, refuses to reopen a line of an invoiced job and to add one to it; every one of these takes the job's lock, so two actions at once do not help (read in the code of this version, 27 Dec). Old records: 2,442 invoiced or paid jobs of South Dallas below 100 % progress were read line by line, none has a line that is neither Complete nor Declined. Fort Worth: see RESUME. The job of 26 Dec (STW-19933, TP Two Days) stands ready with line 1 complete and line 2 not.
