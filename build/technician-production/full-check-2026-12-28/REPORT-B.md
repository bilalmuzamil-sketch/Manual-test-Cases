# REPORT B: Story 4 (how a line is credited) and the staging, skipped and run-at-the-end tests

Full check of 28 Dec 2026, Technician Production. Read only: nothing was changed in TMS, Jira, Confluence, Slack, the design or git. The test site and staging were not opened.

Counts: GAP 2, PARTLY 11, WRONG 4, UNRUNNABLE 3, WORDING 10, QUESTION 2. Total 32.

## A. Reading coverage

| File | Lines read |
|---|---|
| full-check-2026-12-28/BRIEF.md | 36 of 36 |
| sources/CONFLUENCE-1042710552-v43-read-2026-12-28.md (PRD v43) | 710 of 710 |
| sources/TECH-PLAN-1102970919-v11-read-2026-12-28.txt | 2,575 of 2,575 |
| PRD-VALIDATION-ANSWER-LEDGER.md | 57 of 57 |
| po-answers-2026-12-14, -25, -26, -27, -28 (7 files) | all lines |
| tests-B.txt (45 tests) | 1,722 of 1,722 |
| tests-S.txt (23 tests) | 849 of 849 |
| live-tests.txt | every title; searched with scripts for each gap; full text only of the tests outside my part that are named in this report |
| authoring/tp_lib.py, NOT_TESTABLE | lines 90 to 135 |
| Design boards (text): shared, unclocked, negative, deleted, forgotten | all text; pictures looked at: e_negative, g_deleted_lines, e_forgotten. The other pictures belong to the design part and were not opened by me |
| Staging records: staging-records-2026-12-27 and -28 (4 RECORDS files, S4-E5b notes) | all; the work order numbers, lines, names and dates in S4-40 to S4-43 and S4-46 match them |
| PROJECT-STATE.md, source-check notes, APP-ACTIONS-PLAYBOOK, LEARNINGS-INDEX | parts found by search |
| ShopView repository, develop of 14 Dec 2026 | only to see what a tester can do on screen (delete staff, clock in, split, button labels); never for an expected result |

Not found: a word-for-word copy of Chris Ward's answers 14 to 20 (24 and 25 Dec) in the po-answers folders; I used the quotes in source-check-2026-12-25/SALES-BY-TECHNICIAN-CHANGE-LIST.md.

## B. Findings

In a changed test, "old" is the present text and "new" replaces it. New tests use made-up names in the usual pattern (TP-<key> Ana, own customer, own work order). s = step.

