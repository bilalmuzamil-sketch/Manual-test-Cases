# Report G: cross-check over all stories, Sales by Technician ("Technician Production" report and My Timesheets card), 28 Dec 2026

Counts: WRONG 4, UNRUNNABLE 2, GAP 4, PARTLY 7, WORDING 8, QUESTION 4. Total 29. Nothing was changed anywhere; this file is the only thing written.

## A. Reading coverage

| File | Lines | Read |
|---|---|---|
| BRIEF.md | all | 100% |
| sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md (PRD v43) | 710 | 100% |
| sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt (technical plan v11) | 2,575 | 100% |
| PRD-VALIDATION-ANSWER-LEDGER.md | 57 | 100% |
| po-answers-2026-12-14, -25, -26, -27 (2 files), -28 (2 files) | all | 100% |
| TICKET-LEDGER.json | 530 | 100% |
| full-check-2026-12-28/live-tests.txt | 12,728 (372 tests) | 100% |
| live-cases.json | 372 records | by script (ids, keys, references, creators) |
| PATH-MAP.md, DESIGN-DIVERGENCE-REGISTER.json | all | 100% |
| authoring/tp_lib.py | lines 60 to 140 (the "not by hand" list) | that part only |
| build/rules/RULES-61-96.md | lines 3852 to 3930 (the seven zero-leak checks) | that part only |
| PROJECT-STATE.md | last 14,000 bytes and searches | in part |
| Design boards | not opened | other letters judge the looks; I used only the design words quoted in the tests |

By script over all 372 tests: every test number and key named in the ledgers exists; steps and results are paired in every test with steps; repeated facts (default filters, column order, messages, permission names, menu paths, file names, limits, the 30-second wait) compared across stories. All messages quoted in tests match PRD section 8 word for word. All sums in the tests were recalculated: no wrong number found.

## B. Findings

