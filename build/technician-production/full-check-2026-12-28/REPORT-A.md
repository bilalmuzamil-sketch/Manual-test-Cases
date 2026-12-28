# REPORT A: Technician Production, full check, 28 Dec 2026

Part: PRD Stories 1, 2, 3, 9, 10, every general section, and the "What must not change" tests. Read only: nothing was changed in TMS, Jira, Confluence, Slack, the design or git. The app was not opened.

## A. Reading coverage

| Source | Read |
|---|---|
| PRD v43, `sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md` | lines 1 to 710 of 710 |
| Tech plan v11, `sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt` | lines 1 to 2,575 of 2,575 |
| `tests-A.txt` (71 tests) | lines 1 to 2,134 of 2,134 |
| `tests-S.txt` (staging folder) | lines 1 to 849 of 849 |
| `live-tests.txt` (372 tests, 12,728 lines) | every title; every test searched by script; read in full about 60 tests of other letters that touch my codes. NOT read in full: the rest (the other letters' parts) |
| PO answers, `po-answers-2026-12-14` to `-28` (7 files) and `PRD-VALIDATION-ANSWER-LEDGER.md` | all |
| `PATH-MAP.md`, `staging-records-2026-12-14/FINDINGS.md`, `staging-before-2026-12-14/BEFORE-STATE.md` | all but the last lines of the two staging notes |
| `DESIGN-DIVERGENCE-REGISTER.json`, `PROJECT-STATE.md` | read, small parts cut by the output limit |
| `TICKET-LEDGER.json` | start and end only |
| `authoring/tp_lib.py` | lines 1 to 130 (requirement names and the not-by-hand list) |
| Design boards (words): Main, find-report-open, overview-default, overview-info, tabs-dates, tabs-money, edge-deleted, edge-empty, edge-link-location, edge-load-failed, edge-permission, edge-too-many-reports, dark-overview, dark-expand, dark-filters | all words. Pictures opened: o_default, g_empty, g_empty_filtered, g_no_locations, td_completed, td_invoiced, g_busy_report, g_load_failed, d_overview. The other pictures were not opened by me |
| `APP-ACTIONS-PLAYBOOK.md` | searched only (reverse an invoice, dark mode, deactivate) |

Arithmetic: every figure of my 71 tests was recalculated. No wrong figure found. No title over 80 characters or with a semicolon among ours (only 10008171, 84 characters). Every test has one result per step.

## B. Findings (38: 9 UNRUNNABLE, 4 WRONG, 5 GAP, 10 PARTLY, 9 WORDING, 1 QUESTION)

| id | Kind | Test(s) | Source sentence | What is wrong | Exact fix |
|---|---|---|---|---|---|
| A-01 | UNRUNNABLE | 10006203 [S1-07], 10006207 [S2-02], 10006208 [S2-03], 10006209 [S2-04], 10006210 [S2-05], 10006211 [S2-06], 10006212 [S2-07], 10006213 [S2-08], 10006214 [S2-09], 10006215 [S2-10], 10006216 [S2-11], 10006217 [S2-12], 10006218 [S2-13], 10006219 [S2-14], 10006220 [S2-15], 10006221 [S2-16], 10006222 [S2-17], 10006223 [S2-18], 10006224 [S2-19], 10008061 [S2-20], 10006226 [S3-02], 10006227 [S3-03], 10006228 [S3-04], 10006229 [S3-05], 10006230 [S3-06], 10006231 [S3-07], 10006232 [S3-08], 10006233 [S3-09], 10006234 [S3-10], 10006235 [S3-11], 10006236 [S3-12], 10006238 [S3-14], 10006239 [S3-15], 10006240 [S3-16], 10006242 [S3-18], 10006243 [S3-19], 10006380 [S9-01], 10006381 [S9-02], 10006382 [S9-03], 10006383 [S9-04], 10006384 [S9-05], 10006385 [S9-06], 10006386 [S9-07], 10006387 [S9-08], 10006388 [S9-09], 10008065 [S9-10], 10006389 [S10-01], 10006390 [S10-02], 10006391 [S10-03], 10006392 [S10-04], 10006393 [S10-05], 10006394 [S10-06], 10006415 [INV-01], 10006421 [INV-07], 10006422 [INV-08], 10006423 [INV-09], 10006424 [INV-10], 10006425 [INV-11] | S3-R1: "The tab last shown in this browser is selected; Completed the first time". S7-R22 (test S7-25): column choice, sort and tab are remembered. | These tests expect "opens on the Completed tab" (or Completed figures) at step 2, but nothing in the preconditions makes that true. After any test that ends on Invoiced (54 in the suite, 17 of mine by script), the next one opens on Invoiced: step 2 fails although the app is right. Example: S3-03 then S3-04. The same for a remembered sort (S2-05 and S2-07 need the first header click to sort high to low) and remembered columns (S2-09, S2-16 "Turn on Jobs"; S2-14, S2-15, S2-19 need Labor Delta and ELR shown). Tests that only expect a row (S2-02, S2-03, S2-10 …) fail the same way: their lines are not invoiced, so on Invoiced there is no row. In the whole suite at least 276 tests have this expectation and only S2-01, S5-02, S5-23, D-02, D-04 and S11-29 say something about it (script count, by wording). | Add one precondition line to each: "Technician Production was last left on the Completed tab, sorted by Technician A to Z, with Column Selection on its default (Jobs and Billed Labor Rate off, every other column on)." It is one line, the same everywhere, and stays true to S3-R1. |
| A-02 | WRONG | 10006198 [S1-02] | Rollout: "Available on release to every shop, for every user with 'Page Access → Reports', with no feature flag." Chris Ward, answer 27, 28 Dec 2026: no on/off switch. | The precondition says "Have a developer switch Technician Production on for this new organization: a new organization starts with it off, and the report does not show there until it is on." Out of date; it contradicts S1-09 (10006205), which expects the report in a new shop with nothing switched on. It also hides the failure S1-09 looks for. | Delete that whole precondition line. Nothing else changes. (It is the only live test that still has it.) |
| A-03 | GAP | none; nearest: 10006416 [INV-02], 10006417 [INV-03], 10006418 [INV-04], 10006419 [INV-05], 10006420 [INV-06] | Section 1: "No other report changes, except that the Reports menu groups the technician reports together." | Before-and-after tests exist only for Technician Efficiency, Sales By Customer, Technician Utilization, Sales By Representative and Timesheet Activities. No test fails if Sales, Advisor Analysis, Shop Efficiency, Work In Progress or Internal Work Orders change, or A/R and A/P aging, Parts Velocity and the other reports. The risk is real: tech plan v11 modifies code other reports use ("Shared pinned row and header row; the other reports that use them keep their behavior"; useFilterUrlSync.ts and useReportFilters.ts; the page header "used on every page"), and PRD S6-R3 names the A/R and A/P aging reports as having the same pinned row. TIME-CRITICAL: the "before" pictures can only be taken while staging does not have the feature. | Take "before" pictures on staging now (Staging Heavy Duty - 9919, November 1 to 30, 2026, America/Edmonton) and add tests in "To be Run On Staging" copied from INV-02, one per report. Titles: "Sales shows the same figures once the feature is on staging"; the same for "Advisor Analysis", "Shop Efficiency", "Work In Progress" and "A/R Aging Detail" (minimum: these five). For A/R Aging Detail add: Step: "Expand a customer and scroll its rows." Expected: "The customer's row stays pinned under the column headers, as in the attached picture." Steps otherwise as INV-02: open Reports / open the report / set the date / compare with the pictures; expected: "Its rows, figures and totals match the attached pictures, row for row." Reports that show today's balance (Work In Progress, aging) need the before and after taken the same day or an as-of date. |
| A-04 | GAP | none; nearest: 10006214 [S2-09], 10006221 [S2-16], 10006314 [S6-11] | Column table: "Jobs \| Distinct work orders among the technician's lines \| Whole number". Terminology: "The Jobs column counts distinct work orders." | Every test with a Jobs figure uses one line on one work order per technician (1 = 1). An app that counts lines instead of work orders passes all of them. S2-16 catches it only on Totals across technicians. | New test (folder Story 2). Title: "Jobs counts a work order once even when it has two lines". Preconditions: role 'Page Access → Reports'; technician "TP-S2-21 Ana"; work order 1 with two approved lines, each Estimated time 1.00 hours, labor $100.00, no parts; work order 2 with one such line; Ana clocked exactly 1.00 hour into each line today, no overlap; all three lines marked Complete today; the line of A-01. Steps: 1 Click Reports in the top menu. 2 Click Technician Production in the Performance group. 3 Click Column Selection. 4 Turn on Jobs. 5 Press Escape to close the panel. Expected: Step 1 the Reports menu opens. Step 2 the report opens on the Completed tab. Step 3 the list opens. Step 4 Jobs is checked. Step 5 TP-S2-21 Ana's Jobs reads 2, not 3: two of the three lines are on the same work order. Estimated Hrs reads 3.00. |
| A-05 | GAP | none; nearest: 10006238 [S3-14] | S3-R11: "Only a work order's latest non-void invoice by invoice date counts, on either tab: that invoice's date and amounts." S3-R12: "A void invoice never counts". | Reversing an invoice, correcting the line and invoicing again is the ordinary way to get a second invoice. No live test does it ("Reverse" appears only in S3-14, which stops after the reversal). S3-13 (HOLD) is two non-void invoices, another case. A report that kept the first amount or counted both would pass. | New test (folder Story 3). Title: "A work order reversed and invoiced again counts only the new invoice". Preconditions: role 'Page Access → Reports'; "TP-S3-20 Ana"; work order 1 with "TP-S3-20 Line 1", Estimated time 1.00 hours, labor $100.00, no parts; Ana clocked exactly 1.00 hour into it today; marked Complete and invoiced today; then the invoice was reversed (Reverse in the invoice's three-dot menu), the line set back to Authorized, its labor changed to $160.00, marked Complete again and the work order invoiced again today. Steps: 1 Click Reports in the top menu. 2 Click Technician Production in the Performance group. 3 Click the Invoiced tab. 4 Click the chevron on the TP-S3-20 Ana row. Expected: Step 1 the Reports menu opens. Step 2 on Completed, Ana reads Labor Earned $160.00 and Estimated Hrs 1.00. Step 3 on Invoiced, Ana reads Labor Invoiced $160.00, not $100.00 and not $260.00. Step 4 "TP-S3-20 Line 1" is listed once. |
| A-06 | GAP | none; nearest: 10006321 [S6-18], 10008071 [S6-33] | Permissions (section 4): "Labor, parts, rates and Subtotal show to every user who can open the report, as on Sales By Customer; 'See Financial Data' and 'Invoicing & Payments → View' govern only the invoice link (S6-R15)". | S6-18 and S6-33 sign in without those permissions but check only that the invoice number is plain text. If the app hid the dollars from that user, no test would fail. (Multi-location 7-R23 will change this later: "Once multi-location is switched on"; not yet.) | New test (folder Story 2). Title: "Labor, parts and rates show without See Financial Data". Preconditions: role with 'Page Access → Reports' but not 'See Financial Data' and not 'Invoicing & payments → View'; "TP-S2-22 Ana"; one approved line, Estimated time 1.00 hours at a labor rate of $100.00 per hour (labor $100.00), parts $20.00; Ana clocked exactly 1.00 hour today; marked Complete today; the line of A-01. Steps: 1 Click Reports in the top menu. 2 Click Technician Production in the Performance group. 3 Click Column Selection. 4 Turn on Billed Labor Rate. 5 Press Escape to close the panel. 6 Click the chevron on the TP-S2-22 Ana row. Expected: Step 1 the menu opens. Step 2 Ana reads ELR $100.00/hr, Labor Earned $100.00, Parts Earned $20.00, Subtotal $120.00. Step 3 the list opens. Step 4 it is checked. Step 5 the column shows. Step 6 her line shows the same Labor Earned, Parts Earned and Subtotal and its Billed Labor Rate. |
| A-07 | GAP | none; nearest: 10006421 [INV-07], 10006422 [INV-08], 10006262 [S4-19] | Section 2, Sales By Customer: "Labor Delta has the same definition (billed hours minus clocked hours)." Section 4: "it matches Sales By Customer's Labor Delta, except for time clocked on no-charge lines (S4-R21)". | No live test compares Labor Delta with Sales By Customer. S4-19 compares labor and parts only. | New test (folder What must not change). Title: "Labor Delta matches Sales By Customer for the same work". Preconditions: "TP-INV-12 Ana"; customer "TP-INV-12 Customer", used only here; work order 1 with Line 1 (Estimated time 3.00 hours, labor $300.00) that Ana clocked for exactly 2.50 hours today, and Line 2 (Estimated time 1.00 hours, labor $100.00) assigned to Ana that nobody clocked; both Complete and invoiced today. Steps: 1 Click Reports in the top menu. 2 Click Technician Production in the Performance group. 3 Click the Invoiced tab. 4 Click the Date chip. 5 Click "Today". 6 Click Reports in the top menu. 7 Click Sales By Customer. 8 Set its date to "Today". Expected: 1 menu opens. 2 report opens. 3 Invoiced shows. 4 Date panel opens. 5 Ana's Labor Delta reads +1.50 (4.00 - 2.50). 6 menu opens. 7 Sales By Customer opens. 8 the TP-INV-12 Customer row reads Labor Delta +1.50. |
| A-08 | WRONG | 10006385 [S9-06] | S9-R5: "A top-right location switch keeps the tab, every filter and the Location selection." S9-R6: "a technician the user deselected stays deselected whenever listed again". | Step 6 expects "The report shows TP-S9-6 Location-B" and step 7 "The report shows TP-S9-6 Location-A". By S9-R5 the Location chip stays on Location-A through both switches, so the report never shows Location-B. S9-05 expects exactly that, so the two contradict. The last run (27 Dec) passed step 6 on the name at the top right, not on the report. Also missing: which location is active at the start. | Precondition, add: "TP-S9-6 Location-A is the active location when you start." Step 6 expected, new: "The name at the top right shows TP-S9-6 Location-B. The Location chip still reads TP-S9-6 Location-A, and only the TP-S9-6 Ana row and Totals show." Step 7 expected, new: "The name at the top right shows TP-S9-6 Location-A. The report shows the same rows." To test "whenever listed again", add after step 7: Click the Date chip / Click "Yesterday" (add to the preconditions: neither technician has finished work yesterday; both leave the list) / Click the Date chip / Click "Today" / Click the Technician chip; expected last: "TP-S9-6 Ben is listed and still not selected; TP-S9-6 Ana is selected." |
| A-09 | WRONG | 10006262 [S4-19] | Section 2: "on the Invoiced tab, labor and parts equal Sales By Customer's for the same dates and locations, to the cent". S2-R1: the report opens with Date "This month". | Test of letter B, found through the relation sentence of my part. Sales By Customer is set to "Today" but no step sets Technician Production's date; it opens on "This month". Totals of a month are compared with a day: a false failure on any location with other work this month (a pass proves nothing on the 1st). | After step 6 add: 7 Click the Date chip. 8 Click "Today". Expected: Step 6 "The Invoiced tab shows." Step 7 "The Date panel opens." Step 8: the two totals sentences now under step 6. |
| A-10 | UNRUNNABLE | 10006238 [S3-14] | S3-R12: "a work order whose only invoice is void is not on the Invoiced tab; on Completed, only its lines marked Complete with a completion date count." | The set-up needs Line 2 "never marked Complete" on a work order that "was invoiced today". A work order with an unfinished line cannot be invoiced: staging refused with "Work order is not complete." (staging-records-2026-12-14/FINDINGS.md), and S3-05 itself says such a job cannot be made on the screens any more. | Old: "...and "TP-S3-14 Line 2" (Estimated time 2.00 hours, labor $200.00) never marked Complete." New: "...and "TP-S3-14 Line 2" (Estimated time 2.00 hours, labor $200.00), both marked Complete today." After the Reverse line add: "After the reversal, "TP-S3-14 Line 2" was set back to Authorized (click the line, Status, Save & Close)." Step 3 expected, new: "On Completed only "TP-S3-14 Line 1" is listed; "TP-S3-14 Line 2", no longer Complete, is not." This also covers a reopened line left open (S3-N3). Note: Reverse deletes the invoice; it leaves no void one (playbook), so the word "voided" should read "reversed". A true void invoice stays NOT BY HAND. |
| A-11 | WRONG | 10006222 [S2-17] | S2-R13: "A year at one location (about 8,600 lines, section 6) loads within 5 seconds." | Loading starts at the click on "Last year" (S9-07 and S3-06 both show it applies at once), but the stopwatch starts one step later, at Escape. The time measured is too short, so a slow load can pass. Also, the example location has 12,326 lines, 43% over the PRD's size: over 5 seconds there does not break the sentence, and the test says it does. | Precondition: "Use a location with about 8,600 counted lines last year (if you use a bigger one, such as South Dallas Service Center with 12,326, write its size in the result; over 5 seconds there is reported, not failed)." Steps: 4 "Start the stopwatch and click "Last year" at the same moment." 5 delete (the panel need not be closed). Step 4 expected: "Within 5 seconds the table shows last year's technician rows and Totals row." |
| A-12 | UNRUNNABLE | 10006388 [S9-09] | S9-E1: "A line reopened and completed again moves to its new completion date." S2-R1: Date "This month". | The line is finished yesterday and read on "This month". On the 1st of a month yesterday is last month: step 3 finds no TP-S9-9 Ana row. | Add to the preconditions: "Do not run this on the first day of a month." Everything else stays. |
| A-13 | UNRUNNABLE | 10006386 [S9-07] | S9-R7: "While the report loads, the previous rows stay on screen until the new ones arrive." | "This month's rows stay on screen" needs rows this month. The precondition asks only for "about a year of work". The locations with a year of work hold copied 2025 data; the design board says so: "The sample data ends in 2025, so This month is empty here." With an empty month the test shows nothing. | Precondition, new: "Use a location with about a year of work last year and at least one technician row on Date "This month"; if there is none, finish one clocked line there today." |
| A-14 | UNRUNNABLE | 10006241 [S3-17] | S3-N3: "A line that is neither marked Complete nor on an Invoiced or Paid work order is not counted on Completed." | Step 3 clicks the chevron of the TP-S3-17 Ana row, which by step 2 must not exist (she has no other work). Step 2's result is an "If ... shows" sentence. | Delete step 3 and its result. Step 2 expected, new: "The report opens on Completed. There is no TP-S3-17 Ana row: her only line is not finished and its work order is not invoiced." |
| A-15 | UNRUNNABLE | 10008171 [OTHER] | Rollout: "with no feature flag". Key decision: the hours column is "Estimated Hrs"/"Tech Hrs". | 10008171 is automation's own test (created by user 2 on 28 Dec), not ours. Precondition "The organization has the TechnicianProduction feature flag on" is out of date; "Billed Hours are 1.00" is not a name in the report ("Estimated Hrs"); title 84 characters; a hand tester does not know what "the fixture location" is. Opening, Totals and Unassigned are already in S1-05, S2-04 and S2-13. | Report to its owner only (another person's test): drop the flag line, say "Estimated Hrs", shorten the title, and mark it so that hand testers skip it. |
| A-16 | PARTLY | 10006354 [S7-25], 10006206 [S2-01], 10006235 [S3-11] | S2-R1: "Opened from the Reports menu, the report shows the tab this browser last showed ..., Date "This month", Hours "Estimated time", Lines "All lines", every technician and labor rate selected, and the active location." | S2-01 checks the defaults on a first visit. After the filters were changed, only the Date is proven to go back (S7-25, step 12). Nothing fails if Hours, Lines, Technician, Labor Rate or Location stay changed on reopening from the menu, which would silently give wrong pay figures. | S7-25: sign in with 'Work orders → View mode → Full View' at two locations, and after "Click "Last month"." add: Click the Hours chip / Click "Tech time" / Click the Lines chip / Click "Clocked lines only" / Click the Technician chip / Click "Select all" to untick every technician / Press Escape / Click the Labor Rate chip / Click "Select all" to untick every labor rate / Press Escape / Click the Location chip / Click "Select all" / Press Escape. Last expected, new: "Date is back on "This month", Hours on "Estimated time", Lines on "All lines", every technician and labor rate is selected, and Location is only the active location." (Or a separate test with the title "Reopened from the menu, every filter is back on its default".) |
| A-17 | PARTLY | 10006384 [S9-05] | S9-R5: "A top-right location switch keeps the tab, every filter and the Location selection." | Only the tab, Date and Location are changed before the switch. Hours, Lines and Labor Rate stay on their defaults, so a reset of any of the three passes (Technician is proven by S9-06, step 8). "Every filter" is in the title. The set-up does not say TP-S9-5 Location-A is active at the start. | Precondition, add: "TP-S9-5 Location-A is the active location when you start." Before the switch add: Click the Hours chip / Click "Tech time" / Click the Lines chip / Click "Clocked lines only" / Click the Labor Rate chip / Untick "No labor rate" / Press Escape to close the panel. Last expected, new: "The report stays on Invoiced, Last month, Tech time, Clocked lines only, with "No labor rate" unticked and both locations selected." |
| A-18 | PARTLY | 10006380 [S9-01], 10006381 [S9-02], 10008054 [S5-38], 10008055 [S5-39] | S9-R2: "The empty state shows "Clear all filters" when Lines, Technician, Labor Rate or Location differs from its default." | The button is checked for Technician (S9-01, D-30) and Location (S5-38). S5-39 clears every labor rate but does not check the button. Lines is never tried alone. That Hours alone does not bring the button is not checked either. | S5-39 (another letter's test), step 5 expected, add: "A "Clear all filters" button shows." S9-02, add steps 8 to 12 on the same empty month (sign in with Full View): 8 Click the Hours chip. 9 Click "Tech time". 10 Click the Lines chip. 11 Click "Clocked lines only". Expected: 8 panel opens. 9 "Still no "Clear all filters" button." 10 panel opens. 11 "The "Clear all filters" button now shows." Title, new: "Clear all filters does not show when only Date or Hours differs". |
| A-19 | PARTLY | 10006227 [S3-03], 10006230 [S3-06], 10008077 [S5-43], 10008052 [S5-37] | S3-R3: "Invoiced counts the lines of work orders whose status is Invoiced or Paid, dated by the invoice date." | S5-43 proves the counting (finished last month, invoiced this month, listed on Invoiced). The Date shown is checked only where completion and invoice are the same day (S3-03, S5-37), so an Invoiced tab that shows the completion date passes. The design shows the difference: "Oct 08 2025" on Completed, "Oct 09 2025, the invoice date" on Invoiced (board tabs-dates). | S3-06 already has the record (finished yesterday, invoiced today). Add: 8 Click the Invoiced tab. 9 Click the chevron on the TP-S3-6 Ana row (if it is closed). Expected 8: "TP-S3-6 Ana reads Labor Invoiced $100.00." 9: ""TP-S3-6 Line 1" is dated today, the invoice date." Then 10 Click the Date chip. 11 Click "Yesterday". Expected 11: "There is no TP-S3-6 Ana row on Invoiced." |
| A-20 | PARTLY | 10006233 [S3-09] | S3-R9a: "Switching tabs is remembered in this browser at once; so is the tab a link opens on, including Completed for a link that carries other filters but no tab". | S3-10 proves it for a link without a tab (Completed). For a link that names Invoiced, S3-09 stops when the link opens; nothing proves that Invoiced is now the remembered tab. | S3-09, add: 8 Click Reports in the top menu. 9 Click Technician Production in the Performance group. Expected 8 "The Reports menu opens." 9 "The report opens on the Invoiced tab: the tab the link opened on is now the remembered one." |
| A-21 | PARTLY | 10006239 [S3-15] | S3-N1: "A declined line never counts on either tab: no hours, no clocked time, no labor and no parts, even on an invoiced work order and even when someone clocked it." | The declined line has no parts, so "no parts" is not tested. A report that counts a declined line's parts passes. | Precondition: "TP-S3-15 Line 2" declined (Estimated time 3.00 hours, labor $300.00 and parts $50.00). Step 3 expected, add "and Parts Earned $0.00". Step 4 expected, add "and Parts Invoiced $0.00". |
| A-22 | PARTLY | 10006216 [S2-11] | Column table: "Clocked Hrs \| Time the technician clocked on the lines \| 2 decimals, no thousands separator". | Only Estimated Hrs is tried at 1,000 or more (1234.50). Clocked Hrs is a different column, and the My Timesheets card does use a comma (D-101: "1,668.56"), so a mix-up is likely. Technicians over 1,000 clocked hours a year are normal (design: 1666.71). | New test (folder Story 2), no data to make. Title: "Clocked Hrs of 1,000 or more show no thousands separator". Precondition: "Use a location where one technician clocked more than 1,000 hours last year (for example South Dallas Service Center; check its Clocked Hrs column first)." Steps: 1 Click Reports in the top menu. 2 Click Technician Production in the Performance group. 3 Click the Date chip. 4 Click "Last year". Expected: 1 menu opens. 2 report opens on Completed. 3 Date panel opens. 4 every Clocked Hrs figure of 1,000 or more, on technician rows and on Totals, has two decimals and no comma (for example 1666.71). |
| A-23 | PARTLY | 10006424 [INV-10], 10006425 [INV-11] | Section 2: "Estimated Hrs come from the same work order line estimate as Sales, Sales By Customer, Technician Efficiency, Service Advisor Analysis and Shop Billing Efficiency." and "Shop Billing Efficiency and Technician Utilization: they count clock time by the day it was clocked, including shop time." | INV-11 compares only Technician Efficiency, one of five reports; INV-10 compares only Technician Utilization, one of two. Low risk: these say how the other reports already work, and A-03 would catch a change in them. | Lowest cost: INV-11, add steps to open Sales By Customer on "Today" (after invoicing work order 1) and expect Estimated hours 2.50 on the TP-INV-11 Customer row. INV-10: add the same check on Shop Efficiency for yesterday. Or record both as accepted. |
| A-24 | PARTLY | 10006415 [INV-01] | Section 1: "Both are read only: they change no work order, invoice, timesheet or pay setting." | Work order, invoice and clock record are compared; "pay setting" is not. Step 6 is two clicks. | Precondition, add to the screenshots: "and TP-INV-1 Ana's staff record (Settings → Staff)". Step 6 becomes: 6 Click Reports in the top menu. 7 Click Timesheet Activities. 8 Open TP-INV-1 Ana's staff record. Expected 8: "It matches the screenshot." |
| A-25 | PARTLY | 10008061 [S2-20] | Column table, ELR: "negatives (-$45.00)/hr; empty-value dash when Clocked Hrs is 0.00". | No test shows ELR when labor is $0.00 and time was clocked. The dash belongs only to Clocked Hrs 0.00, so it should read $0.00/hr; a dash here is an easy mistake. Low. | S2-20 already has the data (Ana: no labor, 1.00 hour clocked). Step 7 expected, add: "TP-S2-20 Ana's ELR reads $0.00/hr, not the long dash: she clocked 1.00 hour." |
| A-26 | UNRUNNABLE | 10006391 [S10-03] | S10-R3: "24px separates the last row of tabs and filters from the column headers." | The tester is told the gap "is 24 px" but not how to measure it. | Precondition, add: "Browser zoom is 100%." Add step 3: "Take a screenshot of the report and measure, in an image editor, from the bottom edge of the last row of chips to the top edge of the column header row." Expected 3: "The distance is 24 pixels (48 on a screen that doubles pixels)." Move the sentence out of step 2. |
| A-27 | UNRUNNABLE | 10006422 [INV-08] | Section 2: "ELR has the same definition (labor per clocked hour). Service Advisor Analysis leaves out work orders with no advisor, so its totals are lower." | Advisor Analysis shows one figure per advisor for the whole period. If the advisor has any other work, the row does not read $200.00/hr. No step sets its dates. "with a service advisor set" is attached to the line; an advisor belongs to the work order. | Precondition, old: "...no parts, with a service advisor set." New: "...no parts. Its service advisor is "TP-INV-8 Advisor", a staff member made for this test who is on no other work order." Add steps on both reports: Click the Date chip / Click "Today" (on Advisor Analysis: "Set its date to "Today""). Last expected, new: "The TP-INV-8 Advisor row reads ELR $200.00/hr, the same as TP-INV-8 Ana." |
| A-28 | UNRUNNABLE | 10006423 [INV-09] | Section 2: "Sales subtracts credit memos and its Subtotal includes shop supplies and adjustments. This report excludes credits, and its Subtotal is labor plus parts only." | Step 5 gives no figures to check ("shows this work with the $40.00 credit taken off and the $15.00 of shop supplies"), no step sets Sales to today although it says "Sales for today", and it asks the tester to judge Technician Production while Sales is on screen. | Add step 6: Set its date to "Today". Expected 5 "Sales opens." Expected 6: "For work order 1, Sales counts $415.00 (labor $300.00 + parts $100.00 + shop supplies $15.00) and takes off the $40.00 credit, which leaves $375.00. Technician Production showed $400.00." Name the Sales columns after looking at the report once; I did not open the app, so I do not name them here. |
| A-29 | WORDING | 10006421 [INV-07], 10006425 [INV-11] | Section 2, Technician Efficiency: "matches Technician Efficiency's hours per technician to within 0.01 h per line". | The last step says "with the same dates and its Completed choice", but no step sets them: two hidden actions in an expected result. | Add steps before the check: "Click the Completed tab." and "Set its date to "This month"." Expected of the last one: the figures now under step 8 (INV-07) and step 4 (INV-11). |
| A-30 | WORDING | 10006240 [S3-16] | S3-N2: "A part sale never counts on either tab." | "No row carries the $500.00 part sale, not even Unassigned" cannot be judged: rows show sums, and Unassigned may hold other work. | Before opening the report the tester needs a fixed point. Step 2 expected, keep only Ana's $20.00. Add 3 Click the chevron on the Unassigned row (skip if there is none), expected: "No line of TP-S3-16 Customer is listed." Then the Invoiced tab and the same check on Unassigned. |
| A-31 | WORDING | 10006229 [S3-05] | S3-R5: "Completed also counts every other line of an Invoiced or Paid work order on its invoice date." | The test is right and its record is the only one possible. But no step brings May 2026 into the calendar (it opens on the current month; S7-22 and S9-08 have such a step), and the technician Donna Wilson appears only in step 7. Its reference S3-E1 is not proven by it (that is S3-06). | Add before "Click May 15, 2026": "With the arrows beside the month and the year, show May 2026 in the calendar." Expected: "The calendar shows May 2026." Precondition, add: "The technician of both lines is Donna Wilson." Remove S3-E1 from its references. |
| A-32 | WORDING | 10006392 [S10-04], 10006393 [S10-05] | S10-R4: "In dark mode the page, toolbar, column headers and rows all take the app's dark background"; S10-R5. | "Switch the app to dark mode" and "in dark mode" do not say where. The switch is in the menu under the name at the top right. | S10-05 step 3 becomes: 3 "Click your name at the top right." 4 "Click "Dark"." Expected 3 "The menu opens." 4: the present step 3 result. S10-04 (and D-32, D-33, D-34, D-37, D-99), precondition: "in dark mode (your name at the top right → Dark)". |
| A-33 | WORDING | 10006395 [S10-07] | S10-N1: "Below 1024px wide, the filters show as the mobile chip row under the tabs; no other mobile layout is provided." | "The mobile chip row" is not a thing a tester can recognise; no description, no picture. The tech plan gives the visible difference: it "scrolls", while the desktop chips wrap (S5-E3). | Step 4 expected, new: "The filter chips sit in one row under the tabs; the row can be swiped or scrolled sideways and does not wrap onto a second line. The table keeps its columns and scrolls sideways as on a desktop." |
| A-34 | WORDING | 10006206 [S2-01] | S5-N3: "A user with access to one location does not see the Location chip." | "at the test location, which has more than one location in the organization": the chip depends on how many locations the user can open, not on the organization. A user with one location finds no chip and fails step 2. | New: "Sign in as a user whose role has 'Page Access → Reports' and 'Work orders → View mode → Full View' and who can open at least two locations, at the test location." |
| A-35 | WORDING | 10006218 [S2-13], 10006219 [S2-14], 10006220 [S2-15], 10006221 [S2-16], 10006382 [S9-03], 10006385 [S9-06] | S5-R12 and S5-R10 (Technician and Labor Rate lists). | "leave only ... selected (clear every other technician)" hides many clicks in one step (32 on the QA site: 33 technicians were listed on 27 Dec). S2-20 shows the short way. | Replace by one-action steps as in S2-20: "Click "Select all" to untick every technician." / "Tick TP-S2-13 Ana." / "Tick TP-S2-13 Ben." with "No technician is selected." / "TP-S2-13 Ana is selected." / "Only the two are selected." The same wording is in about 25 other tests of the suite. |
| A-36 | WORDING | 10008061 [S2-20] | S2-R10: "Totals hours and money columns are the sums of the shown rows." Section 4: "Credits are not included on either tab." | Title "A credited part is taken off the Totals row", but the set-up is a part discount bigger than the part, and the report leaves credits out (S3-R10). The title reads as the opposite of S3-12. | Title, new: "Negative parts are taken off the Totals row". |
| A-37 | WORDING | 10006213 [S2-08] | S2-R7: "A deactivated technician shows under their own name, like any other technician." | The set-up says the staff record "was deactivated (not deleted)" with no path; for deleting, S2-06 and S2-07 give one. | Old: "TP-S2-8 Ana's staff record was deactivated (not deleted)." New: "...was deactivated, not deleted (Settings → Staff → TP-S2-8 Ana, turn her active switch off)." Check the label on the screen; I did not open the app. |
| A-38 | QUESTION | 10008150 [S9-11] | Story 9 error handling: "If the report cannot load because of a server error, the app's standard error toast shows ... Above the table, "Something went wrong loading this report. Please try again." shows with a "Retry" button." | S9-11 turns the internet off. The PRD gives the message only for a server error; a tester cannot make one. If the app says something else when the connection is lost, the test fails without a source sentence to stand on. It matters because a lost connection is what a user really meets. | Ask Chris Ward: "When the connection is lost while Technician Production loads, should the same message and Retry show as for a server error?" Recommended answer: yes. Keep the test; add the answer as its source. (If yes, the same holds for S6-42 and S6-45.) |

Looked at and rejected as findings: deleted and reopened lines (S4-47 to S4-52 HOLD, reason still valid on 28 Dec: waiting for the version with the change); staleness up to 30 seconds (S9-E1 allows it, tests wait); time zones (S5-37, S6-30 cover both tabs); quick clicking between tabs (S9-10); long and special names (D-41, D-42); a link over 366 days (S9-08); one location only (S5-N3, Story 5).

## C. Coverage, statement by statement

"COVERED" with a finding id in brackets: the statement is proven once that test problem is fixed.

| Code | Statement | Verdict |
|---|---|---|
| Section 1 | Shows each technician's hours, labor and parts dollars, with every line behind | COVERED S2-09 step 5, S3-04 step 3 |
| Section 1 (RO) | Changes no work order, invoice or timesheet | COVERED INV-01 steps 5, 6 |
| Section 1 (RO) | Changes no pay setting | PARTLY A-24 |
| Section 1 (NO-OTHER) | Technician Efficiency, Sales By Customer, Technician Utilization, Sales By Representative, Timesheet Activities do not change | COVERED INV-02 to INV-06 (staging, after deployment) |
| Section 1 (NO-OTHER) | Every other report does not change | GAP A-03 |
| Section 1 | The menu groups the technician reports together | COVERED S1-01 step 1 |
| Section 1 | Deleting a technician takes them off unfinished lines, keeps finished ones | Story 4, other letter (S4-E4 to S4-E5c) |
| Section 2 | One row per technician, Unassigned first, Deleted technician, Totals | COVERED S2-02, S2-05, S2-07, S2-13 |
| Section 2 | Work orders only; no part sales, internal, no-charge, declined | COVERED S3-15, S3-16, S3-18, S3-19 (see A-21, A-30) |
| Section 2 | Two tabs, Completed the default | COVERED S2-01 step 2, S3-01 step 2 |
| Section 2 REL-SBC | Labor and parts equal Sales By Customer to the cent | PARTLY S4-19 step 6, wrong dates: A-09 |
| Section 2 REL-SBC | Labor Delta has the same definition | GAP A-07 |
| Section 2 REL-TE | Tech time + Clocked lines only matches Technician Efficiency | COVERED INV-07 step 8 (A-29) |
| Section 2 REL-TE | Defaults to Estimated time, includes unclocked lines, no percentage | COVERED S2-01, S2-19, S7-01 (header list) |
| Section 2 REL-SALES | Sales subtracts credits, includes supplies; this report does not | PARTLY this side S3-12 and INV-09 step 3; Sales side not judgeable A-28 |
| Section 2 REL-SAA | ELR has the same definition | PARTLY INV-08, not runnable as written: A-27 |
| Section 2 REL-SBE | Technician Utilization dates clock time by the day clocked, with shop time | COVERED INV-10 steps 3, 9 |
| Section 2 REL-SBE | Shop Billing Efficiency the same | PARTLY A-23 |
| Section 2 REL-EST | Estimated Hrs same estimate as Technician Efficiency | COVERED INV-11 step 4 (A-29) |
| Section 2 REL-EST | ... as Sales, Sales By Customer, Service Advisor Analysis, Shop Billing Efficiency | PARTLY A-23 |
| Section 2 AH | Nothing goes to AccountingHub or QuickBooks | NOT BY HAND: absence of a message; nothing to see on a screen |
| Rollout ROLL-ALL | Every shop, no feature flag | COVERED S1-09 step 2 (S1-02 contradicts it: A-02) |
| Rollout ROLL-ALL | Every user with 'Page Access → Reports' | COVERED S1-05, S1-08 |
| Rollout ROLL-NOMIG | Nothing to migrate | NOT BY HAND: a statement about the release, not a behaviour (old lines do show: S3-05) |
| Out of scope | No efficiency percentage; no Credits or Net column | COVERED S7-01 (header list), S3-12 step 3 |
| Out of scope | Shop supplies not in Subtotal | COVERED INV-09 step 3 ($400.00, not $415.00) |
| Out of scope | Pay calculation, warranty comebacks, pay-period lock, proficiency, labor type filter | No behaviour to test; no such column (S7-01) |
| Out of scope | Internal shop time not counted | COVERED INV-10 step 3 (2.00, not 3.00) |
| Out of scope | Hours column not renamed | COVERED S3-07 step 3 |
| Out of scope | No phone layout | COVERED S10-07 step 4 (A-33) |
| Section 4 Permissions | Viewing and exporting governed by 'Page Access → Reports' | COVERED S1-08 step 3 |
| Section 4 Permissions | Labor, parts, rates and Subtotal show to every user who can open the report | GAP A-06 |
| Section 4 Permissions | Tech time needs Full View; links need Work Orders → View etc. | Stories 5 and 6: S5-07, S6-18, S6-20, S6-33, S6-34 |
| Section 4 Permissions | With multi-location on, money needs 'See Financial Data' | NOT TESTABLE YET: multi-location is not switched on |
| Section 4 KD-TABREMEMBER | Tab per browser; other filters in the link only | COVERED S3-11; filters going back PARTLY A-16 |
| Terminology | Jobs counts distinct work orders | GAP A-04 on a technician row; COVERED S2-16 on Totals |
| Terminology | Empty-value dash | COVERED S2-15 step 5, S2-19 step 2 |
| Terminology | Running clock counts, adds 0.00 | COVERED S4-23 step 3 |
| Terminology | Split floor 0.01 hours | Story 4, other letter |
| S1-R1 | Order of the ten names | COVERED S1-01 step 1 |
| S1-R1 | Same order without Internal Work Orders | COVERED S1-02 step 1 (set-up A-02) |
| S1-R1 | Same order in the phone menu | COVERED S1-03 step 3 |
| S1-R2 | Icon; used by no other report | COVERED S1-04 step 1, D-01 |
| S1-R3 | Title | COVERED S1-05 step 2 |
| S1-R4 | Browser tab text | COVERED S1-06 step 2 |
| S1-R5 | Info icon text on hover | COVERED S1-07 step 3, D-03 |
| S1-N1 | No Reports access: report and exports not reachable | COVERED S1-08 steps 1, 3 |
| S2-R1 | Remembered tab; Completed the first time | COVERED S3-11 step 6; S2-01 step 2 |
| S2-R1 | First opening: every default | COVERED S2-01 step 2 |
| S2-R1 | Opened again from the menu: Date back | COVERED S7-25 step 12 |
| S2-R1 | Opened again: Hours, Lines, Technician, Labor Rate, Location back | PARTLY A-16 |
| S2-R2 | One row per credited technician; bold | COVERED S2-02 step 2 |
| S2-R3 | Unassigned holds unclocked, unassigned lines | COVERED S2-04 step 3 |
| S2-R3 | Always first, whatever the sort | COVERED S2-05 steps 2 to 5 |
| S2-R3 | Holds the share of another organization's staff | NOT BY HAND: no screen makes such a record (S4-E7) |
| S2-R4 | All deleted technicians on one row | COVERED S2-06 step 2 |
| S2-R5 | Right after Unassigned, whatever the sort | COVERED S2-07 steps 2, 3 |
| S2-R6 | Both names bold | COVERED S2-04 step 2, S2-07 step 2 |
| S2-R7 | Deactivated technician under own name | COVERED S2-08 step 2 (A-37) |
| S2-R8 | Figures are the sums of the line shares | COVERED S3-03 step 3 (100 + 200 = 300), S2-13 step 5 |
| Column table | Estimated Hrs share; 2 decimals; no separator | COVERED S2-09, S2-11 |
| Column table | Tech Hrs | Story 5/4, INV-07 step 4 |
| Column table | Clocked Hrs value | COVERED S2-09 step 5 |
| Column table | Clocked Hrs no thousands separator | PARTLY A-22 |
| Column table | Labor Delta +, -, 0.00 and colours | COVERED S2-09, S2-10 |
| Column table | ELR value; negative; dash at 0.00 clocked | COVERED S2-09, S2-12, S2-19 |
| Column table | ELR with zero labor and clocked time | PARTLY A-25 |
| Column table | Jobs | GAP A-04 |
| Column table | Labor, Parts, Subtotal; negatives in brackets | COVERED S2-09, S2-11, S2-12, S2-20 |
| S2-R9 | Totals row last, labeled, bold | COVERED S2-13 step 5 |
| S2-R10 | Totals are sums of the shown rows | COVERED S2-13 step 5, S2-20 step 7, S5-14 step 5 |
| S2-R11 | Totals Labor Delta; Totals ELR; dash | COVERED S2-14 step 5, S2-15 step 5 |
| S2-R12 | Totals Jobs distinct | COVERED S2-16 step 8 |
| S2-R13 | A year within 5 seconds | PARTLY A-11 (timed from the wrong moment) |
| S2-N1 | No counted line, no row | COVERED S2-03 step 2 |
| S2-N2 | Nothing counted: no rows, no Totals | COVERED S2-18 step 7 |
| S2-E1 | Only unclocked lines: 0.00, +3.00, dash | COVERED S2-19 step 2 |
| S3-R1 | Order and place of the tabs | COVERED S3-01 step 2 |
| S3-R1 | Last tab selected; Completed the first time | COVERED S3-11 step 6, S2-01 step 2 |
| S3-R1 | Completed when the remembered tab cannot be read | NOT BY HAND: needs the browser's stored data changed. Not in the suite's list of not-by-hand items (tp_lib.py); add it |
| S3-R2 | No capitals; blue label; underline as wide as the label | COVERED S3-02 step 3, D-04 |
| S3-R3 | Counts Invoiced or Paid | COVERED S3-03 step 3 |
| S3-R3 | Counted by the invoice date | COVERED S5-43 step 7, S5-37 steps 9, 11 |
| S3-R3 | Date shown is the invoice date | PARTLY A-19 |
| S3-R4 | Complete line on its completion date, not invoiced | COVERED S3-04 step 3 |
| S3-R4 | ... invoiced | COVERED S3-06 step 5 |
| S3-R5 | Lines never marked Complete, on the invoice date | COVERED S3-05 step 7 |
| S3-R5 | Complete lines with no completion date | NOT BY HAND: no screen makes one (same as S3-N5) |
| S3-R6 | Each line once, on one date | COVERED S3-06 steps 5, 7 |
| S3-R7 | Money headers by tab | COVERED S3-07 steps 2, 3 |
| S3-R8 | Subtotal and hours headers stay | COVERED S3-07 step 3 |
| S3-R9 | Shared link opens the same tab | COVERED S3-08 step 6 |
| S3-R9 | Link wins over the remembered tab | COVERED S3-09 step 7 |
| S3-R9 | Link with filters, no tab: Completed | COVERED S3-10 step 8 |
| S3-R9a | Switching is remembered at once | COVERED S3-11 step 6 |
| S3-R9a | Tab of a link without a tab is remembered | COVERED S3-10 step 10 |
| S3-R9a | Tab of a link that names one is remembered | PARTLY A-20 |
| S3-R10 | No credits on either tab | COVERED S3-12 steps 2, 3 |
| S3-R11 | Latest of several non-void invoices | NOT BY HAND: S3-13 HOLD, reason still valid (Chris Ward, answer 14) |
| S3-R11, S3-R12 | Reversed and invoiced again: new amount only | GAP A-05 |
| S3-R12 | Only invoice void: not on Invoiced; Completed keeps Complete lines | PARTLY S3-14, set-up impossible: A-10. A true void invoice: NOT BY HAND |
| S3-N1 | Declined: no hours, clocked time, labor | COVERED S3-15 steps 3, 4 |
| S3-N1 | Declined: no parts | PARTLY A-21 |
| S3-N2 | Part sale | COVERED S3-16 (Ana's $20.00); "no row" not judgeable A-30 |
| S3-N3 | Unfinished line, not invoiced | COVERED S2-03 step 2, S3-17 step 2 (A-14) |
| S3-N4 | Not Invoiced or Paid: not on Invoiced | COVERED S3-03 step 4, S3-04 step 4 |
| S3-N5 | Complete with no completion date | NOT BY HAND: listed, reason accepted |
| S3-N6 | Internal; no-charge | COVERED S3-18, S3-19 |
| S3-E1 | Finished earlier, invoiced later: completion date | COVERED S3-06 steps 5, 7 |
| S9-R1 | Two empty-state sentences | COVERED S9-01 step 5 |
| S9-R2 | Button for Technician, Location | COVERED S9-01 step 5, S5-38 step 5 |
| S9-R2 | Button for Lines, Labor Rate; not for Hours | PARTLY A-18 |
| S9-R2 | No button when only Date differs | COVERED S9-02 step 7 |
| S9-R3 | Restores four, keeps Date, tab, Hours | COVERED S9-03 step 19 |
| S9-R4 | Only accessible locations, screen and export | COVERED S9-04 steps 2, 5 |
| S9-R5 | Keeps tab, Date, Location | COVERED S9-05 step 9 |
| S9-R5 | Keeps Technician | COVERED S9-06 step 8 |
| S9-R5 | Keeps Hours, Lines, Labor Rate | PARTLY A-17 |
| S9-R6 | Deselected stays deselected; switch changes no selection | PARTLY S9-06 step 8; "listed again" never happens A-08 |
| S9-R7 | Previous rows stay | COVERED S9-07 step 4 (set-up A-13); S9-10 step 7 for quick clicks |
| S9-N1 | Tech time request refused | NOT BY HAND: listed, reason accepted (screen part S5-07, S5-08) |
| S9-N2 | Over 366 days refused, message | COVERED S9-08 step 10 (366 days accepted: step 8) |
| S9-N3 | 4 and 8 requests; message | NOT BY HAND: limits are higher on QA and staging |
| S9-E1 | Current data; up to 30 seconds old | COVERED S9-09 steps 11 to 14 (waits 30 seconds), S4-23 |
| S9-E1 | Reopened and completed again: new date | COVERED S9-09 step 14 (A-12) |
| S9-E2 | Customer of another organization | S6-23 shows "(No company)"; id never shown NOT BY HAND, listed |
| S9 error handling | Message and Retry above the table | COVERED S9-11 steps 6, 8 (A-38) |
| S9 error handling | Toast "Ooooops! An error occurred" | NOT BY HAND: needs a server error |
| S9 error handling | Warning toast under S9-N3, 10 seconds | NOT BY HAND, as S9-N3 |
| S10-R1 | Shared layout, page background, thin line | COVERED S10-01 step 3 (compared with Sales By Customer) |
| S10-R2 | 30 px, 20 px, square corners | COVERED S10-02 step 3 (compared with Sales By Customer) |
| S10-R3 | 24 px | PARTLY S10-03, not measurable as written: A-26 |
| S10-R4 | Dark background everywhere; pinned column | COVERED S10-04 step 3 (A-32), D-32, D-34 |
| S10-R5 | Green and red in dark mode | COVERED S10-05 step 3 |
| S10-R6 | Not clocked tag | COVERED S10-06 step 3 |
| S10-N1 | Below 1,024 px mobile chip row; nothing else | COVERED S10-07 step 4 (A-33) |

## D. Tests

Every test of `tests-A.txt`. "OK" = no finding. A finding id that is a GAP is a missing test next to this one, not a fault in it.

| Test | Title | Result |
|---|---|---|
| 10006197 [S1-01] | Technician Production is third in the Performance group | OK |
| 10006198 [S1-02] | Performance keeps the same order without Internal Work Orders | A-02 |
| 10006199 [S1-03] | The phone menu lists the Performance reports in the same order | OK |
| 10006200 [S1-04] | Technician Production has its own briefcase-with-clock icon | OK |
| 10006201 [S1-05] | Selecting Technician Production opens the report with its title | OK |
| 10006202 [S1-06] | The browser tab reads Technician Production - Report \| ShopView | OK |
| 10006203 [S1-07] | Hovering the info icon beside the title explains the report | A-01 |
| 10006204 [S1-08] | Without Reports page access the report cannot be reached | OK |
| 10006205 [S1-09] | Every shop has the report with no setting to turn on | OK |
| 10008171 [OTHER] | Technician Production opens from the Reports menu and shows its Totals row | A-15 |
| 10006206 [S2-01] | The report opens on Completed with its default filters the first time | A-16, A-34 |
| 10006207 [S2-02] | Each credited technician gets one row with a bold name | A-01 |
| 10006208 [S2-03] | A technician with no counted line has no row | A-01 |
| 10006209 [S2-04] | A line nobody clocked or was assigned to goes on the Unassigned row | A-01 |
| 10006210 [S2-05] | Unassigned stays first whatever the sort | A-01 |
| 10006211 [S2-06] | Work of every deleted technician merges onto one Deleted technician row | A-01 |
| 10006212 [S2-07] | Deleted technician sits right after Unassigned with a bold name | A-01 |
| 10006213 [S2-08] | A deactivated technician keeps their own name on the report | A-01, A-37 |
| 10006214 [S2-09] | A technician row shows hours, delta, ELR, jobs and money correctly | A-01 (near: A-04) |
| 10006215 [S2-10] | Labor Delta is red below zero and plain at zero | A-01 |
| 10006216 [S2-11] | Hours show two decimals with no thousands separator | A-01, A-22 |
| 10006217 [S2-12] | Negative labor and ELR show in brackets with a minus sign | A-01 |
| 10006218 [S2-13] | The Totals row is bold and adds up the shown technicians | A-01, A-35 |
| 10006219 [S2-14] | Totals ELR divides total labor by total clocked hours | A-01, A-35 |
| 10006220 [S2-15] | Totals ELR shows a dash when nobody clocked any time | A-01, A-35 |
| 10006221 [S2-16] | Totals Jobs counts a work order shared by two technicians once | A-01, A-35 (near: A-04) |
| 10006222 [S2-17] | A year of work at one location loads within 5 seconds | A-01, A-11 |
| 10006223 [S2-18] | With nothing counted there are no rows and no Totals row | A-01 |
| 10006224 [S2-19] | A technician with only unclocked lines shows a dash in ELR | A-01 |
| 10008061 [S2-20] | A credited part is taken off the Totals row | A-01, A-25, A-36 |
| 10006225 [S3-01] | The Invoiced and Completed tabs sit at the left of the filter row | OK |
| 10006226 [S3-02] | The tab labels are not in capitals and the active one is blue, underlined | A-01 |
| 10006227 [S3-03] | Invoiced counts only Invoiced or Paid work orders | A-01, A-19 |
| 10006228 [S3-04] | Completed counts a Complete line on its completion date, invoiced or not | A-01 |
| 10006229 [S3-05] | Completed counts lines never marked Complete on the invoice date | A-01, A-31 |
| 10006230 [S3-06] | A Complete line invoiced later counts once, on its completion date | A-01, A-19 |
| 10006231 [S3-07] | Money headers read Invoiced or Earned while hours and Subtotal stay | A-01 |
| 10006232 [S3-08] | A shared link opens on the tab it was copied from | A-01 |
| 10006233 [S3-09] | A tab in the link wins over the tab this browser remembers | A-01, A-20 |
| 10006234 [S3-10] | A link with filters but no tab opens on Completed and is remembered | A-01 |
| 10006235 [S3-11] | Switching tabs is remembered in this browser at once | A-01, A-16 |
| 10006236 [S3-12] | A credit memo does not change the report on either tab | A-01 |
| 10006238 [S3-14] | A work order whose only invoice is void is not on Invoiced | A-01, A-10 (near: A-05) |
| 10006239 [S3-15] | A declined line never counts, even when it was clocked | A-01, A-21 |
| 10006240 [S3-16] | A part sale never counts on either tab | A-01, A-30 |
| 10006241 [S3-17] | An unfinished line on an open work order is not on Completed | A-14 |
| 10006242 [S3-18] | An internal work order never counts on either tab | A-01 |
| 10006243 [S3-19] | A no-charge work order never counts on either tab | A-01 |
| 10006380 [S9-01] | The empty state offers Clear all filters when a filter is narrowed | A-01, A-18 |
| 10006381 [S9-02] | The empty state has no Clear all filters when only the date differs | A-01, A-18 |
| 10006382 [S9-03] | Clear all filters resets Lines, Technician, Labor Rate and Location only | A-01, A-35 |
| 10006383 [S9-04] | Work at a location the user cannot access never shows | A-01 |
| 10006384 [S9-05] | Switching location in the top bar keeps the tab and every filter | A-01, A-17 |
| 10006385 [S9-06] | A deselected technician stays deselected after a location switch | A-01, A-08, A-35 |
| 10006386 [S9-07] | While the report loads the previous rows stay on screen | A-01, A-13 |
| 10006387 [S9-08] | A date range over one year sent in a link is refused | A-01 |
| 10006388 [S9-09] | A line reopened and completed again moves to its new date | A-01, A-12 |
| 10008065 [S9-10] | Clicking Invoiced then Completed quickly ends on the Completed rows | A-01 |
| 10006389 [S10-01] | The page uses the same layout as Sales By Customer | A-01 |
| 10006390 [S10-02] | Margins and table corners match Sales By Customer | A-01 |
| 10006391 [S10-03] | The gap above the column headers is 24 px | A-01, A-26 |
| 10006392 [S10-04] | In dark mode every part of the page takes the dark background | A-01, A-32 |
| 10006393 [S10-05] | Labor Delta keeps the same green and red in dark mode | A-01, A-32 |
| 10006394 [S10-06] | The Not clocked tag is smaller and in muted text | A-01 |
| 10006395 [S10-07] | Below 1,024 px the filters become the mobile chip row | A-33 |
| 10006415 [INV-01] | Opening and exporting the report changes no work order or timesheet | A-01, A-24 |
| 10006421 [INV-07] | Tech time with clocked lines only matches Technician Efficiency's hours | A-01, A-29 (near: A-07) |
| 10006422 [INV-08] | ELR matches Service Advisor Analysis for the same work | A-01, A-27 (near: A-07) |
| 10006423 [INV-09] | Sales takes off credits and supplies that this report leaves out | A-01, A-28 |
| 10006424 [INV-10] | Technician Utilization dates clock time by the day it was clocked | A-01, A-23 |
| 10006425 [INV-11] | Estimated Hrs read the same line estimate as Technician Efficiency | A-01, A-23, A-29 |

Totals: 71 tests; 8 OK; 26 with only A-01 (the missing starting-state line); 37 with another finding.