| id | Kind | Test(s) | Source sentence | What is wrong | Exact fix |
|---|---|---|---|---|---|
| B-01 | WRONG | 10006262 (S4-19, totals match Sales By Customer) | S4-R20: "Labor Invoiced and Parts Invoiced totals equal Sales By Customer's Labor and Parts **for the same dates** and locations, to the cent, once its part sales are left out." S2-R1: the report opens with 'Date "This month"'. | Step 3 sets Sales By Customer to "Today", but no step sets Technician Production to Today: it opens on This month. The two totals then only agree when nothing else was invoiced at that location this month. A right app fails the test, or the tester "fixes" it alone. The only work order in the set-up has no fee, discount or supplies, so "to the cent, with fees and discounts" is not tried either. | After step 5 add two steps: "Click the Date chip." → "The Date panel opens."; "Click "Today"." → "The report shows today." Then "Click the Invoiced tab." Set-up, old: "labor $300.00 and parts $100.00." New: "labor $300.00 and parts $100.00. A $50.00 labor discount is on the line, a $25.00 part fee is on its part, and the work order carries $15.00 of shop supplies." (This work order then adds $250.00 labor and $125.00 parts to both reports.) |
| B-02 | WRONG | 10006261 (S4-18, three-way split) | S4-R19: "Hours round to 0.01 and labor and parts to the cent so each work order's shares add back exactly to its total (1.00 hour split three ways shows 0.34, 0.33 and 0.33)." | Step 5 says one and the same technician reads 0.34 **and** $33.34. No source says so; 10008154 (S4-36, the leftover cent stays put) treats them as possibly two people ("Write down who has 0.34 and who has $33.34"). A right app can fail this test. Parts of a line nobody clocked are also split nowhere in the suite (S4-R2 with S4-R19). | Old: "One of the three reads Estimated Hrs 0.34 and Labor Earned $33.34; the other two read 0.33 and $33.33. The three add back to 1.00 hour and $100.00." New: "One of the three reads Estimated Hrs 0.34, the other two 0.33. One of the three reads Labor Earned $33.34, the other two $33.33. Two of the three read Parts Earned $16.67, the third $16.66. The one with 0.34 may be another technician than the one with $33.34. The three add back to 1.00 hour, $100.00 labor and $50.00 parts." Set-up, old: "labor $100.00 and no parts"; new: "labor $100.00 and one $50.00 part". |
| B-03 | UNRUNNABLE | 10008402 (S4-52, clocked hours of a deleted technician after a reopen; on hold) | S4-E5c: "While it is reopened, Edit Line shows **each one** as "Deleted technician" with an X. … Clocked time always follows S4-R1 and S4-E4." | (1) The set-up cannot be made: Dan clocks 1.00 hour and is then deleted in Settings → Staff, but ShopView refuses to delete a technician who has clock entries (our own note in `po-answers-2026-12-26`: "a technician with clock entries cannot be deleted on the screens"; same check seen in the ShopView repository, message "Staff is being used elsewhere."). That is why 10006269 (S4-26) uses a ready-made record. (2) Step 6 "If "Deleted technician" has an X, click it. If it has none, go on" lets a missing X pass, although the PRD says every one has an X. | Set-up: replace the Dan clock and delete lines with "The record below is already on the test site; it cannot be made on the screens: work order … with "TP-S4-52 Line 1" (2.00 hours, $200.00), assigned to Ana and to a technician deleted after the line was finished, who clocked 1.00 hour on it." (the same way as Invoice S-19911 was made; one work order per run). Step 6, old: "If "Deleted technician" has an X, click it. If it has none, go on." New: "Click the X on "Deleted technician"." Step 5 result, add: ""Deleted technician" has an X." Step 15: "If there is a TP-S4-52 Ana row" stays. |
| B-04 | UNRUNNABLE | 10008057 (S4-30, daily reports a few cents apart) | S5-R10: "Technician lists only technicians with work in the selected date range and locations". S2-R1: the report opens on "This month". | The records are dated December 26 and 27, 2026. From January 1, 2027 the report opens on January, "TP-S4-30a Ana" is not in the Technician list and step 5 cannot be done. No step moves the calendar back to December. | Set the date first. After step 2 insert: "Click the Date chip." → "The Date panel opens."; "With the arrows beside the month and the year, show December 2026 in the calendar." → "The calendar shows December 2026."; "Click December 26." → "The start date is set."; "Click December 27." → "The end date is set."; "Click "Apply"." → "The report shows December 26 to 27, 2026." Then the present steps 3 to 14 (Technician chip, then each single day). The last part (both days together) stays as it is. |
| B-05 | UNRUNNABLE | 10006254 (S4-11, labor fee by labor price), 10006255 (S4-12, labor fee spread evenly), 10006269 (S4-26, deleted technician's clocked share) | S2-R1: opens on "This month"; the records are "dated Dec 26, 2026". | From January 1, 2027 the steps as written show no such technician. The date change is hidden in the preconditions ("first click the Date chip and pick …") and cannot be done there, because the report is not open yet; the right choice also changes with the day the test is run. | Delete "The report opens on This month. If you run this test after December 2026, first click the Date chip and pick the choice that covers that day (Last month in January 2027, Last year later in 2027)." After "Click Technician Production in the Performance group." add the steps: "Click the Date chip."; "With the arrows beside the month and the year, show December 2026 in the calendar."; "Click December 26, 2026."; "Click December 26, 2026 again."; "Click "Apply"." with the results "The Date panel opens."; "The calendar shows December 2026."; "The start date is set."; "The end date is set."; "The report shows December 26, 2026." |
| B-06 | WRONG | 10006271 (S4-28, each deleted technician counts as one); weaker in 10006269 (S4-26) | S4-E6: "their shares then add up on the "Deleted technician" row. A 3.00-hour line … gives Ana 1.00 and Deleted technician 2.00." S2-R4: the row "merges all of them". | The expected result reads the whole "Deleted technician" row: exactly 2.00 and $200.00. That row also holds every other deleted technician's work of the month, and 10006270 (S4-27) leaves 2.00 h / $200.00 on it at the same test location. 10008153 (S4-35) and 10006211 (S2-06) carry the guard "Use a location where no other deleted technician has a line completed this month"; this one does not. 10006269 has the same weakness at Location D once a second deleted technician has work there on that day. | 10006271: add a step 3 "Click the chevron on the "Deleted technician" row." with the result ""TP-S4-28 Line 1" is listed once under it with Estimated Hrs 2.00 and Labor Earned $200.00." and take the row figure out of step 2. 10006269: add "Click the chevron on the "Deleted technician" row." → ""Test-SV-13755 Shared Line" is listed with Estimated Hrs 1.00, Clocked Hrs 1.00 and Labor Earned $100.00." |
| B-07 | WRONG | 10008100 (S11-26, My Timesheets and an old long entry; staging) | S11-R5a: "A finished clock-in that reaches or passes midnight at the location has **one row per day**, for the days inside the date range, each with that day's hours." | The clock-in ran from Sep 10, 5:17 AM to Sep 14, 4:04 AM. Step 6 expects "The entry on work order S2-33016 is listed", one entry, and does not check the days. By S11-R5a there are five rows. A tester sees five rows and no word about them. "Go back to September 2026 … and click September 8" is also two actions in one step. | Step 6, old: "The entry on work order S2-33016 is listed with no "Forgotten" tag. Its hours are not struck through and there is no "Not counted"." New: "Work order S2-33016 is listed five times, once for each day: Sep 10 (18.72), Sep 11, 12 and 13 (24.00 each) and Sep 14 (4.07). None has a "Forgotten" tag, struck-through hours or "Not counted"." "WO Hours … read 94.79." stays (18.72 + 72.00 + 4.07 = 94.79). Step 4 becomes two steps: show September 2026; click September 8, 2026. |
| B-08 | PARTLY | 10006260 (S4-17, negative parts); same set-up in 10006217 (S2-12), 10008061 (S2-20), 10006440 (D-15) | S4-R18: "A work order whose parts net below $0.00 keeps the negative amount". Scenario 4: "A work order's parts net -$17.61 after a credited part. Its one technician shows Parts Invoiced (-$17.61)." Design board "Negative parts are kept": "S3-11305 has a credited wiper blade with no technician. It shows under Unassigned as (-$19.09) parts and is taken off the totals." | All four tests (10006217 for negative labor) add a second $100.00 line because "without it ShopView does not show the full negative amount". That set-up goes around the case the PRD and the design describe: a work order that is worth less than $0.00 as a whole. The PRD gives no such exception, so if the app cuts the amount there, no test finds it. The expected result has been bent to the app. | Two actions. (a) Take the sentence "It keeps the whole work order above $0.00; without it ShopView does not show the full negative amount." out of the four tests and tell the QA lead that this behaviour was seen (possible defect, or QUESTION B-27). (b) New test for "To be Run On Staging".<br>**Title:** A part credited back on its own keeps its minus amount<br>**Preconditions:** Sign in with 'Page Access → Reports', on staging, after this feature is deployed there, at Staging Lethbridge. Work order S3-11305 of Nov 13, 2025 has one line, "CREDIT WIPER BLADE 22"", no technician, no labor, and a credited part of -$19.09; nothing else is on it. Do not change it. (Staging was not opened in this check: confirm the record first.)<br>**Steps:** 1. Click Reports in the top menu. → The Reports menu opens.<br>2. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>3. Click the Date chip. → The Date panel opens.<br>4. With the arrows, show November 2025. → The calendar shows November 2025.<br>5. Click November 13. → The start date is set.<br>6. Click November 14. → The end date is set.<br>7. Click "Apply". → The report shows Nov 13 to 14, 2025.<br>8. Click the chevron on the Unassigned row. → S3-11305 is listed with Parts Earned (-$19.09) and Subtotal (-$19.09). |
| B-09 | PARTLY | none (S4-R18, second half) | S4-R18: "A work order whose parts net below $0.00 keeps the negative amount, **split by the same rules**." | Every test with negative parts has one technician on the line. A wrong split of a minus amount (sign lost, leftover cent on the wrong side) is not found. | New test. **Title:** Negative parts split between technicians keep their minus amounts<br>**Preconditions:** Sign in as a user whose role has 'Page Access → Reports', at the test location. Two technicians Ana and Ben. One work order: Line 1, Estimated time 3.00 hours, no labor, one $100.00 part with a $117.61 discount (parts net -$17.61); Line 2, Estimated time 1.00 hours, labor $100.00, no parts, assigned to a third technician, nobody clocks it. Ana clocked Line 1 for exactly 2.00 hours, Ben for exactly 1.00 hour. Both lines Complete today, not invoiced.<br>**Steps:** 1. Click Reports in the top menu. → The Reports menu opens.<br>2. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>3. Click the chevron on the Ana row. → Line 1 reads Parts Earned (-$11.74).<br>4. Click the chevron on the Ben row. → Line 1 reads Parts Earned (-$5.87). The two add back to -$17.61. |
| B-10 | GAP | none (10006270 S4-27 is the Completed tab, line Complete, work order open) | S4-E5: "For these deletion rules, a line is finished when it is Complete, **or its work order is Complete, Invoiced or Paid**." and "goes to "Deleted technician", not Unassigned". | No test looks at a deleted technician on the Invoiced tab, and none deletes a technician after the work order was invoiced. The case "line never marked Complete, but its work order is invoiced" is tested nowhere either: an app that only looks at the line's own status would take the technician off and pay nobody. | New test. **Title:** A technician deleted after invoicing keeps the line on both tabs<br>**Preconditions:** Sign in as a user whose role has 'Page Access → Reports', at the test location. One technician Ben. One work order with one approved line, Estimated time 2.00 hours, labor $200.00, no parts, assigned to Ben, nobody clocks it, Complete and invoiced today. After that, Ben is deleted (Settings → Staff, Delete).<br>**Steps:** 1. Click Reports in the top menu. → The Reports menu opens.<br>2. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>3. Click the chevron on the "Deleted technician" row. → The line is listed with Estimated Hrs 2.00, Labor Earned $200.00 and "Not clocked".<br>4. Click the Invoiced tab. → The Invoiced tab shows.<br>5. If the "Deleted technician" row is closed, click its chevron. → The line is listed with Estimated Hrs 2.00 and Labor Invoiced $200.00. It is not under Unassigned.<br>**The never-Complete line:** 10006229 (S3-05) says such a record "cannot be made on the screens any more". Have one put on the test site ready-made, as for S4-11 and S4-12, with a technician who can be deleted, and run the same steps; or ask the developers which automated test covers it and list it in NOT_TESTABLE. |
| B-11 | PARTLY | 10006244 (S4-01, shared line, Completed only) | S4-R1: "A clocked line splits its hours, labor **and parts** between the technicians who clocked it, by each one's share of its clocked time." S4-R7: "Clocked Hrs on a line is the time that technician clocked on it, from clock-in to clock-out." | Searched the set-ups of all live tests: (1) no test opens the Invoiced tab on a line two technicians clocked, although invoiced lines take their money from the invoice, a different calculation; (2) no test on this report has one technician clocking the same line twice (lunch break, next day), the most common real case. An app that keeps only the last clock-in passes everything. | New test. **Title:** A technician who clocks a line twice gets both times, on both tabs<br>**Preconditions:** Sign in as a user whose role has 'Page Access → Reports', at the test location. Technicians Ana and Ben. One work order, one approved line: Estimated time 3.00 hours, labor $360.00, parts $200.00. Ana clocked it twice today, 1.25 hours and 0.75 hours, not overlapping; Ben once, 1.00 hour (Reports → Timesheet Activities → New). Line Complete and work order invoiced today.<br>**Steps:** 1. Click Reports in the top menu. → The Reports menu opens.<br>2. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>3. Click the chevron on the Ana row. → The line is listed once: Estimated Hrs 2.00, Clocked Hrs 2.00, Labor Earned $240.00, Parts Earned $133.33.<br>4. Click the Invoiced tab. → Ana reads Estimated Hrs 2.00, Clocked Hrs 2.00, Labor Invoiced $240.00, Parts Invoiced $133.33. Ben reads 1.00, 1.00, $120.00 and $66.67. |
| B-12 | PARTLY | 10006247 (S4-04, under 36 seconds) | S4-R4: "A line whose total clocked time is below the split floor splits evenly between the technicians who clocked it". Section 5: "Split floor. 0.01 hours (36 seconds)." | Both technicians clock "under 15 seconds". With two times that are nearly equal, a split by the clock also shows 1.00 and 1.00, so the test can pass on a wrong app. And no test is just **above** the floor, where the split must go by the clock again. | 10006247, old: "each clocked into … today for under 15 seconds". New: "TP-S4-4 Ana clocked in for about 5 seconds and TP-S4-4 Ben for about 20 seconds, together under 36 seconds". (By the clock Ana would read about 0.40, so the even 1.00 proves the rule.)<br>New test. **Title:** A line clocked for a few minutes splits by the clock, not evenly<br>**Preconditions:** Sign in as a user whose role has 'Page Access → Reports', at the test location. One work order, one approved line: Estimated time 2.00 hours, labor $200.00, no parts. Ana clocked it for exactly 1 minute, Ben for exactly 3 minutes today. Complete today.<br>**Steps:** 1. Click Reports in the top menu. → The Reports menu opens.<br>2. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>3. Click the chevron on the Ana row. → The line reads Estimated Hrs 0.50 and Labor Earned $50.00.<br>4. Click the chevron on the Ben row. → The line reads Estimated Hrs 1.50 and Labor Earned $150.00. |
| B-13 | PARTLY | 10006266 (S4-23, a clock still running) | Section 5, "Clocked": "A line with any clock record that S4-R8 counts, **even one still running, counts as clocked**; a running clock adds 0.00 hours until it is clocked out." | Step 3 only checks Clocked Hrs 0.00. An app that shows the line as "Not clocked", or gives it to the assigned technician, passes. Step 7 "now shows the time from clock-in to clock-out" gives no figure to compare with, and step 4 is two clicks. | Set-up, add: ""TP-S4-23 Line 1" is assigned to TP-S4-23 Ben, who does not clock it." Step 3, add: "It also reads Estimated Hrs 1.00 and Labor Earned $100.00, has no "Not clocked" tag, and is not under TP-S4-23 Ben." Step 4 becomes "In the second browser, click the running time in the top bar." and "Click Clock Out." Add before going back: "In the second browser, open Reports → Timesheet Activities and note the hours of that record." Last result, old: "now shows the time from clock-in to clock-out." New: "now reads the hours you noted." |
| B-14 | PARTLY | 10006251 (S4-08, clocks from another location) | S4-R8: "Every clock record on it counts for the technician who clocked it, whatever location of the organization they **clocked in at**." | Ana clocks **in** at Location-A, the line's own location, and only clocks out at B. So the record never belongs to another location and the quoted rule is not tried; the title promises more than the test does. In the ShopView repository (14 Dec, used only to see what a tester can do) a clock-in on a line is always stored with the work order's location, while Timesheet Activities → New stores the location the user is in. | Try the set-up: "Switched to TP-S4-8 Location-B, in Reports → Timesheet Activities → New, enter exactly 2.00 hours today for TP-S4-8 Ana on "TP-S4-8 Line 1" of the work order at Location-A." If the window offers that work order, use this set-up in place of the clock in/out lines; steps and results stay. If it does not, keep the test, change the title to "A line counts at its work order's location, not where the technician clocked out", and list the "clocked in at another location" part in NOT_TESTABLE with that reason. |
| B-15 | PARTLY | 10008398 to 10008401 (S4-48 to S4-51, reopened lines; on hold) | S4-E5c: "Edit Line shows **each one** as "Deleted technician" with an X. Selecting the X and saving takes **that technician** off the line and its even split". | Every test has one deleted technician. With two on the line both read "Deleted technician"; taking one off could remove both, or neither. | New test, on hold like the others until the QA site has the change. **Title:** Taking one of two deleted technicians off a line leaves the other on it<br>**Preconditions:** as S4-48, but Line 1 has Estimated time 3.00 hours and labor $300.00 and is assigned to Ana, Dan and Dee; nobody clocks it; Dan and Dee are deleted after it is Complete.<br>**Steps:** 1. Open work order 1. → The work order opens.<br>2. Click the title of "Line 1". → The Edit Line window opens.<br>3. Set Status to "In Progress". → Status reads "In Progress".<br>4. Click "Save & close". → The line is In Progress.<br>5. Click the title of "Line 1". → Ana and two "Deleted technician" entries show, each deleted one with an X.<br>6. Click the X on one "Deleted technician". → Ana and one "Deleted technician" are left.<br>7. Click "Save & close". → The window closes.<br>8. Click Complete on "Line 1". → The "Tech stories" window opens.<br>9. Type a short text in Tech Story. → The text shows.<br>10. Click Complete Line. → The line reads Complete.<br>11. Wait 30 seconds. → 30 seconds have passed.<br>12. Click Reports in the top menu. → The Reports menu opens.<br>13. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>14. Click the chevron on the "Deleted technician" row. → Line 1 reads Estimated Hrs 1.50 and Labor Earned $150.00.<br>15. Click the chevron on the Ana row. → Line 1 reads Estimated Hrs 1.50 and Labor Earned $150.00. |
| B-16 | PARTLY | 10008155 (S4-37, deleted before the line is finished), 10008156 (S4-38), 10008165 (S4-40), 10008167 (S4-42) | S4-E5a: "If nobody clocks such a line, the technicians still assigned **share it evenly** (S4-R2)". | In every test only one technician is left, so nothing is shared. | Change 10008155. Set-up, old: "assigned to TP-S4-37 Ana first and then TP-S4-37 Ben". New: "assigned to TP-S4-37 Ana first, then TP-S4-37 Cal, then TP-S4-37 Ben" (add TP-S4-37 Cal as a technician). Step 2 result, old: "TP-S4-37 Ana reads Estimated Hrs 2.00 and Labor Earned $200.00: the whole line, not half of it." New: "TP-S4-37 Ana and TP-S4-37 Cal each read Estimated Hrs 1.00 and Labor Earned $100.00: half each, not a third." Step 3: "with Estimated Hrs 1.00". S4-38 keeps the "one left gets it all" case. |
| B-17 | PARTLY | none (10006259 S4-16 never changes a price) | S4-R16: "Parts on a line not yet invoiced are its parts' **current** sell price times quantity". | No test changes a part price after the line was made, so an app that keeps the first price passes. | New test. **Title:** Parts Earned follows a part price changed before invoicing<br>**Preconditions:** Sign in as a user whose role has 'Page Access → Reports', at the test location. The role also has the work order rights needed to change a part. Technician Ana clocked the one approved line for exactly 1.00 hour today; it has no labor and 2 of one part at $50.00 each, is Complete, not invoiced. The work order is open in a second tab.<br>**Steps:** 1. Click Reports in the top menu. → The Reports menu opens.<br>2. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>3. Click the chevron on the Ana row. → The line reads Parts Earned $100.00.<br>4. In the second tab, change the part's sell price to $60.00. → The price reads $60.00.<br>5. Save the part. → The work order shows parts $120.00.<br>6. Wait 30 seconds. → 30 seconds have passed.<br>7. Go back to the report tab. → The report shows.<br>8. Reload the page. → The report shows.<br>9. Click the chevron on the Ana row. → The line reads Parts Earned $120.00. |
| B-18 | PARTLY | 10006264 (S4-21, no-charge line) | Section 4: "Labor is what the line billed." S4-R13: "A line not yet invoiced gets the labor it would bill if invoiced now". | The line has $200.00 labor and is no-charge, so it bills nothing, but the test never reads Labor Earned. An app that pays the $200.00 passes. | Step 3 and step 6, add: "Labor Earned reads $0.00." |
| B-19 | PARTLY | none (S4-R2 after a change of technician) | S4-R2: "A line nobody clocked goes to the technicians **assigned** to it". S9-E1: "The report shows current data". | No test changes the technician of a line that was already Complete, which is what a manager does to correct a wrong name before paying. (S4-50 adds one next to a deleted technician and is on hold.) | New test. **Title:** Changing the technician on a finished line moves its credit<br>**Preconditions:** role as in S4-47. Technicians Ana and Ben. One work order with two approved lines; Line 1: Estimated time 2.00 hours, labor $200.00, no parts, assigned to Ana, nobody clocks it, Complete today; Line 2 not complete. The vehicle has a VIN.<br>**Steps:** 1. Open work order 1. → The work order opens.<br>2. Click the title of "Line 1". → The Edit Line window opens.<br>3. Set Status to "In Progress". → Status reads "In Progress".<br>4. Take Ana off under Technicians. → Ana is no longer listed.<br>5. In "Add technician", pick Ben. → Ben is listed.<br>6. Click "Save & close". → The window closes.<br>7. Click Complete on "Line 1". → The "Tech stories" window opens.<br>8. Type a short text in Tech Story. → The text shows.<br>9. Click Complete Line. → The line reads Complete.<br>10. Wait 30 seconds. → 30 seconds have passed.<br>11. Click Reports in the top menu. → The Reports menu opens.<br>12. Click Technician Production in the Performance group. → The report opens on the Completed tab.<br>13. Click the chevron on the Ben row. → Line 1 reads Estimated Hrs 2.00, Labor Earned $200.00 and "Not clocked". Ana has no row from this line. |
| B-20 | GAP | none (10006416 to 10006420, INV-02 to INV-06, cover five reports) | Section 1: "No other report changes, except that the Reports menu groups the technician reports together." Tech plan v11, front end phase: "Shared pinned row and header row; the other reports that use them keep their behavior". | Before-and-after tests exist only for Technician Efficiency, Sales By Customer, Technician Utilization, Sales By Representative and Timesheet Activities. Sales, Advisor Analysis, Shop Efficiency, Work In Progress and Internal Work Orders (same menu group) and the other reports that use the shared header row, page link and filters have none. Staging did not have the feature yet on 28 Dec, so the "before" pictures can still be taken; after the deployment that is over. | Take the "before" pictures on staging now (Staging Heavy Duty - 9919, November 1 to 30, 2026, other filters as opened) for Sales, Advisor Analysis, Shop Efficiency, Work In Progress and Internal Work Orders. New tests, one per report. **Title:** Sales shows the same figures once the feature is on staging (same wording for the other four)<br>**Preconditions, steps, results:** as 10006416 (INV-02) with that report's name and pictures, plus one more step: "Click a column header." → "The rows sort by that column and the header row stays at the top, as before." Work In Progress has no past date: compare columns, header and filters only, not the figures. |
| B-21 | QUESTION | 10006248, 10006250 (S4-05, S4-07, Tech time) | S4-R6: "Hours "Tech time" reads the line's current Tech time, on both tabs." | Nothing says what the report shows for a line where Tech time was never filled in: 0.00, or the Estimated time. A shop that pays by Tech time would pay 0.00 or full hours for that line. All tests fill in Tech time. | Ask Chris Ward: "A line has Estimated time 2.00 and Tech time was never filled in. With Hours set to Tech time, does the report show 0.00 for it?" My recommendation: 0.00, because the PRD says the report reads that field and nothing else. Then one test: line without Tech time, Hours chip → Tech time, read Tech Hrs. |
| B-22 | WORDING | 10006250, 10008153, 10008394, 10008395 (S4-07, S4-35, S4-44, S4-45) against 10008397 to 10008402 | S4-E5c: "Selecting the X and **saving**" (no label given in the PRD). | The same button of the Edit Line window is called "Save & Close" in four tests and "Save & close" in six. The ShopView repository label (LineDialog) is "Save & close". | Replace "Save & Close" by "Save & close" in the four tests (and in the Edit Line steps of 10006388 S9-09 and 10006301 S5-30). |
| B-23 | WORDING | 10008394, 10008395 (S4-44, S4-45, both SV-15130) | BRIEF: "title longer than 80 characters". | Titles are 82 and 86 characters. | 10008394: "SV-15130 - Editing an unfinished line does not bring back a deleted technician" (78). 10008395: "SV-15130 - A new lead technician keeps an edited line of a deleted technician" (77). |
| B-24 | WORDING | 10006252, 10006253, 10006256, 10006258, 10006259, 10008056 (S4-09, 10, 13, 15, 16, 29) | S4-R10: "plus the labor-line fees and discounts **put on that line**"; S4-R17: "Each part-line fee or discount stays on the line its part is on". | The set-up says only "A $50.00 labor discount is put on …" and not where. ShopView has three places (work order, labor of a line, part), and the wrong one gives another right figure. 10006257 and 10006260 (S4-14, S4-17) do name the place. In 10006259 the $10.00 and $5.00 count for each of the 2 parts, which the set-up does not say. | Add after the labor fee or discount: "(the line's three-dot menu → Add Labor Fee / Discount, Flat Amount)"; after the part fee or discount: "(the part's three-dot menu → Add Part Fee / Discount, Flat Amount)". 10006259, old: "A $10.00 part discount and a $5.00 part fee are put on that part." New: "A $10.00 part discount and a $5.00 part fee are put on that part (…). Both count for each of the 2 parts, so the work order shows parts $90.00." |
| B-25 | WORDING | 10006259, 10008056 (S4-16, S4-29) | Section 5, Permissions: "Viewing and exporting the report is governed by 'Page Access → Reports'". | The tester opens a work order in a second tab and invoices it, but the listed role has no permission to open a work order. With exactly those rights the test stops at step 4. | Role line, add: "'Work Orders → View mode → Full View'", as in 10006250 (S4-07). |
| B-26 | WORDING | 10006378 (S8-22, CSV over 50,000 rows) | S8-N3 / message table: "CSV over 50,000 rows … "This report is too large to export. Narrow the date range or filters, then try again."" | Two chip changes stand in the preconditions: "After step 2, click the Date chip and pick This year … Then click the Location chip and choose every location … Then go on with step 3." A tester who follows the steps exports a small file. | Delete that precondition. After step 2 add: "Click the Date chip." → "The Date panel opens."; "Click "This year" ("Last year" when you run this in 2027)." → "The report shows 2026."; "Click the Location chip." → "The Location panel opens."; "Click "Select all"." → "Every location is ticked."; "Press Escape to close the panel." → "The chip reads All locations." Then the present step 3. |
| B-27 | QUESTION | 10006260 (S4-17); goes with B-08 | Scenario 4: "A work order's parts net -$17.61 after a credited part. Its one technician shows Parts Invoiced (-$17.61)." S4-R20: totals equal Sales By Customer "to the cent". | Our note says the app does not show the full minus amount when the whole work order is below $0.00. If its invoice is set to $0.00, two PRD sentences pull apart: S4-R18 keeps -$17.61, S4-R20 wants the Sales By Customer figure. | Ask Chris Ward: "A work order holds only a credited part of -$17.61. Must the report show (-$17.61), also when its invoice is $0.00?" My recommendation: yes, as Scenario 4 says and as the design board shows for S3-11305 (-$19.09). |
| B-28 | WORDING | 10006416 to 10006419 (INV-02 to INV-05, four reports before and after) | Section 1: "No other report changes". | Other people work on staging. If a November record changes after the pictures were taken, the figures differ and the tester cannot tell that from a defect. Only 10006420 (INV-06) says how to judge it. | Add to each: "Staging is used by others. If a figure differs, open that row and look for a work order, invoice or clock record changed after 25 Dec 2026. If you find one, the difference must be exactly that record. If you find none, mark the test Failed." |
| B-29 | WORDING | 10006416 to 10006420, 10008099 (S4-34), 10008100 (S11-26) | BRIEF: "on hold for a reason that no longer applies" (here the reverse). | They are marked "AUTOMATION: READY", but they can only be run when staging has the feature, and it does not (PROJECT-STATE, 28 Dec: v26.52.4-8ce4030 without it). The other staging tests say "Not available on Build to test Yet". | Old: "AUTOMATION: READY". New: "AUTOMATION: Not available on Build to test Yet - Last checked 12/28/2026", until staging has it. |
| B-30 | WORDING | 10006237 (S3-13, latest invoice only), 10006263 (S4-20, reopened work order) | S4-R20: "(today's app does not reopen an invoiced work order; this covers records already in that state)". Answer 14 of 24 Dec, as quoted in our change list: "mark it "Covered by automated tests", skip it on QA and staging". | Both stand in the folder "To be Run On Staging", with steps the app cannot do ("reopen work order 1") and no named record. The hold line is right, the folder says the opposite. | Move both to the Story 3 and Story 4 folders, next to 10008058 and 10008064 (S4-31, S4-32), which have the same hold. No change to the text. The hold reasons of all four are still valid. |
| B-31 | WORDING | 10008158 (S6-43, Expand all within 10 seconds) | S6-R18a: "With up to 10,000 lines in all, **every line is loaded** within 10 seconds of the click." | "Within 10 seconds every technician shows its lines" cannot be judged: most technicians are below the screen, and step 8 scrolls without a time. | Step 7, old second result: "Within 10 seconds every technician shows its lines." Delete it. Step 8, old: "Scroll down to the last technician." New: "When the stopwatch reads 10 seconds, scroll down to the last technician." Result: "Every technician you pass already shows its lines. No loading indicator is left." (as 10008164, S6-46, does). |
| B-32 | WORDING | 10008099 (S4-34, old long entry; staging) | S3-R4: "Completed counts a line marked Complete on its completion date". | The set-up allows the line to be complete already ("if it is not Complete yet") and says "the report must show that day (by default it shows this month)", but there is no step to set the date. | After step 2 add: "Click the Date chip."; "Click the day the line was completed."; "Click the same day again."; "Click "Apply"." with the results "The Date panel opens."; "The start date is set."; "The end date is set."; "The report shows that day." |

**Arithmetic.** Every figure in the 68 tests was worked out again. No sum is wrong. Among others: $360.00 × 2/3 = $240.00; $200.00 × 2/3 = $133.33; $300.00 + 3/4 × $40.00 = $330.00; 2 × $50.00 + 2 × $5.00 − 2 × $10.00 = $90.00; $100.00 − $117.61 = −$17.61; ($200.00 + $25.01) in two halves = $112.50 or $112.51; Sep 18 12:40 PM to Sep 20 7:06 PM = 54.43 h. S4-18 has the right figures but joins two of them wrongly (B-02).

**Looked at and dropped (no finding).** A labor discount not tied to a line; tax (Subtotal is labor plus parts in every test, and tax is in none); 10008396 (S11-29), whose last step only turns the connection on again; 10008064 (S4-32), which compares with Sales By Customer without a step to open it, but is never run by hand; permissions "Full View" and "See Financial Data" that are listed and not needed in S4-19.

## C. Coverage

| Code | Statement | Verdict |
|---|---|---|
| Sec. 1 | The report is read only | COVERED 10006415 (INV-01), other letter's test |
| Sec. 1 | Deleting takes a technician off unfinished lines, keeps them on finished ones | COVERED 10008155 s2, 10008157 s3; 10006270 s3 |
| Sec. 1 | "No other report changes" (5 reports of the menu) | COVERED 10006416 to 10006420 s4 (once staging has it) |
| Sec. 1 | "No other report changes" (all other reports) | GAP B-20 |
| Sec. 2 | Technician Efficiency: Tech time + Clocked lines only match | COVERED 10006421 (INV-07) |
| Sec. 4 | Labor is what the line billed, also when it is not hours × rate | COVERED 10006252 s4 and 10006256 s3 (two 1.00 h lines, $300.00 and $100.00) |
| Sec. 4 | Labor of a line that bills nothing | PARTLY B-18 |
| Sec. 4 | Not-yet-invoiced line carries the part discounts, does not change on invoicing | COVERED 10006259 s3, s11, s12 |
| Sec. 5 | Clocked: any record, even running, counts as clocked | PARTLY B-13 |
| Sec. 5 | Split floor 0.01 h (36 seconds) | PARTLY B-12 |
| S4-R1 | Hours by share of clocked time | COVERED 10006244 s3, s4 (Completed); PARTLY on Invoiced B-11 |
| S4-R1 | Labor by share | COVERED 10006244 s3, s4; Invoiced: B-11 |
| S4-R1 | Parts by share | COVERED 10006244 s3, s4; Invoiced: B-11 |
| S4-R1 | A split saved by hand replaces it "once Technician Time Allocation ships" | NOT BY HAND: that feature does not exist yet |
| S4-R2 | Goes to the assigned technicians, split evenly | COVERED 10006245 s3, s4; change of technician PARTLY B-19 |
| S4-R2 | Parts of such a line | PARTLY B-02 |
| S4-R2 | "Not clocked" tag | COVERED 10006245 s3, s4 |
| S4-R3 | To Unassigned, with "Not clocked" | COVERED 10006246 s3; 10006209 s3 |
| S4-R4 | Below the floor: evenly | PARTLY B-12 |
| S4-R4 | Without "Not clocked" | COVERED 10006247 s3, s4 |
| S4-R5 | Estimated time from the line, both tabs | COVERED 10006249 s2, s3 |
| S4-R6 | Tech time, both tabs | COVERED 10006248 s4, s5 |
| S4-R6 | "current" Tech time | COVERED 10006250 s4, s11 |
| S4-R6 | Line with no Tech time | QUESTION B-21 |
| S4-R7 | Clocked Hrs = clock-in to clock-out | COVERED 10006244 s3; two records of one technician PARTLY B-11 |
| S4-R8 | A line belongs to its work order's location | COVERED 10006251 s5, s8 |
| S4-R8 | Clock-ins at another location count | PARTLY B-14 |
| S4-R8 | A record with no location or another organization's is not counted | NOT BY HAND: no screen makes one (Chris Ward, question 23, 25 Dec); accepted |
| S4-R9 | Goes to the line it was clocked on, even when stored against another work order | NOT BY HAND, reason checked: the one screen that moves a clocked line (Split work order) moves its clock records along, so no such record comes from it. Accepted |
| S4-R10 | Labor price plus labor-line discounts | COVERED 10006252 s4 |
| S4-R10 | Labor price plus labor-line fees | COVERED 10006253 s4 |
| S4-R11 | Fees not tied to a line spread by labor price | COVERED 10006254 s4 (fix B-05). A discount of that kind is not tried; same sentence, same sum, and it needs a ready-made record: no test asked |
| S4-R12 | Every line $0.00: spread evenly | COVERED 10006255 s4 (fix B-05) |
| S4-R13 | Not yet invoiced: what it would bill now, same rules | COVERED 10006256 s3; 10008057 s10 to s18 (fee not tied to a line) |
| S4-R14 | Whole-invoice fee and discount left out | COVERED 10006257 s2, s3 |
| S4-R14 | Shop supplies left out | COVERED 10006257 s2, s3 |
| S4-R14 | Adjustments left out | COVERED 10006257 s2, s3 (in ShopView a work order fee or discount is the adjustment) |
| S4-R15 | Share of the invoice's parts plus own part fees and discounts | COVERED 10006258 s4 (discount), 10008056 s12 (fee) |
| S4-R16 | Sell price × quantity, plus fees, less discounts | COVERED 10006259 s3 |
| S4-R16 | "current" sell price | PARTLY B-17 |
| S4-R17 | Each stays on its own line; same amount after invoicing | COVERED 10006259 s3, s11, s12; 10008056 s3, s12 |
| S4-R18 | Keeps the negative amount | PARTLY B-08, QUESTION B-27 |
| S4-R18 | Split by the same rules | PARTLY B-09 |
| S4-R19 | 0.34, 0.33, 0.33 | COVERED 10008154 s2; 10006261 s5 has a wrong sentence B-02 |
| S4-R19 | Labor adds back to the cent | COVERED 10006261 s5, 10008154 s2 |
| S4-R19 | Parts add back to the cent | COVERED 10006244 s4 ($133.33 + $66.67) |
| S4-R20 | Totals equal Sales By Customer, part sales left out | PARTLY: 10006262 compares two different periods, B-01 |
| S4-R20 | Difference 1: latest invoice only | NOT BY HAND: 10006237 held, automated (answer 14) |
| S4-R20 | Difference 2: reopened with a live invoice | NOT BY HAND: 10006263 held, automated (answer 14) |
| S4-R20 | Difference 3: each line on its own location's day | COVERED 10008052 (S5-37) |
| S4-R21 | No-charge line: 0.00 hours on both options | COVERED 10006264 s3, s6 |
| S4-R21 | Clocked Hrs still count, Labor Delta is minus them | COVERED 10006264 s3, s6 |
| Scenario 1 | 2.00 / $240.00 / $133.33 and 1.00 / $120.00 / $66.67 | COVERED 10006244 s3, s4 |
| Scenario 2 | 0.50, $60.00, 0.00, +0.50, dash, tag, for each | COVERED 10006245 s3, s4 |
| Scenario 3 | $250.00 and $100.00 | COVERED 10006252 s4 |
| Scenario 4 | (-$17.61) for its one technician | PARTLY: figure read in 10006260 s3, but not on such a work order, B-08 |
| S4-N1 | Internal shop time not counted | COVERED 10006265 s2 |
| S4-E1 | Running clock counts 0.00 until clock-out | COVERED 10006266 s3 (s7 to be made judgeable, B-13) |
| S4-E2 | Forgotten clock-out counts in full, line marked | COVERED 10006267 s3, s4 |
| S4-E2 | Flag only from 24 hours | COVERED 10008070 (S6-32) s3 |
| S4-E2 | Typed or corrected times never flagged | COVERED 10008090 s7, s11; S6-35, S6-36 |
| S4-E2 | Entries closed before the flag existed | COVERED 10008099 s4 (staging) |
| S4-E2 | Timesheet Activities leaves them out | COVERED by the unchanged-report test 10006420 |
| S4-E3 | Goes by the clock | COVERED 10006268 s3 |
| S4-E4 | Deleted technician's share to "Deleted technician" | COVERED 10006269 s3 (fix B-05, B-06) |
| S4-E5 | To "Deleted technician", not Unassigned | COVERED 10006270 s3 (Completed) |
| S4-E5 | Finished because the work order is Invoiced; the Invoiced tab | GAP B-10 |
| S4-E5a | Taken off; others get it | COVERED 10008155 s2, 10008156 s2, 10008395 s13 |
| S4-E5a | Others share it evenly | PARTLY B-16 |
| S4-E5a | Nobody left: Unassigned | COVERED 10008157 s3, 10008394 s11 |
| S4-E5b | Deleted before release: shared line to the others, unfinished and finished | COVERED 10008165 s7, 10008167 s7 (staging) |
| S4-E5b | Only the deleted one recorded: "Deleted technician" | COVERED 10008166 s8, 10008168 s8 (staging) |
| S4-E5b | Nobody recorded: Unassigned | COVERED 10008403 s8 (staging) |
| S4-E5c | Reopening does not take them off | COVERED 10008397 s10, s11 (held, build does not have it) |
| S4-E5c | Shown as "Deleted technician" with an X | COVERED 10008398 s5 (held); more than one PARTLY B-15 |
| S4-E5c | X and save takes them off the split | COVERED 10008398 s13 (held) |
| S4-E5c | Nobody left: Unassigned | COVERED 10008399 s14 (held) |
| S4-E5c | X without saving changes nothing | COVERED 10008401 s8, s18 (held) |
| S4-E5c | Clocked time stays theirs | PARTLY: 10008402 cannot be set up, B-03 |
| S4-E6 | Each deleted technician counts as one: 1.00 and 2.00 | COVERED 10006271 s2 (fix B-06), 10008153 s7 |
| S4-E7 | Other organization's staff: Unassigned, name never shown | NOT BY HAND: no screen makes such a record; accepted |
| S4-E8 | Line added after invoicing gets $0.00 | NOT BY HAND: 10008058 held, automated (answer 14) |
| S4-E9 | $260.00 and $100.00 | COVERED 10006258 s4 |
| S4-E10 | Daily reports can differ by a few cents | COVERED 10008057 s18 (fix B-04) |
| S4-E11 | Shared among the older billable lines; later line $0.00 | NOT BY HAND: 10008064 held, automated (answer 19) |
| S4-E11 | No older line either: shared among the current ones | NOT BY HAND for the same reason, but no test or list names it: ask that the automated tests hold it |
| S6-R18 | All open within 1 second (QA and staging, S6-R18c) | NOT BY HAND: 10006320; measured by script on QA only, repeat it on staging |

## D. Tests

### tests-B.txt (45)

| Test | Verdict |
|---|---|
| 10006244 S4-01 | OK (Invoiced side: B-11) |
| 10006245 S4-02 | OK |
| 10006246 S4-03 | OK |
| 10006247 S4-04 | B-12 |
| 10006248 S4-05 | OK (B-21 is a question beside it) |
| 10006249 S4-06 | OK |
| 10006250 S4-07 | B-22 |
| 10006251 S4-08 | B-14 |
| 10006252 S4-09 | B-24 |
| 10006253 S4-10 | B-24 |
| 10006254 S4-11 | B-05 |
| 10006255 S4-12 | B-05 |
| 10006256 S4-13 | B-24 |
| 10006257 S4-14 | OK |
| 10006258 S4-15 | B-24 |
| 10006259 S4-16 | B-24, B-25 |
| 10006260 S4-17 | B-08, B-27 |
| 10006261 S4-18 | B-02 |
| 10006262 S4-19 | B-01 |
| 10006264 S4-21 | B-18 |
| 10006265 S4-22 | OK |
| 10006266 S4-23 | B-13 |
| 10006267 S4-24 | OK |
| 10006268 S4-25 | OK |
| 10006269 S4-26 | B-05, B-06 |
| 10006270 S4-27 | OK (Invoiced side: B-10) |
| 10006271 S4-28 | B-06 |
| 10008056 S4-29 | B-24, B-25 |
| 10008057 S4-30 | B-04 |
| 10008058 S4-31 | OK (hold still valid) |
| 10008064 S4-32 | OK (hold still valid) |
| 10008090 S4-33 | OK |
| 10008153 S4-35 | B-22 |
| 10008154 S4-36 | OK |
| 10008155 S4-37 | B-16 |
| 10008156 S4-38 | OK |
| 10008157 S4-39 | OK |
| 10008394 S4-44 | B-22, B-23 (expect-fail note right, SV-15130 open) |
| 10008395 S4-45 | B-22, B-23 (expect-fail note right) |
| 10008397 S4-47 | OK (hold still valid) |
| 10008398 S4-48 | OK (hold still valid; B-15 is a new test) |
| 10008399 S4-49 | OK (hold still valid) |
| 10008400 S4-50 | OK (hold still valid) |
| 10008401 S4-51 | OK (hold still valid) |
| 10008402 S4-52 | B-03 |

### tests-S.txt (23)

For every staging test the story and the named record were checked: the source supports each one, and records and results are stated, except where a finding is given. S6-42, S6-45, S6-43, S6-46 and S9-11 let the tester choose location and technician by a rule; that is clear enough.

| Test | Verdict |
|---|---|
| 10006237 S3-13 | B-30 |
| 10006263 S4-20 | B-30 |
| 10006416 INV-02 | B-28, B-29 |
| 10006417 INV-03 | B-28, B-29 |
| 10006418 INV-04 | B-28, B-29 |
| 10006419 INV-05 | B-28, B-29 |
| 10006420 INV-06 | B-29 |
| 10008099 S4-34 | B-29, B-32 |
| 10008100 S11-26 | B-07, B-29 |
| 10008149 S6-42 | OK |
| 10008150 S9-11 | OK |
| 10008158 S6-43 | B-31 |
| 10008160 S6-45 | OK |
| 10008164 S6-46 | OK |
| 10008165 S4-40 | OK |
| 10008166 S4-41 | OK |
| 10008167 S4-42 | OK |
| 10008168 S4-43 | OK |
| 10008396 S11-29 | OK |
| 10008403 S4-46 | OK |
| 10008098 S5-47 | OK (retired; reason holds: 10006290 S5-19 step 3 checks that an unused rate is not listed) |
| 10006320 S6-17 | OK (hold still valid) |
| 10006378 S8-22 | B-26 |