| id | Kind | Test number(s) | Source sentence | What is wrong | Exact fix |
|---|---|---|---|---|---|
| G-01 | WRONG | 10006198 (S1-02) | §2 Rollout: "Available on release to every shop, for every user with 'Page Access → Reports', with no feature flag." PO, question 27, 28 Dec 2026: "there is no switch at all." | The preconditions still ask a developer to switch the report on for a new shop. That contradicts the PRD, the newest PO answer, and our own tests 10006205 and 10008407, which expect the report in a new shop with nothing done. | Delete the line: "Have a developer switch Technician Production on for this new organization: a new organization starts with it off, and the report does not show there until it is on." New words: none. |
| G-02 | WRONG | 10008171, 10008172, 10008173 (automated tests, created by another account) | §2 Rollout: "with no feature flag." S4-R5 / column name: "Estimated Hrs". | Their preconditions say "The organization has the TechnicianProduction feature flag on." There is no flag any more. 10008171 also expects "1.00 billed hours"; the column is called Estimated Hrs. All three have no steps and no references. 10008173 has a title of 84 characters. | Not ours: do not edit. Tell the owner: delete the flag line in all three; in 10008171 change "listed with 1.00 billed hours" to "listed with Estimated Hrs 1.00"; shorten the title of 10008173, for example "My Timesheets card shows a technician their own Tech Time". |
| G-03 | WRONG | 253 tests whose expected result says the report "opens on the Completed tab" with nothing in the preconditions that makes it so. The clearest ones to run into it come right after a test that ends on Invoiced, for example 10006227, 10006231, 10006236, 10006355, 10006383 | S2-R1: "Opened from the Reports menu, the report shows the tab this browser last showed (Completed the first time)". S7-R22: "The column choice, sort and tab are remembered in the browser." | 54 tests end on Invoiced, 22 leave another sort and 15 leave other columns. The next test in the same browser then opens on Invoiced, sorted or with columns missing, exactly as the PRD wants, and its step 2 fails wrongly. 10006348 even expects "Z to A" after the first click, which is only right when the sort was still the default. Only a few tests set the tab first or start from a browser that never opened the report; those are not in the list. | Add one precondition line to these tests: "Before you start, open the report once, click the Completed tab, sort by Technician A to Z, and in Column Selection turn Jobs and Billed Labor Rate off and every other column on. The browser remembers this." Tests that start from a browser that never opened the report (10006206, 10006333, 10006344 and others) keep their own line. |
| G-04 | WRONG | 10006222 (S2-17) | S2-R13: "A year at one location (about 8,600 lines, section 6) loads within 5 seconds." | The stopwatch starts "as you close the panel with Escape", but the report starts loading at the click on "Last year" (10006230, 10006283, 10006327, 10006354 say it changes on the click). A load of 7 seconds could pass. Step 5 also holds two actions. The example location has 12,326 lines, more than the PRD's size, so a fair result could be called a fail. | Old step 4 "Click "Last year"." and step 5 "Start the stopwatch as you close the panel with Escape." New step 4: "Start the stopwatch and click "Last year" at the same moment." New step 5: "Press Escape to close the panel." New step 6: "Stop the stopwatch when the technician rows and the Totals row show." Expected step 4: ""Last year" is picked and the report starts to load." Step 5: "The panel closes." Step 6: "The stopwatch reads 5 seconds or less." Use a location close to 8,600 lines, or add: "With more lines than that, a result over 5 seconds is noted, not failed." |
| G-05 | UNRUNNABLE | 10008402 (S4-52) | S4-E5c: "Edit Line shows each one as "Deleted technician" with an X." and "Clocked time always follows S4-R1 and S4-E4." | The setup asks the tester to delete Dan, who has clock time. 10006269 and our note of 26 Dec ("a technician with clock entries cannot be deleted on the screens") say this cannot be done. Step 6 "If "Deleted technician" has an X, click it. If it has none, go on." lets the test pass when the X is missing, though the PRD says each one has an X. | Setup: replace "After that, the staff record of TP-S4-52 Dan is deleted (Settings → Staff, Delete)." with a ready-made record, prepared in bulk like the one in 10006269, and say so in the test. Step 6 new words: "Click the X beside "Deleted technician"." Expected step 5: "Under Technicians it shows TP-S4-52 Ana, and "Deleted technician" with an X." Expected step 6: ""Deleted technician" leaves the list." Steps 13 to 15 stay. |
| G-06 | UNRUNNABLE | 10006364 (S8-08) | S8-R12: "The last header line is "Locations: All locations" or "Locations:" with the covered location names. "All locations" means every location the user can access." | Step 5 expects "the Locations line naming this location". A tester whose user can open only one location correctly gets "Locations: All locations" and would fail the test. | Old: "Sign in as a user whose role has 'Page Access → Reports', at the test location." New: "Sign in as a user whose role has 'Page Access → Reports' and who can open two locations. Only the test location is selected on the Location chip." |
| G-07 | GAP | none (new test) | S8 error handling (plan FR-190): "If an export fails for any other reason, a toast shows the reports' shared wording "This report is too large to export. Narrow the date range or filters, then try again." and fades after 5 seconds." | No test makes a download fail. Our list calls it "cannot make the server fail by hand", but 10008149, 10008150, 10008160 and 10008396 already do this by switching the internet off. A download that fails without a word would go out unseen. | NEW TEST. Title: "A download that fails says so, and works again afterwards". Preconditions: user with 'Page Access → Reports'; the report has at least one technician row this month; be ready to switch the computer's internet off. Steps and results: 1 Click Reports in the top menu: the menu opens. 2 Click Technician Production: the report opens with its rows. 3 Click the three dots at the top right: the menu opens. 4 Turn off the internet connection: it is off. 5 Click "Download Summary (CSV)": no file downloads; a toast shows "This report is too large to export. Narrow the date range or filters, then try again." and fades after about 5 seconds. 6 Turn the internet connection on: it is back. 7 Click the three dots: the menu opens and "Download Summary (CSV)" can be clicked, with no spinner. 8 Click it: the file downloads and the "Data exported successfully." toast shows. |
| G-08 | GAP | none (new test) | S11-R3: "the user's own time clocked on work orders in the date range at the signed-in location." S11-R6: "with only the signed-in location selected". PO decision 13 Dec 2026: "The My Timesheets card covers the signed-in location only". | No test of Story 11 gives the user work at a second location. If the card added up every location, all our card tests would still pass. | NEW TEST. Title: "The My Timesheets card counts only the location you are signed in to". Preconditions: user Ana with Time Clock and 'Work Orders → View mode → Full View' at Location-A and Location-B; at A one line, Estimated time 2.00, Tech time 1.50, clocked by Ana 1.00 hour today, Complete and invoiced today; at B one line, Estimated time 5.00, Tech time 4.00, clocked by Ana 3.00 hours today, Complete and invoiced today; signed in at Location-A. Steps and results: 1 Click your name: the menu opens. 2 Click My Timesheets: WO Hours reads 1.00; Completed Hours and Invoiced Hours each read Tech Time 1.50 and Estimated Time 2.00; Totals WO Hours reads 1.00. 3 Switch to Location-B with the button under "Change Location:": Work Orders opens. 4 Click your name: the menu opens. 5 Click My Timesheets: WO Hours reads 3.00; both sections read Tech Time 4.00 and Estimated Time 5.00; Totals WO Hours reads 3.00. |
| G-09 | GAP | none (new test) | S8-R3: "An export carries the screen's tab, filters, sort and shown columns, and the same figures for the same data." Plan D16: "Exports run only from a settled screen and only under the location the report was read at." | No test clicks a download while a new tab or date is still loading (Rule 147, timing). A file headed "Tab: Invoiced" with the Completed figures would not be caught. | NEW TEST. Title: "A download clicked while the report loads never mixes two views". Preconditions: a location with a year of finished work; for last year the Completed and Invoiced totals differ, both noted beforehand. Steps and results: 1 Open the report: it opens on Completed. 2 Click the Date chip: the panel opens. 3 Click "Last year": last year starts to load. 4 Press Escape and wait until the rows show: last year's rows show. 5 Click the Invoiced tab: Invoiced starts to load. 6 At once click the three dots: the menu opens. 7 Click "Download Summary (CSV)", if it can be clicked: either nothing downloads until the report has loaded, or one file downloads. 8 Open the file: if its header says "Tab: Invoiced", its money columns read "Labor Invoiced" and "Parts Invoiced" and its Totals equal the noted Invoiced totals. It never shows "Tab: Invoiced" with Completed figures, or the other way round. |
| G-10 | GAP | none (2 new tests); 10006416 to 10006420 compare figures of five other reports only | §1: "No other report changes, except that the Reports menu groups the technician reports together." Plan, Phase 4: "Shared pinned row and header row; the other reports that use them keep their behavior" and, for the filter links, "reports that do not set them keep their behavior". S6-R3: "as on the A/R and A/P aging reports". | The plan changes code that other reports share: the pinned row, the sortable header row and the filter values in the page link. Our five "nothing else changed" tests look at figures only. None opens A/R or A/P aging, and none opens a saved link of another report. | TWO NEW TESTS for "To be Run On Staging", with "before" pictures taken there before the feature arrives. (a) Title: "A/R and A/P aging still pin and sort their rows as before". Steps: open A/R aging; expand a customer with more rows than fit; scroll; click a column header; collapse from the pinned row; the same on A/P aging. Expected at each step: the same as the "before" picture. (b) Title: "A saved link of another report still opens the same view". Preconditions: links of Technician Efficiency and Sales By Customer with a date, a location and one more filter, copied before the feature arrives, each with a picture. Steps: paste each link. Expected: the same filters and figures as in its picture. |
| G-11 | PARTLY | 10008398 (S4-48), 10008400 (S4-50) | PO, Review question 13, 28 Dec 2026: "When a manager clicks the X and saves, that technician comes off the line and off the report. In your example, Carl gets all 3.00 hours; with nobody left on the line, it goes to Unassigned. If the manager adds Carl but leaves the deleted technician on, they share it evenly." | The PO's own example, add Carl AND take the deleted technician off, is not tested. 10008398 has a technician who was already on the line; 10008400 adds Carl and leaves the deleted one on. | NEW TEST. Title: "A technician who replaces the deleted one on a reopened line gets it all". Setup as 10008400 with Estimated time 3.00 hours and labor $300.00. Steps as 10008400, with one more step after "pick Carl": "Click the X beside "Deleted technician"." (result: only Carl is listed). Last results: Carl reads Estimated Hrs 3.00 and Labor Earned $300.00; the line is not listed under "Deleted technician". Same hold as 10008400. |
| G-12 | PARTLY | 10006384 (S9-05) | S9-R5: "A top-right location switch keeps the tab, every filter and the Location selection." | Only the tab, Date and Location are changed and checked. Hours, Lines, Technician and Labor Rate could be reset without the test noticing. | After step 5 add: Click the Hours chip; Click "Tech time"; Click the Lines chip; Click "Clocked lines only"; Click the Technician chip; leave only Ana ticked; Click the Labor Rate chip; leave only one labor rate ticked. Old last result: "The report stays on Invoiced, Last month, with both locations selected." New: "The report stays on Invoiced, Last month, Tech time, Clocked lines only, only Ana, only that labor rate, and both locations." Have a second technician and a second labor rate in the setup, both with work last month. |
| G-13 | PARTLY | none (new test); the other filters: 10006380, 10006457, 10008054, 10008055, 10006381 | S9-R2: "The empty state shows "Clear all filters" when Lines, Technician, Labor Rate or Location differs from its default." | Technician, Location and Labor Rate are each tried. Lines on its own is not. | NEW TEST. Title: "The empty state offers Clear all filters when only Lines differs". Preconditions: a location and date range whose only finished line was not clocked. Steps and results: 1 and 2 open the report: the line's row shows. 3 Click the Lines chip: the panel opens. 4 Click "Clocked lines only": the table shows "No record matches these filters" with a "Clear all filters" button. 5 Click "Clear all filters": Lines reads "All lines" and the row is back. |
| G-14 | PARTLY | 10006412 (S11-17) | S11-N4: "A user without the "Time Clock" toggle cannot open My Timesheets, as today." | The test only looks for the menu entry. It never tries the page's link, as 10006204 does for the report. | Add the precondition "Have the My Timesheets page link, copied from the address bar by a user with Time Clock on." Add step 2 "Paste that link into the address bar." (the link is in the address bar) and step 3 "Press Enter." with the result "My Timesheets does not open." |
| G-15 | PARTLY | 10006378 (S8-22) | PRD §8 messages: "Error toast, fades after 5 seconds". S8-N3: "A CSV over 50,000 rows is refused". | The fading after 5 seconds is not checked. Four actions (pick This year, choose every location) sit in the preconditions as "After step 2, … Then go on with step 3". "Discuss with Bilal" does not tell a tester what to prepare. | Move the actions into Steps after step 2: "Click the Date chip."; "Click "This year"."; "Click the Location chip."; "Click "Select all"."; "Press Escape to close the panel." Last result, new words: "No file downloads. A toast shows "This report is too large to export. Narrow the date range or filters, then try again." and fades after about 5 seconds." |
| G-16 | PARTLY | 10006397 (S11-02), 10006399 (S11-04) | S11-R5: "The table's Totals row shows the whole date range's WO Hours, Internal Hours and Total Hours (WO Hours plus Internal Hours)". | No test compares the Internal Hours and Total Hours of the Totals row with known values. 10006399 only checks that they add up, so a wrong internal figure passes. | 10006397, step 2, add: "The table's Totals row reads WO Hours 2.25, Internal Hours 1.00 and Total Hours 3.25." Its internal clock-in must then be set to exactly 1.00 hour, for example in Reports → Timesheet Activities. |
| G-17 | PARTLY | none (new test); nearest 10008085, 10008086, 10006397 | S11-E1: "A clock-in still open 24 hours or more after it started, or flagged as a forgotten clock-out (S4-E2), is listed in the table but not counted in WO Hours or the Totals row, as on Timesheet Activities." | Every forgotten clock-in in our tests is on a work order line. The Totals row also has Internal Hours, and no test leaves an internal clock-in open: a forgotten internal entry of 30 hours in the Totals would not be caught. | NEW TEST. Title: "A forgotten internal clock-in is not counted in the Totals row". Preconditions: user Ana with Time Clock on, no other clock entries in the last two days; Ana clocked in on an internal activity more than 24 hours ago and did not clock out (prepare it the day before). Steps and results: 1 Click your name: the menu opens. 2 Click My Timesheets: the page opens. 3 Click the Date Range chip: the panel opens. 4 Pick a range that covers yesterday and today: the internal clock-in is listed with the "Forgotten" tag; the Totals row reads Internal Hours 0.00 and Total Hours 0.00. |
| G-18 | WORDING | 10006334 (S7-05) | S7-R6: "Showing or hiding a column never changes the column order." | Step 7 "The headers keep the order of Story 7's list." A tester does not have that list. | New words: "The headers read, left to right: Technician, Date, Work Order, Customer, WO Line, Jobs, Estimated Hrs, Clocked Hrs, Labor Delta, ELR, Labor Earned, Parts Earned, Subtotal." (the order of 10006330, without the two columns that do not show here) |
| G-19 | WORDING | 10008153 (S4-35) | S4-E5c says what Edit Line shows only "While it is reopened". | Step 2 "Under Technicians it lists TP-S4-35 Ana." has no source for a line that is still finished, and does not say whether "Deleted technician" may be there too. It came from the app. | New words for step 2: "The Edit Line window opens." Keep the rest. See also the question on finished lines (last QUESTION below). |
| G-20 | WORDING | 10006259 (S4-16) | S4-R16: "parts' current sell price times quantity, plus the part fees and less the part discounts already on the work order." | The setup says "A $10.00 part discount and a $5.00 part fee are put on that part" (one of each) but the sum counts each twice: 2 × $50.00 + 2 × $5.00 − 2 × $10.00 = $90.00. A tester who reads it as once expects $95.00. | New words: "A $10.00 part discount and a $5.00 part fee are put on that part. Before you go on, check on the work order that the part's total reads $90.00 ($100.00, less $20.00 and plus $10.00 for the 2 pieces)." |
| G-21 | WORDING | 10008397 to 10008402 | Same window as in 10006250, 10006301, 10006388, 10008153, 10008394, 10008395 | These six (never run yet) say "Save & close". The tests that were run on the same Edit Line window say "Save & Close". | Old "Save & close", new "Save & Close", in all six. |
| G-22 | WORDING | 10008394, 10008395 | Our title limit of 80 characters | The titles are 82 and 86 characters long. | 10008394: "SV-15130 - Editing an open line does not bring a deleted technician back". 10008395: "SV-15130 - A new lead technician keeps the line after a delete and an edit". |
| G-23 | WORDING | 104 tests with "Work orders → …", 21 with "Work Orders → …", 8 with "Invoicing & payments → …" | PRD: 'Work Orders → View mode → Full View', 'Invoicing & Payments' | The same permission is spelled two ways across the stories. | Use the PRD's spelling everywhere: "Work Orders → …" and "Invoicing & Payments → …". Do it with the next change of each test, no separate pass needed. |
| G-24 | WORDING | On the click: 10006230, 10006234, 10006283, 10006320, 10006327, 10006354, 10006375, 10006377, 10006386, 10006453, 10008065. Only after Escape: 10008146, 10008147, 10008148, 10008149, 10008150, 10008159, 10008160, 10008396 | S5-R2a: "Picking two dates on the calendar in the same panel and clicking "Apply" makes a Custom range". Nothing in the PRD makes a ready range wait for the panel to close. | One group says the report changes on the click on a ready range, the other says it starts to load only when the panel closes. In 10008149 and 10008150 the tester must cut the internet in time, so the later start point makes them miss the moment. | In the second group, move the loading result to the click: step "Click "Last year"." gives ""Last year" is picked and the report starts to load last year.", and step "Press Escape to close the panel." gives "The panel closes." |
| G-25 | WORDING | 10008404 (S5-51), 10008405 (S5-52) | S5-E1, with PO question 33 (27 Dec 2026) | Both carry "Not available on Build to test Yet". The rule they test has been on the QA site since version v26.52.3-bf6f0e9, where its sister tests 10008162 and 10008163 are marked ready. PRD v43 only changed the wording of the rule. | Confirm once on the QA site, then set the marker to "AUTOMATION: READY" with the date and version of that check. |
| G-26 | QUESTION | 10006217 (S2-12), 10006260 (S4-17), 10006440 (D-15), 10008061 (S2-20) | S4-R18: "A work order whose parts net below $0.00 keeps the negative amount, split by the same rules." Scenario 4: "A work order's parts net -$17.61 after a credited part. Its one technician shows Parts Invoiced (-$17.61)." | All four add a second $100.00 line because "without it ShopView does not show the full negative amount". So when the whole work order is below $0.00, which is exactly Scenario 4 (one technician, parts only), the app may show another amount. We worked around it and never asked. This can be a defect hidden by our own setup. | Ask the PO: "A work order has one line, no labor, and its parts come to -$17.61, so the whole work order is below $0.00. Should the technician show (-$17.61)?" Recommendation: yes, as Scenario 4 says. Then add a test "A work order that is below $0.00 as a whole shows its full negative amount", with no second line; if it fails, it is a defect. |
| G-27 | QUESTION | 10006470 (nearest test) | Plan §9: "CSV text cells are protected against spreadsheet formulas." PRD S8-R4: "Export columns use the screen's order, headers and rules". S8-R17: "Exports trim spaces before and after each text value, as the screen shows it." | The protection must change a text that starts with =, +, - or @. The PRD says the file reads as the screen does. 10006470 expects names "exactly as typed" but uses no such name. A customer called "+1 Trucking" or a line "- check brakes" can read differently in the file, and nobody decided how. | Ask the PO: "When a customer or line name starts with =, +, - or @, the CSV puts a sign in front of it so that Excel does not run it as a formula. Is that right, although the file then differs from the screen?" Recommendation: yes, it is a safety measure. Then add one test with such a name. |
| G-28 | QUESTION | 10006387 (report only) | PO, 14 Dec 2026, question 9: "the report and the My Timesheets card both refuse 367 days (366 is accepted)". Story 11 of the PRD says nothing about it. | No test picks more than 366 days on My Timesheets, and no source says what the user sees: is Apply blocked, is there a message, does the card disappear while the table still loads? | Ask the PO: "On My Timesheets, what does a technician see when the range is longer than 366 days?" Recommendation: the same as the report: "Range: 367 days (max 366)" and Apply cannot be clicked. Then add the test. |
| G-29 | QUESTION | none; nearest 10008153 | S4-E5c: "While it is reopened, Edit Line shows each one as "Deleted technician" with an X." | From this release a deleted technician stays on finished lines (S4-E5, plan D31). The PRD says how that looks only in Edit Line of a reopened line. Nothing says what a finished line shows on the work order page, in its Edit Line window, on the Schedule, on prints or in other reports that list technicians: a blank, an old name or "Deleted technician"? A blank name or an error on those screens would be new with this release, and no test looks. | Ask the PO: "A technician was deleted after a line was finished. What should the finished line show in place of the name on the work order page, in Edit Line, on the Schedule, on prints and in the other reports?" Recommendation: "Deleted technician" everywhere, without an X while the line is finished. Then add one test per screen. |

**Records that are out of date (not tests, so not counted):**

- PATH-MAP.md line 5 says "No tech plan has been received, so there is no risk map yet." The plan is at version 11. Deleting a technician and the X in Edit Line now change records, so the map needs those two flows, and the download while loading (G-09).
- TICKET-LEDGER.json: every test it names exists. 65 live tests are named in no row: S1-09, S2-10 to 12, S4-34 to 43, S4-46 to 52, S5-48, 49, 51, 52, S6-35 to 46, S7-28, 29, S8-28 to 31, S9-11, S11-24, 25, 26, 28, 29, 30, D-15, INV-01 to 11 and the 3 automated ones. SV-14847, named in the PO's answer to question 33, has no row.
- DESIGN-DIVERGENCE-REGISTER.json and the 14 Dec answer file still name D-90, D-91, D-92 and D-96, which no longer exist (replaced by 10006426/10006200, 10006341, 10006330/10006310, 10006450/10006451). Questions 15 to 20 still read "DRAFTED" though they are answered.
- Technical plan: the number FR-131c is used for two different rules.
- 10006229 names S3-E1 in its references but does not check it; 10006230 does (steps 5 and 7). Take S3-E1 out of the references of 10006229 at its next change.

## C. Coverage: the technical plan, the PO's answers, the tickets, the seven checks and the repeated facts

### C1. Plan requirements FR-001 to FR-233a and NFRs

"step" is the step whose expected result fails if the app does it wrong. Compared word for word with the PRD: no FR contradicts it; the only open points are G-27 and G-28. Test and step were first matched by script from the references and the wording, then read through by me. A requirement with several sentences has one row here; the story reports (A to F) split those further.

| Code | PRD rule | Statement (shortened) | Verdict |
|---|---|---|---|
| FR-001 | S1-R1 | The Reports menu's Performance group lists, in this order: "Sales", "Technician Efficiency", "Technician Production", "Technician Utilization", "Advisor Analysis", "Shop … | COVERED: 10006199 step 3, 10006198 step 1 |
| FR-002 | S1-R2 | Its menu icon is the "work_history" icon (a briefcase with a clock), used by no other report. | COVERED: 10006200 step 1, 10006426 step 1 |
| FR-003 | S1-R3 | Selecting it opens the report with the title "Technician Production". | COVERED: 10006201 step 2 |
| FR-004 | S1-R4 | The browser tab reads "Technician Production - Report \| ShopView". | COVERED: 10006202 step 2 |
| FR-005 | S1-R5 | An info icon beside the title shows, on hover: "Hours and sales per technician. Shared lines split by clocked time. Lines nobody clocked go to the assigned technician. Cr… | COVERED: 10006203 step 3, 10006428 step 3 |
| FR-006 | S1-N1 | Without 'Page Access → Reports', the user cannot open Reports, so this report and its exports cannot be reached. | COVERED: 10006204 step 3 |
| FR-007 | S2-R1 | Opened from the Reports menu, the report shows the tab this browser last showed (Completed the first time), Date "This month", Hours "Estimated time", Lines "All lines", … | PARTLY: 10006206 step 2 covers the first time; remembered tab 10006235 step 6; other tests assume Completed (G-03) |
| FR-008 | S2-R2 | Each technician credited with at least one counted line gets one row; the name is bold. | COVERED: 10006207 step 2, 10006483 step 4 |
| FR-009 | S2-R3 | An "Unassigned" row holds counted lines nobody clocked and nobody is assigned to. It always sits first, whatever the sort. It also holds the share worked by another organ… | COVERED: 10006209 step 2, 10006210 step 2 |
| FR-010 | S2-R4 | Work credited to technicians whose staff record was deleted shows on one row named "Deleted technician", which merges all of them. | COVERED: 10006211 step 2, 10008153 step 7 |
| FR-011 | S2-R5 | The "Deleted technician" row sits right after Unassigned, whatever the sort. | COVERED: 10006212 step 2, 10006458 step 2 |
| FR-012 | S2-R6 | The "Unassigned" and "Deleted technician" names are bold, like every technician name. | COVERED: 10006211 step 2, 10006212 step 2 |
| FR-013 | S2-R7 | A deactivated technician shows under their own name, like any other technician. | COVERED: 10006213 step 2 |
| FR-014 | S2-R8 | Technician row figures are defined in the table below. Hours and money are the sums of that technician's line shares (Story 4). | COVERED: 10006214 step 5 |
| FR-015 | S2-R9 | A Totals row closes the table, labeled "Totals", all figures bold. | COVERED: 10006218 step 5, 10006427 step 2 |
| FR-016 | S2-R10 | Totals hours and money columns are the sums of the shown rows. | COVERED: 10008061 step 7, 10006218 step 5 |
| FR-017 | S2-R11 | Totals Labor Delta is Totals hours minus Totals Clocked Hrs; Totals ELR is Totals labor ÷ Totals Clocked Hrs, or the empty-value dash when Totals Clocked Hrs is 0.00. | COVERED: 10006220 step 5, 10006219 step 5 |
| FR-018 | S2-R12 | Totals Jobs counts distinct work orders across the shown rows; a work order worked by two technicians counts once. | COVERED: 10006221 step 8 |
| FR-019 | S2-R13 | A year at one location (about 8,600 lines, section 6) loads within 5 seconds. | PARTLY: 10006222 measures from the wrong moment (G-04) |
| FR-020 | S2-N1 | A technician with no counted line in the current filters has no row. | COVERED: 10006208 step 2 |
| FR-021 | S2-N2 | When nothing is counted, there are no rows and no Totals row (empty state, S9-R1). | COVERED: 10006223 step 7, 10006456 step 7 |
| FR-022 | S2-E1 | A technician who only has lines nobody clocked shows Clocked Hrs 0.00, Labor Delta equal to their hours (e.g. +3.00), and the empty-value dash in ELR. | COVERED: 10006224 step 2 |
| FR-023 | S3-R1 | Two tabs, "Invoiced" then "Completed", sit at the left end of the filter row, under the title and above the table. The tab last shown in this browser is selected; Complet… | COVERED: 10006225 step 2, 10006206 step 2 |
| FR-024 | S3-R2 | The tabs match Work Orders': no capitals, and the active tab's label in blue (#2276DA) with a 2px blue underline as wide as the label. | COVERED: 10006226 step 3 |
| FR-025 | S3-R3 | Invoiced counts the lines of work orders whose status is Invoiced or Paid, dated by the invoice date. | COVERED: 10006227 step 4, 10008065 step 5 |
| FR-026 | S3-R4 | Completed counts a line marked Complete on its completion date, invoiced or not. | COVERED: 10006228 step 4, 10006227 step 4 |
| FR-027 | S3-R5 | Completed also counts every other line of an Invoiced or Paid work order on its invoice date. This covers lines never marked Complete and Complete lines with no completio… | COVERED: 10006229 step 7 |
| FR-028 | S3-R6 | On Completed, each line counts once, on one date. | COVERED: 10006230 step 5 |
| FR-029 | S3-R7 | On Invoiced the money columns read "Labor Invoiced" and "Parts Invoiced"; on Completed, "Labor Earned" and "Parts Earned". | COVERED: 10006231 step 2, 10006454 step 6 |
| FR-030 | S3-R8 | Subtotal and the hours column keep the same header on both tabs. | COVERED: 10006231 step 3, 10006429 step 3 |
| FR-031 | S3-R9 | The selected tab is part of the page link, so a shared link opens on the same tab. A tab in the link wins over the remembered tab. A link that carries other filters but n… | COVERED: 10006234 step 10, 10006233 step 7 |
| FR-032 | S3-R9a | Switching tabs is remembered in this browser at once; so is the tab a link opens on, including Completed for a link that carries other filters but no tab (S3-R9). | COVERED: 10006234 step 10, 10006233 step 7, 10006235 step 6 |
| FR-033 | S3-R10 | Credits are not included on either tab. | COVERED: 10006236 step 3 |
| FR-034 | S3-R11 | Only a work order's latest non-void invoice by invoice date counts, on either tab: that invoice's date and amounts. On Completed, a completed line keeps its completion da… | COVERED: 10006237 step 3 (on hold, automated) |
| FR-035 | S3-R12 | A void invoice never counts; a work order whose only invoice is void is not on the Invoiced tab; on Completed, only its lines marked Complete with a completion date count… | COVERED: 10006238 step 3 |
| FR-036 | S3-N1 | A declined line never counts on either tab: no hours, no clocked time, no labor and no parts, even on an invoiced work order and even when someone clocked it. | COVERED: 10006239 step 4 |
| FR-037 | S3-N2 | A part sale never counts on either tab. | COVERED: 10006240 step 2 |
| FR-038 | S3-N3 | A line that is neither marked Complete nor on an Invoiced or Paid work order is not counted on Completed. | COVERED: 10006241 step 3 |
| FR-039 | S3-N4 | A work order whose status is not Invoiced or Paid is not counted on Invoiced. | COVERED: 10006228 step 4, 10006227 step 3 |
| FR-040 | S3-N5 | A line marked Complete with no completion date is not counted on Completed until its work order is invoiced; it then counts on the invoice date (S3-R5). | NOT BY HAND: S3-N5: a Complete line without a completion date cannot be made on screen |
| FR-041 | S3-N6 | An internal or no-charge work order never counts on either tab, even when its lines are marked Complete. | COVERED: 10006243 step 2, 10006242 step 2 |
| FR-042 | S3-E1 | On Completed, a Complete line with a completion date on a work order invoiced later counts on its completion date, not its invoice date. | COVERED: 10006230 step 5, 10006230 step 7 |
| FR-043 | S4-R1 | A clocked line splits its hours, labor and parts between the technicians who clocked it, by each one's share of its clocked time. Once Technician Time Allocation ships, a… | COVERED: 10006244 step 4, 10008402 step 14 |
| FR-044 | S4-R2 | A line nobody clocked goes to the technicians assigned to it, split evenly, and shows the "Not clocked" tag. | COVERED: 10006245 step 4, 10008395 step 14 |
| FR-045 | S4-R3 | A line nobody clocked and nobody is assigned to goes to Unassigned, with the "Not clocked" tag. | COVERED: 10006209 step 3, 10006246 step 3 |
| FR-046 | S4-R4 | A line whose total clocked time is below the split floor splits evenly between the technicians who clocked it, without the "Not clocked" tag. | COVERED: 10006247 step 4 |
| FR-047 | S4-R5 | Hours "Estimated time" reads the work order line's Estimated time, on both tabs. | COVERED: 10006249 step 2, 10006248 step 4 |
| FR-048 | S4-R6 | Hours "Tech time" reads the line's current Tech time, on both tabs. | COVERED: 10006250 step 11, 10006248 step 4 |
| FR-049 | S4-R7 | Clocked Hrs on a line is the time that technician clocked on it, from clock-in to clock-out. | COVERED: 10006244 step 3 |
| FR-050 | S4-R8 | A line belongs to its work order's location. Every clock record on it counts for the technician who clocked it, whatever location of the organization they clocked in at. … | COVERED: 10006251 step 5 |
| FR-051 | S4-R9 | A clock record that S4-R8 counts goes to the line it was clocked on, even when it is recorded against a different work order. | NOT BY HAND: S4-R9: clocking in always records the line's own work order |
| FR-052 | S4-R10 | Labor on an invoiced line is its labor price on the invoice plus the labor-line fees and discounts put on that line. | COVERED: 10006253 step 4, 10006252 step 4 |
| FR-053 | S4-R11 | Labor-line fees and discounts that cannot be tied to a line are spread across the work order's lines by labor price. | COVERED: 10006254 step 4 |
| FR-054 | S4-R12 | If every line on the work order has a $0.00 labor price, those amounts are spread evenly across its lines. | COVERED: 10006255 step 4 |
| FR-055 | S4-R13 | A line not yet invoiced gets the labor it would bill if invoiced now, by the same rules. | COVERED: 10006256 step 3 |
| FR-056 | S4-R14 | Whole-invoice fees and discounts, shop supplies and adjustments are neither labor nor parts and are left out, as on Sales By Customer. | COVERED: 10006257 step 3 |
| FR-057 | S4-R15 | Parts on an invoiced line are its share of the invoice's parts before part-line fees and discounts, by its share of the work order's parts price, plus the part-line fees … | COVERED: 10008056 step 3, 10006258 step 4 |
| FR-058 | S4-R16 | Parts on a line not yet invoiced are its parts' current sell price times quantity, plus the part fees and less the part discounts already on the work order. | COVERED: 10006259 step 12 |
| FR-059 | S4-R17 | Each part-line fee or discount stays on the line its part is on, as on an invoiced work order (S4-R15), so a line's Parts Earned does not change when it is invoiced. | COVERED: 10006258 step 4, 10006259 step 12 |
| FR-060 | S4-R18 | A work order whose parts net below $0.00 keeps the negative amount, split by the same rules. | PARTLY: covered only with a second line that keeps the work order above $0.00: 10006260 step 3 (G-26) |
| FR-061 | S4-R19 | Hours round to 0.01 and labor and parts to the cent so each work order's shares add back exactly to its total (1.00 hour split three ways shows 0.34, 0.33 and 0.33). | COVERED: 10006261 step 5, 10008057 step 18 |
| FR-062 | S4-R20 | On the Invoiced tab, with all lines, technicians and labor rates selected, Labor Invoiced and Parts Invoiced totals equal Sales By Customer's Labor and Parts for the same… | COVERED: 10006262 step 6, 10008064 step 3 |
| FR-063 | S4-R21 | A no-charge line on a billable work order counts 0.00 hours on either Hours option. Its Clocked Hrs still count, so its Labor Delta is minus its Clocked Hrs. | COVERED: 10006264 step 6 |
| FR-064 | S4-N1 | Clocked time outside a work order line (internal shop time) is not counted. | COVERED: 10006265 step 2 |
| FR-065 | S4-E1 | A clock-in still running counts 0.00 clocked hours until the technician clocks out. | COVERED: 10006266 step 3, 10006266 step 7 |
| FR-066 | S4-E2 | A clock-in flagged as a forgotten clock-out counts in full, from clock-in to the recorded clock-out. Timesheet Activities leaves these entries out; this report counts the… | COVERED: 10006267 step 3, 10006267 step 4 |
| FR-067 | S4-E3 | A line clocked by one technician but assigned to another goes by the clock: the technician who clocked it gets it. | COVERED: 10006268 step 3 |
| FR-068 | S4-E4 | A line clocked by a deleted and a living technician splits by clocked time as usual; the deleted technician's share goes to "Deleted technician". | COVERED: 10006269 step 3 |
| FR-069 | S4-E5 | A line nobody clocked that is assigned to a technician deleted while the line was finished goes to "Deleted technician", not Unassigned, until a manager takes them off (S… | COVERED: 10006270 step 3 |
| FR-069a | S4-E5a | Deleting a technician takes them off every line that is not finished. If nobody clocks such a line, the technicians still assigned share it evenly (S4-R2); with nobody le… | COVERED: 10008155 step 3, 10008157 step 3, 10008395 step 13 |
| FR-069b | S4-E5b | S4-E5, S4-E5a, S4-E5c and S4-E6 apply to technicians deleted once this report is released. For a technician deleted before then, a line nobody clocked goes to the technic… | COVERED: 10008166 step 8, 10008165, 10008167, 10008168, 10008403 |
| FR-069c | S4-E5c | Reopening a finished line does not take its deleted technicians off. While it is reopened, Edit Line shows each one as "Deleted technician" with an X. Selecting the X and… | PARTLY: 10008397 to 10008402 cover X, saved, nobody left, shared; add and take off together is missing; 10008402 cannot be set up (G-11) |
| FR-070 | S4-E6 | On a line nobody clocked, each deleted technician still on it counts as one technician in the even split, and their shares then add up on the "Deleted technician" row. A … | COVERED: 10006271 step 2, 10008400 step 5 |
| FR-071 | S4-E7 | Work whose clock record or assignment names a staff member of another organization goes to Unassigned; on a shared line, only that person's share does. Its hours and doll… | NOT BY HAND: S4-E7: no screen makes a clock record of another organization |
| FR-072 | S4-E8 | A line added to a work order after it was invoiced, and so not on that invoice, gets $0.00 Labor Invoiced and Parts Invoiced from it, except in the last case in S4-E11. T… | COVERED: 10008058 step 4, 10008064 step 4 (part on hold, automated) |
| FR-073 | S4-E9 | A part-line fee or discount stays on its own line only: with $300.00 of parts on Line A, $100.00 on Line B and a $40.00 discount on Line A's part, Line A gets $260.00 and… | COVERED: 10006258 step 4, 10008056 step 3 |
| FR-074 | S4-E10 | On the Completed tab, a work order whose lines were completed on different days and share a fee or discount is split within each date range on its own, so separate daily … | COVERED: 10008057 step 18 |
| FR-075 | S4-E11 | An invoice that names none of its work order's current billable lines (for example, its only line was later deleted) is shared among the billable lines that existed when … | COVERED: 10008064 step 3 (on hold, automated) |
| FR-076 | S5-R1 | Filter chips sit on the same row as the tabs, at its right end (S5-E3 covers when they do not fit), in this order: Date, Hours, Lines, Technician, Labor Rate, Location. T… | COVERED: 10006272 step 2, 10006225 step 2 |
| FR-077 | S5-R2 | Date offers Today, Yesterday, This week, Last week, This month, Last month, This quarter, Last quarter, This year and Last year. Default: This month. | COVERED: 10006273 step 3, 10006431 step 3 |
| FR-078 | S5-R2a | Picking two dates on the calendar in the same panel and clicking "Apply" makes a Custom range; there is no "Custom" entry in the list. | COVERED: 10006273 step 6 |
| FR-079 | S5-R3 | Each line is dated in the time zone of its work order's location, so it counts on the same day whoever runs the report and whatever location they are signed into. The Dat… | COVERED: 10006274 step 19, 10008052 step 9 |
| FR-080 | S5-R4 | A Custom range is at most 366 days. | COVERED: 10006276 step 7, 10006275 step 7 |
| FR-081 | S5-R5 | Hours offers "Estimated time" (default) and, for users with Full View (S5-N1), "Tech time". | COVERED: 10006277 step 3, 10006432 step 3 |
| FR-082 | S5-R6 | Lines offers "All lines" (default) and "Clocked lines only". | COVERED: 10006280 step 3 |
| FR-083 | S5-R7 | "Clocked lines only" drops every line nobody clocked, so no "Not clocked" line and no Unassigned row for unclocked work appear. A line clocked only by another organizatio… | COVERED: 10006281 step 4 |
| FR-084 | S5-R8 | Technician lists "Unassigned" first, then "Deleted technician", then the technicians A to Z. All are selected by default. As on every report's filter panels, the top row … | COVERED: 10006479 step 3, 10006282 step 3 |
| FR-085 | S5-R8a | "Clear selection" deselects every option in that panel, so the report shows the empty state until one is selected (S5-N5). "Clear all filters" restores Lines, Technician,… | COVERED: 10008062 step 5, 10008062 step 9, 10008062 step 13, 10006382 step 19 |
| FR-086 | S5-R9 | "Deleted technician" is an option only when it has work in the selected range and locations. | COVERED: 10006283 step 7 |
| FR-087 | S5-R10 | Technician lists only technicians with work in the selected date range and locations (for the current tab, Hours and Lines), whatever the Labor Rate filter keeps. | COVERED: 10006284 step 8 |
| FR-088 | S5-R11 | Deselecting a technician hides that row and removes its figures from Totals. Other technicians' shares do not change. | COVERED: 10006285 step 3 |
| FR-089 | S5-R12 | Labor Rate lists "No labor rate" first, then, A to Z, the labor rates of locations the user can access and the labor rates S5-R14 and S5-R14a add. All are selected by def… | COVERED: 10006287 step 3, 10006479 step 6 |
| FR-090 | S5-R13 | Labor rates that share a name (capitals and spaces ignored) are one option. | COVERED: 10006289 step 3 |
| FR-091 | S5-R14 | A deleted labor rate is listed under its old name, and only while a counted line uses it. Every labor rate with no location follows the same rule. | COVERED: 10006290 step 3, 10006287 step 3 |
| FR-092 | S5-R14a | A labor rate that a counted line uses but whose record no longer exists is listed as "Deleted labor rate". | NOT BY HAND: S5-R14a: deleting a labor rate keeps its record |
| FR-093 | S5-R15 | The Labor Rate filter keeps or drops whole lines by the line's labor rate: hours, labor and parts go with the line. | COVERED: 10006291 step 5, 10008169 step 4 |
| FR-094 | S5-R16 | A technician left with no counted line under the Labor Rate filter has no row. | COVERED: 10006292 step 5 |
| FR-095 | S5-R17 | Each labor rate alone adds back to the all-rates report, to the cent, except lines covered by S5-E5. | COVERED: 10006293 step 7 |
| FR-096 | S5-R18 | Location lists only the locations the user can access; "Select all" selects them all. Default: the active location. | COVERED: 10006294 step 3, 10006294 step 4 |
| FR-097 | S5-R19 | Several locations can be selected at once; the report then covers all of them. | COVERED: 10006295 step 4 |
| FR-098 | S5-R20 | Technician, Labor Rate and Location get a search box when they have more than 8 options ("Search technicians", "Search labor rates", "Search locations"). | COVERED: 10006296 step 5, 10006297 step 3 |
| FR-099 | S5-R21 | Every filter value is part of the page link, so a shared link opens the same view, except as S5-N2, S5-N6 and S5-E2 say. The link always names the locations, also when th… | COVERED: 10006298 step 18, 10008169 |
| FR-100 | S5-N1 | Without 'Work Orders → View mode → Full View', Hours offers only "Estimated time". | COVERED: 10006278 step 3, 10006436 step 3 |
| FR-101 | S5-N2 | A link carrying "Tech time" opens on "Estimated time" for a user without 'Work Orders → View mode → Full View'. | COVERED: 10006279 step 7 |
| FR-102 | S5-N3 | A user with access to one location does not see the Location chip. | COVERED: 10006299 step 2 |
| FR-103 | S5-N4 | A Custom range over 366 days is not applied; the panel shows "Range: N days (max 366)", where N is the picked range's day count. | COVERED: 10006276 step 7 |
| FR-104 | S5-N5 | Deselecting every technician, every labor rate or every location shows the empty state (S9-R1). With every location deselected, the Location chip reads "No locations". | COVERED: 10008054 step 5, 10008055 step 5 |
| FR-105 | S5-N6 | A link that names a location the user cannot access opens the report on the default location (S5-R18), with the line "A location in this link is not available to you." | COVERED: 10008075 step 8, 10008074 step 5 |
| FR-106 | S5-E1 | When the Technician filter is narrowed, a technician who was not listed when the user last changed that filter comes in deselected after a date, Location, tab, Hours or L… | COVERED: 10008162 step 11, 10008404, 10008405 step 12, 10006300, 10008077 |
| FR-106a | S5-E1a | A link opened with a narrowed Technician filter treats the technicians listed when it opens as that last change, until the user changes the filter. | COVERED: 10008163 step 15 |
| FR-107 | S5-E2 | A link narrowed before a labor rate existed opens with that labor rate selected. | COVERED: 10006301 step 21 |
| FR-108 | S5-E3 | At 1,024px wide or more, when the chips do not all fit beside the tabs, they move to their own line under the tabs, left-aligned with the title, and wrap onto more lines.… | COVERED: 10006302 step 2, 10006430 step 2 |
| FR-109 | S5-E4 | A counted line whose labor rate belongs to a location the user cannot access is never labeled "Deleted labor rate", and that rate is not a Labor Rate option (S5-R12). | COVERED: 10006303 step 3 |
| FR-110 | S5-E5 | Such a line counts while every labor rate is selected and drops out when the Labor Rate filter is narrowed, so S5-R17 holds for every labor rate the filter lists. | COVERED: 10006303 step 5 |
| FR-111 | S6-R1 | Each technician row has a chevron that shows or hides that technician's lines. | COVERED: 10008146 step 8, 10008149 step 7 |
| FR-112 | S6-R2 | The chevron in the header expands or collapses every technician. | COVERED: 10006305 step 4, 10006442 step 3 |
| FR-112a | S6-R2a | Opening one technician loads their first 500 lines; scrolling to the end loads the next 500. | COVERED: 10008160 step 6 |
| FR-112b | S6-R2b | Up to 10,000 lines in all, Expand all loads every line together. Above that, it loads the technicians at the top of the report first and the others as they come on screen… | COVERED: 10008159 step 7, 10008158 step 7 |
| FR-113 | S6-R3 | While the user scrolls an expanded technician's lines, that technician's row stays pinned under the column headers, as on the A/R and A/P aging reports. The pinned row sh… | COVERED: 10006306 step 4, 10006483 step 4 |
| FR-114 | S6-R4 | The next technician's row pushes the pinned row off when it reaches the column headers. | COVERED: 10006307 step 4, 10006441 step 4 |
| FR-115 | S6-R5 | The pinned row's chevron collapses that technician. | COVERED: 10006308 step 4 |
| FR-116 | S6-R6 | Lines show newest first by default. | COVERED: 10008146 step 11, 10006309 step 3 |
| FR-117 | S6-R7 | A line shows Date, Work Order (Completed) or Invoice (Invoiced), Customer, WO Line, Location (when shown), its hours, Clocked Hrs, Labor Delta, ELR, Billed Labor Rate, la… | COVERED: 10006310 step 3, 10006311 step 4 |
| FR-118 | S6-R8 | Date is the date the line counts on (S3-R3 to S3-R5), as "Oct 27 2025", in the time zone of the line's location (S5-R3). | COVERED: 10008053 step 11, 10006310 step 3 |
| FR-119 | S6-R9 | On Invoiced, Invoice shows the invoice number with its location prefix, e.g. "S2-12305". | COVERED: 10006311 step 4, 10008102 step 4 |
| FR-120 | S6-R9a | On Completed, Work Order shows the work order number with its location prefix, as the work order shows it, e.g. "S2-12305", on every line, invoiced or not. A work order o… | COVERED: 10006312 step 3, 10008102 step 4 |
| FR-121 | S6-R10 | Labor Delta on a line is its hours minus its Clocked Hrs, on every line: a 1.00-hour line nobody clocked shows +1.00. | COVERED: 10006313 step 3, 10006310 step 3 |
| FR-122 | S6-R11 | ELR on a line is its labor ÷ its Clocked Hrs. | COVERED: 10006310 step 3 |
| FR-123 | S6-R12 | Billed Labor Rate is the line's labor rate per hour, as money. | COVERED: 10006310 step 3 |
| FR-124 | S6-R13 | Jobs is blank on a line; Billed Labor Rate is blank on a technician row. | COVERED: 10006444 step 5, 10006314 step 3 |
| FR-125 | S6-R14 | A line nobody clocked shows the "Not clocked" tag in its Technician cell. | COVERED: 10006315 step 3, 10006475 step 5 |
| FR-126 | S6-R14a | A line with a clock-in flagged as a forgotten clock-out (S4-E2) shows the "Forgotten" tag in its Technician cell, styled as on Timesheet Activities. Its tooltip reads "Fo… | COVERED: 10006267 step 4, 10008069 step 3 |
| FR-127 | S6-R15 | On Invoiced, Invoice links to the work order's Finance page when the user has 'See Financial Data', 'Invoicing & Payments → View' and 'Work Orders → View', and the line i… | COVERED: 10006316 step 5 |
| FR-128 | S6-R15a | On Completed, Work Order links to the work order's Lines page when the user has 'Work Orders → View' and the line is at the signed-in location. | COVERED: 10006317 step 4 |
| FR-129 | S6-R16 | Customer links to the customer when the user has 'Customers → View'. | COVERED: 10006318 step 3, 10006437 step 3 |
| FR-130 | S6-R17 | Technician, Customer, WO Line and Location stay on one line with an ellipsis; the full text shows on hover. | COVERED: 10006319 step 3, 10006468 step 3 |
| FR-131 | S6-R18 | Expand all on a year at one location opens every technician within 1 second of the click, with a loading indicator under each until its lines arrive. | COVERED: 10006320 step 5 |
| FR-131a | S6-R18a | With up to 10,000 lines in all, every line is loaded within 10 seconds of the click. | COVERED: 10008158 step 7 |
| FR-131b | S6-R18b | Above 10,000 lines, each technician row on screen right after the click shows its first 500 lines, or all of them if fewer, within 10 seconds. | COVERED: 10008164 step 1 |
| FR-131c | S6-R18c | The 10-second limits are checked on the staging site before release, not on the QA site. The 1 second in S6-R18 applies on both. | COVERED: 10008158 step 8, 10008164 step 3 |
| FR-131c (second use) | S6 error handling | A technician with more than 50,000 lines shows the too-many-lines message with Retry; any other failure shows the lines message with Retry and keeps the lines already loa | NOT BY HAND for over 50,000 lines of one technician; the "Something went wrong loading these lines." line with Retry is COVERED: 10008149 step 7, 10008160 |
| FR-132 | S6-N1a | On Completed, Work Order shows the empty-value dash only when the work order has no number, with no link. | NOT BY HAND: S6-N1a: every work order gets a number |
| FR-133 | S6-N2 | Without any one of 'See Financial Data', 'Invoicing & Payments → View' or 'Work Orders → View', the invoice number is plain text. | COVERED: 10008071 step 4, 10006321 step 4 |
| FR-134 | S6-N3 | A line at a location other than the one the user is signed into shows its invoice or work order number as plain text; its customer link still follows S6-R16. | COVERED: 10006322 step 8, 10006446 step 6 |
| FR-135 | S6-N3a | Without 'Work Orders → View', the work order number is plain text. | COVERED: 10006323 step 3 |
| FR-136 | S6-N4 | Without 'Customers → View', the customer name is plain text. | COVERED: 10006324 step 3 |
| FR-137 | S6-N5 | A line where the technician clocked under 0.01 hours shows the empty-value dash in ELR. | COVERED: 10006325 step 3 |
| FR-138 | S6-N6 | A work order with no customer shows "(No company)" in Customer, as plain text. | COVERED: 10006326 step 3 |
| FR-139 | S6-E1 | Changing the date, tab, Hours, Lines, Labor Rate or Location collapses every technician. Sorting does not. | COVERED: 10006327 step 6, 10006327 step 4, 10006328 step 4, 10006328 step 7, 10006328 step 10, 10006329 step 6, 10006329 step 10 |
| FR-140 | S7-R1 | Columns, left to right: Technician, Date, Work Order (Completed) or Invoice (Invoiced), Customer, WO Line, Location, Jobs, hours, Clocked Hrs, Labor Delta, ELR, Billed La… | COVERED: 10006330 step 2 |
| FR-141 | S7-R2 | Technician always shows and is not in Column Selection. | COVERED: 10006331 step 3 |
| FR-142 | S7-R3 | Location shows only when more than one location is selected, and is not in Column Selection. | COVERED: 10006332 step 2, 10006446 step 5 |
| FR-143 | S7-R4 | Every other column is in Column Selection, under the header the current tab and Hours chip give it: "Work Order" on Completed and "Invoice" on Invoiced for the number col… | COVERED: 10006331 step 3, 10006331 step 6, 10006331 step 10 |
| FR-144 | S7-R5 | Billed Labor Rate and Jobs start hidden; every other column starts shown, with Location as S7-R3 says. | COVERED: 10006333 step 3, 10006444 step 5 |
| FR-145 | S7-R6 | Showing or hiding a column never changes the column order. | COVERED: 10006334 step 5, 10006334 step 6 |
| FR-146 | S7-R7 | The last shown labor, parts or Subtotal column (Subtotal when shown) is pinned at the right and bold in the header, every row and Totals. | COVERED: 10006336 step 5, 10006335 step 2 |
| FR-147 | S7-R8 | When the table scrolls sideways, the other columns pass under the pinned column. | COVERED: 10006337 step 3, 10006445 step 3 |
| FR-148 | S7-R9 | Only the labor, parts and Subtotal columns can be pinned. With all three hidden, no column is pinned, even when ELR or Billed Labor Rate shows. | COVERED: 10006338 step 8 |
| FR-149 | S7-R10 | No column header wraps onto a second line. | COVERED: 10006339 step 3, 10006427 step 2 |
| FR-150 | S7-R11 | Every column has a fixed width, except that Customer and WO Line use spare width (S7-R23 to S7-R25); expanding, sorting, filtering or a long value never shifts a column. | COVERED: 10006340 step 3, 10006468 step 3 |
| FR-151 | S7-R12 | Every heading and value reads in full, except that Technician, Customer, WO Line and Location follow S6-R17. With the sidebar open and one location selected, the default … | COVERED: 10006341 step 3, 10006467 step 2 |
| FR-152 | S7-R13 | Clicking a header sorts by it. Text, dates, and invoice and work order numbers start ascending; figures start descending. A second click reverses. | COVERED: 10006343 step 4, 10008147 step 13 |
| FR-153 | S7-R14 | Default sort: Technician A to Z. | COVERED: 10006344 step 2, 10006427 step 2 |
| FR-154 | S7-R15 | Unassigned stays first and "Deleted technician" second, whatever the sort. | COVERED: 10006345 step 6, 10006212 step 3 |
| FR-155 | S7-R16 | Technician-row figures (hours, Clocked Hrs, Labor Delta, ELR, Jobs, money) sort the technicians. | COVERED: 10006343 step 3, 10006447 step 4 |
| FR-156 | S7-R17 | Line columns (Date, Work Order or Invoice, Customer, WO Line, Location, Billed Labor Rate) sort lines inside each technician; technicians stay A to Z. | COVERED: 10006346 step 4 |
| FR-157 | S7-R18 | Figure columns a line also shows sort its lines too. | COVERED: 10008147 step 10, 10006348 |
| FR-158 | S7-R19 | Names ignore capitals and accents; two names that differ only in an accent sort by spelling, the plain letter first from A to Z. Dates sort by the day shown. | COVERED: 10006349 step 4, 10008096 step 5 |
| FR-159 | S7-R20 | Invoice (Invoiced) and Work Order (Completed) sort by the number after the location prefix, in number order ("S2-99" before "S2-100"); the prefix does not change the orde… | COVERED: 10006350 step 4, 10006351 step 9 |
| FR-160 | S7-R21 | Empty values sort last in both directions. Ties fall back to technician name, or for lines to the invoice number (Invoiced) or work order number (Completed), then the def… | COVERED: 10006353 step 3, 10006352 step 4 |
| FR-161 | S7-R22 | The column choice, sort and tab are remembered in the browser. The other filters are not; they live in the page link only. | COVERED: 10006354 step 12 |
| FR-162 | S7-R23 | Customer is never narrower than 98px. When the window is wider than the table needs, the spare width goes to Customer first, until Customer is 190px wide (about 28 charac… | COVERED: 10006355 step 3, 10006448 step 3 |
| FR-163 | S7-R24 | The Customer column's growth never changes the window width at which the table starts to scroll sideways (S7-R12). | COVERED: 10006355 step 4, 10006341 step 3 |
| FR-164 | S7-R25 | With WO Line hidden, Customer keeps its 98px width and the spare width spreads as before. | COVERED: 10006356 step 6 |
| FR-165 | S7-N1 | A window narrower than about 1,640px with the sidebar open, an optional column turned on, or the Location column scrolls the table sideways; the pinned column stays in vi… | COVERED: 10006342 step 9, 10006467 step 2 |
| FR-166 | S8-R1 | The export menu (three dots, top right) offers "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)" and "Download Expanded View (CSV)". | COVERED: 10006357 step 3, 10006449 step 3 |
| FR-167 | S8-R2 | Summary holds technician rows and Totals. Expanded also holds every line under its technician. | COVERED: 10006359 step 5, 10006358 step 5 |
| FR-168 | S8-R3 | An export carries the screen's tab, filters, sort and shown columns, and the same figures for the same data. If the data changed after the report was loaded, the export h… | COVERED: 10006358 step 5, 10006361 step 11 |
| FR-169 | S8-R4 | Export columns use the screen's order, headers and rules, except as S8-R4a to S8-R6 say. Expanded's number column is "Work Order" with the location-prefixed work order nu… | COVERED: 10006360 step 6, 10006359 step 5 |
| FR-170 | S8-R4a | In the Expanded CSV, every line row repeats the name on its technician row in Technician, "Unassigned" and "Deleted technician" included. A "Clock Status" column follows … | COVERED: 10008080 step 5, 10006379 step 5 |
| FR-171 | S8-R5 | Summary leaves out the line-only columns: Date, Work Order or Invoice, Customer, WO Line, Location and Billed Labor Rate. | COVERED: 10006358 step 5 |
| FR-172 | S8-R6 | Location is included in the Expanded export when more than one location is selected. | COVERED: 10006362 step 5, 10006362 step 11 |
| FR-173 | S8-R7 | When the screen shows them, Unassigned is the first row in every export, then "Deleted technician", with the same labels as the screen. | COVERED: 10006363 step 5, 10006379 step 5 |
| FR-174 | S8-R8 | The PDF title reads "Technician Production Report". | COVERED: 10006358 step 5, 10006450 step 5 |
| FR-175 | S8-R9 | Header lines, in order: "Date Range: Jan 1, 2026 - Jan 31, 2026", "Tab: Completed" or "Tab: Invoiced", "Hours: Estimated time" or "Hours: Tech time", "Lines: All lines" o… | COVERED: 10006364 step 5, 10006361 step 11 |
| FR-176 | S8-R10 | When the Technician filter is narrowed, a "Technicians:" line follows, listing the shown rows (Unassigned first, then Deleted technician, then A to Z). | COVERED: 10006365 step 8 |
| FR-177 | S8-R11 | When the Labor Rate filter is narrowed, a "Labor Rates:" line follows, listing the kept options ("No labor rate" first, then A to Z). | COVERED: 10006366 step 8 |
| FR-178 | S8-R12 | The last header line is "Locations: All locations" or "Locations:" with the covered location names. "All locations" means every location the user can access. | PARTLY: 10006367 step 8 covers "All locations"; the named-location line only for a user with two locations (G-06) |
| FR-179 | S8-R13 | The CSV repeats the same header lines, word for word, above its table. | COVERED: 10006368 step 7, 10006365 step 8 |
| FR-180 | S8-R14 | The PDF reads like the screen: landscape (portrait when it has seven columns or fewer), the pinned column bold, technician rows bold, Labor Delta green (#21ba45) or red (… | COVERED: 10006369 step 5, 10008083 step 12 |
| FR-181 | S8-R15 | The CSV holds plain numbers (no "$", "/hr" or thousands separators) and no color; Labor Delta keeps its sign (+1.50, -1.50, 0.00). | COVERED: 10006370 step 5, 10006452 step 5 |
| FR-182 | S8-R16 | In the CSV, a figure with no value is an empty cell. | COVERED: 10006371 step 5, 10006475 step 5 |
| FR-183 | S8-R17 | Exports trim spaces before and after each text value, as the screen shows it. | COVERED: 10006372 step 5, 10006470 step 8 |
| FR-184 | S8-R18 | File names: "technician-production-summary-<range>" or "technician-production-expanded-<range>", with ".pdf" or ".csv". For a preset, <range> is its name, e.g. technician… | COVERED: 10006373 step 4, 10006373 step 10 |
| FR-185 | S8-R19 | On success, a toast shows "Success" with "Data exported successfully." and fades after 5 seconds. | COVERED: 10006374 step 4, 10006358 step 4 |
| FR-186 | S8-R20 | While an export runs, its menu item shows a spinner and cannot be clicked again. | COVERED: 10006375 step 6, 10006375 step 7 |
| FR-187 | S8-N1 | With no rows on screen, no file is made; a warning toast shows "Empty export" with "Export didn't yield any results" and fades after 5 seconds. | COVERED: 10006376 step 9 |
| FR-188 | S8-N2 | A PDF over 1,000 rows (technician plus line rows; Totals not counted) is refused with a red error toast that fades after 5 seconds: "This report is too large for PDF. Exp… | COVERED: 10006377 step 6, 10006453 step 6 |
| FR-189 | S8-N3 | A CSV over 50,000 rows is refused: "This report is too large to export. Narrow the date range or filters, then try again." | PARTLY: 10006378 step 4 covers the refusal and the words, not the fading (G-15) |
| FR-190 | S8 error handling | If an export fails for any other reason, a toast shows the reports' shared wording "This report is too large to export. Narrow the date range or filters, then try again."… | GAP: G-07 |
| FR-191 | S9-R1 | With no rows, the table shows "No record matches these filters" and "Try changing filters to widen your results." | COVERED: 10006380 step 5, 10008055 step 5 |
| FR-192 | S9-R2 | The empty state shows "Clear all filters" when Lines, Technician, Labor Rate or Location differs from its default. | PARTLY: Technician 10006380 step 5, Location 10008054, Labor Rate 10008055, date only 10006381 step 7; Lines alone missing (G-13) |
| FR-193 | S9-R3 | "Clear all filters" restores Lines, Technician, Labor Rate and Location to their defaults, and keeps Date, the tab and Hours. | COVERED: 10006382 step 19 |
| FR-194 | S9-R4 | The report only shows lines at locations the user can access, on screen and in exports. | COVERED: 10006383 step 5 |
| FR-195 | S9-R5 | A top-right location switch keeps the tab, every filter and the Location selection. | PARTLY: 10006384 step 9: tab, Date and Location only (G-12) |
| FR-196 | S9-R6 | After a location switch, a technician the user deselected stays deselected whenever listed again; the switch never changes which listed technicians are selected. | COVERED: 10006385 step 8 |
| FR-197 | S9-R7 | While the report loads, the previous rows stay on screen until the new ones arrive. | COVERED: 10006386 step 4, 10008065 step 4 |
| FR-198 | S9-N1 | A request for "Tech time" from a user without 'Work Orders → View mode → Full View' is refused with "Access denied.", on screen data and exports alike. | NOT BY HAND: S9-N1: the screen never sends this request; the option being absent is covered by 10006278 step 3 |
| FR-199 | S9-N2 | A date range over 366 days (S5-R4) is refused with "Date range cannot be over one year." | COVERED: 10006387 step 10 |
| FR-199a | S9-N3 | One user can have 4 requests of this report running at once, and one organization 8. Loading the report, each load of lines and each export count as one request. A reques… | NOT BY HAND: S9-N3: needs more reports at once than one person can start; limits are higher on QA and staging |
| FR-200 | S9-E1 | The report shows current data; opened again within 30 seconds, it may still show the figures it had before. A line reopened and completed again moves to its new completio… | COVERED: 10006388 step 14, 10008406 |
| FR-201 | S9-E2 | A work order whose customer belongs to another organization still counts: its lines show "(No company)" in Customer, as plain text, so Labor and Parts match Sales By Cust… | NOT BY HAND: S9-E2: no screen makes a customer of another organization; "(No company)" itself is covered by 10006326 step 3 |
| FR-202 | S9 error handling | If the report cannot load because of a server error, the app's standard error toast shows "Ooooops! An error occurred" with "Contact support for more information". Above  | COVERED: 10008150 steps 6 and 8 (message and Retry). The extra standard toast after a server error: NOT BY HAND |
| FR-203 | S10-R1 | The report uses the reports' shared page layout, as on Sales By Customer and Sales By Representative: the toolbar, column headers, rows and Totals row sit on the page bac… | COVERED: 10006389 step 3 |
| FR-204 | S10-R2 | The page keeps a 30px margin left and right and 20px above the title; the table has square corners. | COVERED: 10006390 step 3 |
| FR-205 | S10-R3 | 24px separates the last row of tabs and filters from the column headers. | COVERED: 10006391 step 2 |
| FR-206 | S10-R4 | In dark mode the page, toolbar, column headers and rows all take the app's dark background; the pinned column follows its row. | COVERED: 10006392 step 3, 10006461 step 3 |
| FR-207 | S10-R5 | Labor Delta keeps the same green and red in dark mode. | COVERED: 10006393 step 3 |
| FR-208 | S10-R6 | The "Not clocked" tag shows in the muted text color, smaller than the row text. | COVERED: 10006394 step 3, 10006438 step 3 |
| FR-209 | S10-N1 | Below 1024px wide, the filters show as the mobile chip row under the tabs; no other mobile layout is provided. | COVERED: 10006395 step 4 |
| FR-210 | S11-R1 | My Timesheets shows one summary card under the title and the Date Range chip, above the table. | COVERED: 10008407 step 2, 10006396 step 2 |
| FR-211 | S11-R2 | The card has up to three sections, in this order: "Clocked Hours", "Completed Hours", "Invoiced Hours". Each is a bold heading over rows with the label on the left and th… | COVERED: 10006396 step 2, 10008396 step 10 |
| FR-212 | S11-R3 | Clocked Hours has one row, "WO Hours": the user's own time clocked on work orders in the date range at the signed-in location. Internal time is not counted. | PARTLY: 10006397 step 2: internal time left out; second location missing (G-08) |
| FR-213 | S11-R4 | WO Hours always equals the WO Hours figure in the table's Totals row. | COVERED: 10006398 step 2, 10006399 step 5 |
| FR-214 | S11-R5 | The table's Totals row shows the whole date range's WO Hours, Internal Hours and Total Hours (WO Hours plus Internal Hours), whatever rows have loaded so far. Only hours … | PARTLY: 10006399 steps 5 and 6: whole range; Internal and Total Hours never against known values (G-16) |
| FR-214a | S11-R5a | A finished clock-in that reaches or passes midnight at the location has one row per day, for the days inside the date range, each with that day’s hours. Any other clock-i… | COVERED: 10008161 step 2 |
| FR-215 | S11-R6 | Completed Hours is the user's own hours on this report's Completed tab for the same dates, with only the signed-in location selected, Lines "All lines" and every labor ra… | PARTLY: 10006400 step 2; second location missing (G-08) |
| FR-216 | S11-R7 | Invoiced Hours is the same on this report's Invoiced tab. | PARTLY: 10006401 step 2; second location missing (G-08) |
| FR-217 | S11-R8 | For a user whose role has 'Work Orders → View mode → Tech view', Completed Hours and Invoiced Hours each show one row, "Tech Time": the report's figure with Hours "Tech t… | COVERED: 10006402 step 2, 10006466 step 2 |
| FR-218 | S11-R9 | For a user whose role has 'Work Orders → View mode → Full View', each shows two rows, "Tech Time" and then "Estimated Time": the report's figures with Hours "Tech time" a… | COVERED: 10006396 step 2, 10006400 step 2 |
| FR-219 | S11-R10 | Every figure has two decimals; zero shows as "0.00", never blank. Hours of 1,000 or more show a comma (1,668.56), on the card and in the table. | COVERED: 10006403 step 2, 10008063 step 4 |
| FR-220 | S11-R11 | Changing the Date Range updates every figure on the card. | COVERED: 10006404 step 4, 10008066 step 7 |
| FR-221 | S11-R12 | The card shows hours only: no dollars, icons, captions or tooltips, and nothing on it can be clicked. | COVERED: 10006405 step 2, 10006462 step 2 |
| FR-222 | S11-R13 | When the page first opens, the card appears once the Clocked Hours have loaded. After that, each figure shows a loading placeholder while it loads; the card never shows a… | COVERED: 10006406 step 2, 10008066 step 7 |
| FR-223 | S11-R14 | On a phone-width screen the sections stack top to bottom, with a divider line between sections. | COVERED: 10006407 step 2, 10006465 step 2 |
| FR-224 | S11-R15 | A user only ever sees their own figures. | COVERED: 10006408 step 2 |
| FR-225 | S11-N1 | A user whose role has neither view mode (no Work Orders access) sees the Clocked Hours section only. | COVERED: 10006409 step 2 |
| FR-226 | S11-N3 | With only one date picked on the calendar, nothing is applied: the card and the table keep showing the last applied range. | COVERED: 10006411 step 6 |
| FR-227 | S11-N4 | A user without the "Time Clock" toggle cannot open My Timesheets, as today. | PARTLY: 10006412 step 1: menu only, link not tried (G-14) |
| FR-227a | S11-N5 | Completed and Invoiced Hours load together, as one request. One user can have 2 of these running at once, and one organization 6. If it is refused over either limit, the … | NOT BY HAND: S11-N5: needs three loads at the same moment |
| FR-228 | S11-E1 | A clock-in still open 24 hours or more after it started, or flagged as a forgotten clock-out (S4-E2), is listed in the table but not counted in WO Hours or the Totals row… | PARTLY: 10008085, 10008086 for work order clock-ins; a forgotten internal clock-in is missing (G-17) |
| FR-229 | S11-E1a | That row shows the "Forgotten" tag, with the tooltip "Forgotten clock-out: open more than 24 hours, not counted.", and its hours are struck through with "Not counted" und… | COVERED: 10008085 step 5, 10008086 step 4 |
| FR-230 | S11-E1b | A clock running for less than 24 hours counts up to now. | COVERED: 10006413 step 4 |
| FR-231 | S11-E2 | In Completed and Invoiced Hours, a line shared with other technicians counts only this user's share, split as in Story 4. | COVERED: 10006408 step 2 |
| FR-232 | S11-E3 | A top-right location switch takes the user to Work Orders, as it does from My Timesheets today, so the card never shows another location's figures. | COVERED: 10006414 step 3 |
| FR-233 | S11 error handling | If Completed or Invoiced Hours cannot load, the card shows "Something went wrong loading this report. Please try again." in place of those sections, and Clocked Hours sti… | COVERED: 10008396 step 11 |
| FR-233a | S11 error handling | If Completed and Invoiced Hours are still refused after those tries (S11-N5), the card shows "Too many production hours are loading at once. Please try again in a moment.… | NOT BY HAND: S11-N5: the message of the same limit |
| NFR-001 | - | A year at one location within 5 seconds | PARTLY: 10006222 (G-04) |
| NFR-002 | - | Expand all: 1 second, then 10 seconds | COVERED: 10006320 step 5 (on hold, not manual), 10008158 step 7 and 10008164 on staging |
| NFR-003 | - | Row limits of the exports | COVERED for PDF: 10006377 step 6. PARTLY for CSV: 10006378 (G-15) |
| NFR-004 | - | 366 days | COVERED: 10006275 step 7, 10006276 step 7, 10006387 step 10 |
| NFR-005 | - | Only the user's organization and locations | COVERED for locations: 10006383 step 5, 10006294 step 3. Other organizations: NOT BY HAND |
| NFR-006 | - | Permissions | COVERED: 10006204 step 3, 10006278 step 3, 10006279 step 7. The refusal of a hand-made request: NOT BY HAND |
| NFR-007 | - | No flag, nothing to migrate, read only | COVERED: 10006205 step 2, 10008407, 10006415. Contradicted by a precondition in 10006198 (G-01) |

FR totals: COVERED 221, PARTLY 14, NOT BY HAND 11, GAP 1.

### C2. Plan decisions, risks, limits, manual checks and release notes

| Item | Verdict |
|---|---|
| D1 fresh figures, 30 seconds | COVERED: 10008406 step 8; every test that changes data waits 30 seconds |
| D2, D3, D4, D7, D17, D20, D28 (how the data is read) | NOT BY HAND: nothing to see; their results are the figures tests of Story 4 |
| D5 two-step split, largest remainder | COVERED: 10006261 step 5, 10008057 step 18, 10008154 |
| D6 invoiced money from the invoice | COVERED: 10006253 step 4, 10006254 step 4, 10006258 step 4 |
| D8 each location's own day | COVERED: 10006274 step 19, 10008052, 10008053 step 11 |
| D9 an export after midnight keeps the screen's dates | NOT BY HAND in practice: needs the tester at midnight. Low risk |
| D10 366 days | COVERED: 10006275, 10006276 |
| D11 same refusal for unknown and foreign ids | NOT BY HAND: a location of one's own organization is COVERED by 10008073 to 10008075 |
| D12 a labor rate of a closed location | COVERED: 10006303 steps 3 and 5 |
| D13 short links, long id lists | COVERED: 10008169, 10006293, 10006298 step 18 |
| D14 filter after the split | COVERED: 10006285 |
| D15 everything unticked shows the empty state | COVERED: 10008054, 10008055, 10006286, 10008062 |
| D16 export only from a settled screen | GAP: G-09 |
| D18 Tech time refused by the server | NOT BY HAND |
| D19 own hours only | COVERED: 10006408 step 2 |
| D21 Totals for the whole range | COVERED: 10006399 step 6; values G-16 |
| D22 Customer grows first | COVERED: 10006355 step 3 |
| D23 Forgotten on both pages | COVERED: 10006267, 10008085, 10008086, 10008094 to 10008100 |
| D24 labor rates without a location | COVERED: 10006290 step 3, 10006287 |
| D25 link with a closed location | COVERED: 10008073, 10008074, 10008075, 10008087 |
| D26 Expanded CSV repeats the technician | COVERED: 10008080 step 5, 10008082 |
| D27 lines load on opening | COVERED: 10008146, 10008159, 10008160 |
| D29 line refusals | NOT BY HAND (10,000 and 50,000 lines); its replacement, each technician on its own, is COVERED by 10008159 and 10008164 |
| D30 limit of 4 per user, 8 per organization | NOT BY HAND |
| D31 deleting a technician | COVERED: 10008155 to 10008157, 10008394, 10008395; finished lines on other screens: G-29 |
| Migration: old deletions | COVERED on staging: 10008165 to 10008168, 10008403 |
| Release note: other reports' "too large" error gets a code, words unchanged | No test. Low risk: the message is the same; G-07 would show it for this report |
| Shared code: pinned row, header row, filter links | GAP: G-10 |
| Shared code: long page addresses on every page | COVERED for this report only: 10008169 |
| CSV formula protection | QUESTION: G-27 |
| Known limit: daily cents | COVERED: 10008057 |
| Known limit: pricing one by one | NOT BY HAND: only slower |
| Known limit: old forgotten entries carry no tag | COVERED: 10008099, 10008100 |
| Known limit: 30 seconds | COVERED: 10008406 |
| Known limit: clock record without a location | NOT BY HAND |
| Known limit: bare invoice number | COVERED: 10008101 to 10008104 |
| Known limit: accents | COVERED: 10008096, 10008097 |
| Known limit: mobile filter row | COVERED: 10006395 step 4 |
| Rollback pairings of old and new versions | NOT BY HAND: a release step of the developers |
| Manual check 1 (Sales By Customer) | COVERED: 10006262 step 6 |
| Manual check 2 (Technician Efficiency) | COVERED: 10006421 |
| Manual check 3 (shared, unclocked, unassigned) | COVERED: 10006244, 10006245, 10006246 |
| Manual check 4 (four downloads) | COVERED: 10006358 to 10006361 |
| Manual check 5 (no Full View) | COVERED: 10006278, 10006279 |
| Manual check 6 (card equals report) | COVERED: 10006398, 10006400, 10006401; second location G-08 |
| Manual check 7 (other location) | COVERED: 10006322 step 8 |
| Manual check 8 (forgotten) | COVERED: 10006267, 10008080, 10008085, 10008090 to 10008095, 10008099, 10008100 |
| Manual check 9 (closed location) | COVERED: 10008074 step 5 |
| Manual check 10 (dark, narrow) | COVERED: 10006392, 10006341, 10006395 |

### C3. The PO's answers (newest dated answer wins)

| Answer | Test(s) and what they expect | Verdict |
|---|---|---|
| 14 Dec: Q1 | 10006200 | OK |
| 14 Dec: Q2, Q3 | 10006341; 10006330, 10006310 | OK (retired D-90, 91, 92, 96 replaced) |
| 14 Dec: Q4 (All technicians) | 10006479, 10008062 | Replaced by the PRD: "Select all" and "Clear selection"; tests follow the PRD |
| 14 Dec: Q5, Q6, Q7 | 10006480; 10006481; 10006450, 10006451 | OK |
| 14 Dec: Q8 | 10006306, 10006483 | OK |
| 14 Dec: Q9 (367 days) | 10006387 | Report OK; My Timesheets part: G-28 |
| 14 Dec: Q10, Q11 | 10006326; 10006258 | OK |
| 14 Dec: Q12 | none | NOT BY HAND |
| 14 Dec: Q13 | 10006237, 10006263 | OK, on hold (automated) |
| Validation page q1 to q3 | 10006262; 10006267, 10008069, 10008070, 10008088; 10008085, 10008086, 10008089 | OK |
| q4 (clock-in over midnight) | 10008084 | Replaced by question 32; test follows the newer answer |
| q5, q6 | 10006413; 10006316, 10006321, 10006322, 10008071, 10008072 | OK |
| q7, q8 | 10008073; 10008074, 10008075, 10008087 | OK |
| q9, q10 | 10006300, 10008077 to 10008079; 10006287, 10006290 | OK (q9 made sharper by question 33) |
| q11 | 10008080 to 10008082, 10006379, 10006475 | OK |
| q12 | 10008092 and its group | OK |
| t1 | S11-15 removed on purpose | OK |
| t10 | 10008098 (retired, on hold); 10006290 covers it | OK |
| Q15 to Q19 | 10006273, 10006411; 10008062, 10006382; 10008063; 10006451, 10008081; 10008064 | OK |
| Q20 | 10006259, 10008056 | OK; words: G-20 |
| Q21, Q22 | 10008094, 10008095, 10008099, 10008100; 10008090, 10008091, 10008093 | OK |
| Q23 | no test needed | OK |
| Q24 (30 seconds) | the wait is in all seven named tests | OK |
| Q25, Q26 | 10008101 to 10008104; 10008096, 10008097 | OK |
| Q27 (no switch) | 10006205, 10008407 | OK; 10006198 contradicts: G-01 |
| Q28 | 10008149, 10008150, 10008160 | OK |
| Q29 | 10006320, 10008158, 10008159, 10008164 | OK |
| Q30 | 10008155 to 10008157 | OK |
| Q31 | none | No longer applies (switch removed) |
| Q32 | 10008084, 10008161 | OK |
| Q33 | 10008162, 10008163 | OK; markers of 10008404 and 10008405: G-25 |
| Q34 | 10008165 to 10008168 | OK |
| Review 13 | 10008397 to 10008402 | PARTLY: G-11, G-05 |
| Review 14 | 10008396 | OK; the limit message itself NOT BY HAND |
| T12, T14, T16 | 10008406; 10008403; 10008404, 10008405 | OK |
| T13, T15 | no test needed | OK |

### C4. Tickets (TICKET-LEDGER.json)

| Ticket | Verdict |
|---|---|
| SV-13754 to SV-13763, SV-14146 (the 11 stories) | Every named test exists and belongs to that story. 65 live tests are missing from the rows (see the note under B) |
| SV-12778, SV-6302, SV-8260, SV-8245 | Covered through the stories; correct |
| SV-6563, SV-10880, SV-5510, SV-9474 | "No case" is right: the PRD leaves pay, clock-date dating, manual splits and Sales By Representative changes out |
| SV-15044 | 10008169, 10006293, 10006298 exist and match |
| SV-15130 | 10008394, 10008395 exist, match, and say what to see until it is fixed |
| SV-14847 | No row; add one |

### C5. The seven zero-leak checks (Rule 147)

| Check | Verdict |
|---|---|
| 1. Save with nothing changed | COVERED: 10008395 steps 6 and 7, 10008401. 10008153 changes the Description only |
| 2. A way back for every one-way change | COVERED: 10008398, 10008399, 10006388 step 14, 10006238 (invoice taken back), 10006263 (on hold). Replacing the deleted technician: G-11 |
| 3. A new status on every screen | QUESTION: G-29. "Forgotten" and "Not clocked" are covered on screen, PDF, CSV and My Timesheets |
| 4. Unchanged things stay unchanged | PARTLY: 10006415 to 10006425; pinned rows and links of other reports: G-10 |
| 5. PRD decision against requirement | G-26 (negative work order), G-27 (CSV), G-28 (366 days). No other conflict found |
| 6. Timing on one page | COVERED: 10008148, 10008065, 10008066, 10008147, 10006375 step 7. Download while loading: G-09 |
| 7. No silent failure | COVERED: 10008149, 10008150, 10008160, 10008396, 10006376 to 10006378. Failed download: G-07 |

### C6. Repeated facts across stories

| Fact | Verdict |
|---|---|
| First-time tab and default filters | Same words everywhere, but the remembered tab is not reckoned with: G-03 |
| Column order and headers per tab | Consistent; no Earned label on Invoiced or the other way round. G-18 |
| Messages | All quoted ones match PRD section 8 word for word. Not quoted in any test: "Too many lines to show…", "Too many reports are running at once…", "Too many production hours are loading at once…" and the server-error toast (all NOT BY HAND) |
| Permission names | G-23 |
| Menu paths | Consistent (Reports → Performance → Technician Production; your name → My Timesheets; "Change Location:") |
| File names | Consistent |
| Limits (366 days, 1,000 rows, 50,000 rows, 10,000 lines) | Consistent |
| 30-second wait | Present wherever data changes during a test |
| Button names | G-21 |
| When a ready date range takes effect | G-24 |
| Can a technician with clock time be deleted? | 10006269 says no, 10008402 needs it: G-05 |
| Is a switch needed for a new shop? | 10006205 and 10008407 say no, 10006198 says yes: G-01 |

## D. Tests with a finding

Only tests with a finding are listed; every other test of the 372 had none in this cross-check.

| Test | Finding |
|---|---|
| 10006198 (S1-02) Performance keeps the same order without Internal Work Orders | G-01 |
| 10006217 (S2-12) Negative labor and ELR show in brackets with a minus sign | G-26 |
| 10006222 (S2-17) A year of work at one location loads within 5 seconds | G-04 |
| 10006259 (S4-16) Parts Earned does not change when the work order is invoiced | G-20 |
| 10006260 (S4-17) Negative parts keep their minus amount | G-26 |
| 10006334 (S7-05) Turning a column off and on keeps the column order | G-18 |
| 10006364 (S8-08) Export header lines name the range, tab, hours, lines and locations | G-06 |
| 10006378 (S8-22) A CSV over 50,000 rows is refused | G-15 |
| 10006384 (S9-05) Switching location in the top bar keeps the tab and every filter | G-12 |
| 10006397 (S11-02) WO Hours counts only time clocked on work orders | G-16 |
| 10006399 (S11-04) The Totals row covers the whole range before every row loads | G-16 |
| 10006412 (S11-17) A user without Time Clock cannot open My Timesheets | G-14 |
| 10006440 (D-15) Design: Negative money shows in brackets in the normal text colour | G-26 |
| 10008061 (S2-20) A credited part is taken off the Totals row | G-26 |
| 10008146 (S6-39) A technician with over 500 lines shows every line as you scroll | G-24 |
| 10008147 (S6-40) Sorting a technician with over 500 lines sorts all of their lines | G-24 |
| 10008148 (S6-41) Changing the date while lines are still loading leaves no old lines behind | G-24 |
| 10008149 (S6-42) When a technician's lines cannot load, Retry loads them | G-24 |
| 10008150 (S9-11) When the report cannot load, it says so and Retry loads it | G-24 |
| 10008153 (S4-35) Saving a finished line again keeps a deleted technician's share | G-19 |
| 10008159 (S6-44) Expand all above 10,000 lines loads the technicians on screen first | G-24 |
| 10008160 (S6-45) When more lines cannot load while scrolling, the lines already shown stay | G-24 |
| 10008171 (OTHER) Technician Production opens from the Reports menu and shows its Totals row | G-02 |
| 10008172 (OTHER) My Timesheets card shows the Full View hours and follows a range change | G-02 |
| 10008173 (OTHER) My Timesheets card shows a technician their own Tech Time from Technician Production | G-02 |
| 10008394 (S4-44) SV-15130 - Editing an unfinished line does not put a deleted technician back on it | G-22 |
| 10008395 (S4-45) SV-15130 - A new lead technician keeps the line after a deleted technician and an edit | G-22 |
| 10008396 (S11-29) When Completed and Invoiced Hours cannot load, My Timesheets says so | G-24 |
| 10008397 (S4-47) Reopening a finished line does not take a deleted technician's share | G-21 |
| 10008398 (S4-48) Taking a deleted technician off a reopened line gives the others all of it | G-11, G-21 |
| 10008399 (S4-49) Taking the only, deleted technician off a reopened line makes it Unassigned | G-21 |
| 10008400 (S4-50) A technician added to a reopened line shares it with the deleted one | G-11, G-21 |
| 10008401 (S4-51) A deleted technician stays on a reopened line when the X is not saved | G-21 |
| 10008402 (S4-52) Clocked hours of a deleted technician stay theirs after the line is reopened | G-05, G-21 |
| 10008404 (S5-51) Unassigned comes in unselected when it appears in a narrowed Technician filter | G-25 |
| 10008405 (S5-52) Deleted technician comes in unselected when it appears in a narrowed filter | G-25 |

**G-03** (253 tests): 10006203, 10006214, 10006218, 10006219, 10006220, 10006221, 10006222, 10006223, 10008061, 10006226, 10006227, 10006228, 10006229, 10006230, 10006232, 10006234, 10006235, 10006238, 10006239, 10006244, 10006245, 10006246, 10006247, 10006248, 10006250, 10006251, 10006252, 10006253, 10006254, 10006255, 10006256, 10006258, 10006259, 10006260, 10006261, 10006264, 10006266, 10006267, 10006268, 10006269, 10006270, 10008056, 10008057, 10008058, 10008064, 10008090, 10006274, 10006275, 10006276, 10006278, 10006279, 10006281, 10006282, 10006283, 10006284, 10006285, 10006286, 10006287, 10006288, 10006289, 10006290, 10006291, 10006292, 10006293, 10006295, 10006296, 10006297, 10006298, 10006300, 10006301, 10006303, 10008052, 10008054, 10008055, 10008073, 10008074, 10008075, 10008076, 10008077, 10008078, 10008079, 10008162, 10008163, 10008169, 10008404, 10008405, 10006304, 10006305, 10006306, 10006307, 10006308, 10006309, 10006310, 10006311, 10006312, 10006313, 10006314, 10006315, 10006316, 10006317, 10006318, 10006319, 10006321, 10006322, 10006323, 10006324, 10006325, 10006326, 10006327, 10006328, 10006329, 10008053, 10008069, 10008070, 10008071, 10008072, 10008091, 10008092, 10008101, 10008102, 10008146, 10008147, 10008148, 10008159, 10006331, 10006334, 10006336, 10006337, 10006338, 10006339, 10006340, 10006342, 10006343, 10006345, 10006346, 10006347, 10006348, 10006349, 10006350, 10006351, 10006352, 10006353, 10006354, 10006355, 10006356, 10008096, 10008097, 10006357, 10006358, 10006359, 10006360, 10006361, 10006362, 10006363, 10006364, 10006365, 10006366, 10006367, 10006368, 10006369, 10006370, 10006371, 10006372, 10006373, 10006374, 10006375, 10006376, 10006377, 10006379, 10008080, 10008081, 10008082, 10008083, 10008093, 10008103, 10008104, 10006380, 10006381, 10006382, 10006384, 10006385, 10006386, 10006387, 10006388, 10008065, 10006389, 10006390, 10006391, 10006392, 10006394, 10006415, 10006421, 10006422, 10006423, 10006424, 10006428, 10006431, 10006432, 10006433, 10006434, 10006435, 10006436, 10006437, 10006438, 10006439, 10006440, 10006441, 10006442, 10006443, 10006444, 10006445, 10006446, 10006447, 10006448, 10006449, 10006450, 10006451, 10006452, 10006453, 10006454, 10006455, 10006456, 10006457, 10006460, 10006461, 10006469, 10006470, 10006471, 10006472, 10006473, 10006474, 10006475, 10006479, 10006480, 10006481, 10006483, 10008059, 10008060, 10008062, 10008087, 10008088, 10006263, 10008099, 10008149, 10008150, 10008158, 10008160, 10008167, 10008168, 10008403, 10008098, 10006320, 10006378

**G-23** (106 tests with a spelling that differs from the PRD): 10006206, 10006248, 10006250, 10006251, 10006259, 10006262, 10006264, 10008056, 10008153, 10006272, 10006274, 10006277, 10006278, 10006279, 10006287, 10006289, 10006294, 10006295, 10006296, 10006297, 10006298, 10006302, 10008052, 10008054, 10006310, 10006311, 10006312, 10006316, 10006317, 10006319, 10006321, 10006322, 10006323, 10006328, 10006329, 10008053, 10008071, 10008072, 10008101, 10008102, 10006330, 10006331, 10006332, 10006339, 10006342, 10006350, 10006361, 10006362, 10006367, 10008103, 10008104, 10006382, 10006383, 10006384, 10006385, 10006396, 10006397, 10006398, 10006399, 10006400, 10006401, 10006402, 10006403, 10006404, 10006405, 10006406, 10006407, 10006408, 10006409, 10006411, 10006413, 10006414, 10008066, 10008084, 10008085, 10008086, 10008094, 10008095, 10008407, 10006415, 10006421, 10006422, 10006423, 10006424, 10006425, 10006430, 10006432, 10006435, 10006436, 10006437, 10006446, 10006455, 10006460, 10006461, 10006462, 10006463, 10006464, 10006465, 10006466, 10006468, 10006474, 10006481, 10008062, 10008063, 10008089, 10008396
