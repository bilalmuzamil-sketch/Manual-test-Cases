Technician Production (Sales by Technician): tests to build verify, 29 December 2026, evening. This list replaces every earlier one.

Test site: https://sv13755.qa.shopview.com (version v26.52.5-1bc8dfc)
Test run: https://tms.shopview.com/runs/90 (480 tests)
Requirements: version 46 of 29 December 2026

VERIFY AGAIN

A. 2 tests that failed on 28 December. The fix for SV-15130 is on the test site.
1. SV-15130 - Editing an unfinished line does not bring back a deleted technician: https://tms.shopview.com/cases/10008394
2. SV-15130 - A new lead technician keeps an edited line of a deleted technician: https://tms.shopview.com/cases/10008395

B. 3 tests that passed on 27 December. The app was changed on 29 December in exactly this place (deleting a technician who is on an unfinished line).
1. A technician deleted before the line is finished leaves it to the others: https://tms.shopview.com/cases/10008155
2. When the first technician on an unfinished line is deleted, the others get it: https://tms.shopview.com/cases/10008156
3. When the only technician on an unfinished line is deleted, it goes to Unassigned: https://tms.shopview.com/cases/10008157

For A and B: please wait for the version that Nikola expects on 30 December. It changes deleting a technician again, so a result from today would have to be repeated.

C. 62 tests that passed, but whose text was corrected after they passed. Run them now.
1. Negative parts are taken off the Totals row: https://tms.shopview.com/cases/10008061
2. A year of work at one location loads within 5 seconds: https://tms.shopview.com/cases/10006222
3. A tab in the link wins over the tab this browser remembers: https://tms.shopview.com/cases/10006233
4. A work order whose only invoice was reversed is not on Invoiced: https://tms.shopview.com/cases/10006238
5. A declined line never counts, even when it was clocked: https://tms.shopview.com/cases/10006239
6. A part sale never counts on either tab: https://tms.shopview.com/cases/10006240
7. A line clocked for under 36 seconds in all splits evenly, untagged: https://tms.shopview.com/cases/10006247
8. A three-way split rounds so the shares add back exactly: https://tms.shopview.com/cases/10006261
9. Invoiced totals match Sales By Customer for the same day: https://tms.shopview.com/cases/10006262
10. A no-charge line counts no hours but keeps its clocked time: https://tms.shopview.com/cases/10006264
11. A clock still running counts 0.00 hours until clock-out: https://tms.shopview.com/cases/10006266
12. A deleted technician's share of a clocked line goes to Deleted technician: https://tms.shopview.com/cases/10006269
13. Daily reports can add up to a few cents away from the report for both days: https://tms.shopview.com/cases/10008057
14. Clocked lines only drops every line nobody clocked: https://tms.shopview.com/cases/10006281
15. Labor rates sharing a name show as one option: https://tms.shopview.com/cases/10006289
16. A deleted labor rate keeps its old name while a counted line uses it: https://tms.shopview.com/cases/10006290
17. A shared link opens with every filter the same: https://tms.shopview.com/cases/10006298
18. A labor rate made after a link was narrowed comes in selected: https://tms.shopview.com/cases/10006301
19. Chips that do not fit move to their own line under the tabs: https://tms.shopview.com/cases/10006302
20. Another location's labor rate is never called Deleted labor rate: https://tms.shopview.com/cases/10006303
21. Clearing every labor rate shows the empty state: https://tms.shopview.com/cases/10008055
22. A reopened filter panel lists the ticked values first: https://tms.shopview.com/cases/10008076
23. After opening a filtered link, a technician new to the list comes in unselected: https://tms.shopview.com/cases/10008163
24. The report loads with only one labor rate selected from a long list: https://tms.shopview.com/cases/10008169
25. A line on Completed shows Date, Work Order and every shown column: https://tms.shopview.com/cases/10006310
26. Long technician, customer, line and location names end in an ellipsis: https://tms.shopview.com/cases/10006319
27. A line clocked for under 36 seconds shows a dash in ELR: https://tms.shopview.com/cases/10006325
28. Sorting a technician with over 500 lines sorts all of their lines: https://tms.shopview.com/cases/10008147
29. The columns run in a fixed order from Technician to Subtotal: https://tms.shopview.com/cases/10006330
30. The last money column is pinned when Subtotal is hidden: https://tms.shopview.com/cases/10006336
31. No column header wraps onto a second line: https://tms.shopview.com/cases/10006339
32. Text and numbers sort ascending first, figures descending first: https://tms.shopview.com/cases/10006343
33. A line column sorts lines inside each technician only: https://tms.shopview.com/cases/10006346
34. A figure column sorts lines inside each technician too: https://tms.shopview.com/cases/10006347
35. Numbers sort by the number after the location prefix: https://tms.shopview.com/cases/10006350
36. Empty values sort last both ways: https://tms.shopview.com/cases/10006352
37. Ties fall back to the technician name: https://tms.shopview.com/cases/10006353
38. Column choice, sort and tab are remembered but other filters are not: https://tms.shopview.com/cases/10006354
39. The Expanded PDF holds every line under its technician: https://tms.shopview.com/cases/10006359
40. An export follows the screen's filters, sort and shown columns: https://tms.shopview.com/cases/10006361
41. A narrowed Technician filter adds a Technicians line: https://tms.shopview.com/cases/10006365
42. A narrowed Labor Rate filter adds a Labor Rates line: https://tms.shopview.com/cases/10006366
43. The CSV holds plain numbers with signed Labor Delta: https://tms.shopview.com/cases/10006370
44. Exports trim spaces around text values: https://tms.shopview.com/cases/10006372
45. A PDF over 1,000 rows is refused: https://tms.shopview.com/cases/10006377
46. Clear all filters does not show when only Date or Hours differs: https://tms.shopview.com/cases/10006381
47. Switching location in the top bar keeps the tab and every filter: https://tms.shopview.com/cases/10006384
48. A deselected technician stays deselected after a location switch: https://tms.shopview.com/cases/10006385
49. Below 1,024 px the filters become the mobile chip row: https://tms.shopview.com/cases/10006395
50. WO Hours counts only time clocked on work orders: https://tms.shopview.com/cases/10006397
51. A Tech view user sees only Tech Time rows: https://tms.shopview.com/cases/10006402
52. Changing the Date Range updates every figure: https://tms.shopview.com/cases/10006404
53. The card shows only the user's own hours and share: https://tms.shopview.com/cases/10006408
54. A user without Time Clock cannot open My Timesheets: https://tms.shopview.com/cases/10006412
55. My Timesheets counts a 26-hour entry typed in by hand, with no tag: https://tms.shopview.com/cases/10008094
56. Opening and exporting the report changes no work order, timesheet or pay: https://tms.shopview.com/cases/10006415
57. Sales takes off credits and supplies that this report leaves out: https://tms.shopview.com/cases/10006423
58. Estimated Hrs read the same line estimate as the other reports: https://tms.shopview.com/cases/10006425
59. Design: Expanded lines show blue links, colored deltas and a bold Subtotal: https://tms.shopview.com/cases/10006437
60. Design: The CSV files are plain grids with the filter lines on top: https://tms.shopview.com/cases/10006452
61. Design: The empty state shows a magnifier and two lines of text: https://tms.shopview.com/cases/10006456
62. Design: Long and special names stay on one line on the report: https://tms.shopview.com/cases/10006468

VERIFY FOR THE FIRST TIME

D. 51 tests that were never run. Run them now.
1. Jobs counts a work order once even when it has two lines: https://tms.shopview.com/cases/10008579
2. Labor, parts and rates show without See Financial Data: https://tms.shopview.com/cases/10008580
3. Clocked Hrs of 1,000 or more show no thousands separator: https://tms.shopview.com/cases/10008581
4. Opened again from the menu, every filter is back on its default: https://tms.shopview.com/cases/10008582
5. A work order reversed and invoiced again counts only the new invoice: https://tms.shopview.com/cases/10008583
6. Negative parts split between technicians keep their minus amounts: https://tms.shopview.com/cases/10008588
7. A technician deleted after invoicing keeps the line on both tabs: https://tms.shopview.com/cases/10008589
8. A technician who clocks a line twice gets both times, on both tabs: https://tms.shopview.com/cases/10008590
9. A line clocked for a few minutes splits by the clock, not evenly: https://tms.shopview.com/cases/10008591
10. Parts Earned follows a part price changed before invoicing: https://tms.shopview.com/cases/10008594
11. Changing the technician on a finished line moves its credit: https://tms.shopview.com/cases/10008595
12. A line whose Tech time was never filled in counts 0.00 Tech Hrs: https://tms.shopview.com/cases/10008647
13. A part credited back on its own keeps its minus amount: https://tms.shopview.com/cases/10008587
14. Each labor rate alone keeps its part of a work order's labor fee: https://tms.shopview.com/cases/10008596
15. A link to another location opens for a user who has only one location: https://tms.shopview.com/cases/10008597
16. A link with a Custom range opens on the same two dates: https://tms.shopview.com/cases/10008598
17. A link copied with nothing selected still opens on the empty state: https://tms.shopview.com/cases/10008599
18. Labor Rate, Lines and Technician filters together keep the right figures: https://tms.shopview.com/cases/10008600
19. With every technician selected, one new to the list comes in selected: https://tms.shopview.com/cases/10008601
20. A labor rate list gets its search box at nine options, not at eight: https://tms.shopview.com/cases/10008602
21. Deleted technician is offered only for a location that has such work: https://tms.shopview.com/cases/10008603
22. Week and quarter ranges cover the same dates as Sales By Customer: https://tms.shopview.com/cases/10008604
23. A link made with no location ticked opens with No locations: https://tms.shopview.com/cases/10008648
24. A fixed-price line shows a long dash in Billed Labor Rate, sorted last: https://tms.shopview.com/cases/10008651
25. Each figure column sorts the technicians, highest first: https://tms.shopview.com/cases/10008605
26. A technician's lines sort by each figure and a dash stays last: https://tms.shopview.com/cases/10008606
27. WO Line, Location and Billed Labor Rate sort lines inside each technician: https://tms.shopview.com/cases/10008607
28. Lines finished on the same day sort by work order number, not by time: https://tms.shopview.com/cases/10008608
29. On Invoiced the Invoice column sorts by the number after the prefix: https://tms.shopview.com/cases/10008610
30. (No company) sorts as text, first from A to Z in Customer: https://tms.shopview.com/cases/10008650
31. A download made after a change has the newer figures: https://tms.shopview.com/cases/10008406
32. An export of clocked lines only says so and leaves the other lines out: https://tms.shopview.com/cases/10008611
33. The Technicians line starts with Unassigned, then Deleted technician: https://tms.shopview.com/cases/10008612
34. The Summary leaves out Location and Billed Labor Rate shown on screen: https://tms.shopview.com/cases/10008613
35. In the Expanded CSV lines have no Jobs and technicians no labor rate: https://tms.shopview.com/cases/10008614
36. The Locations line names the two locations picked out of three: https://tms.shopview.com/cases/10008615
37. With every technician unticked a download makes no file: https://tms.shopview.com/cases/10008616
38. Negative parts keep their minus amount in the PDF and the CSV: https://tms.shopview.com/cases/10008617
39. With Subtotal hidden the PDF shows Parts Earned in bold: https://tms.shopview.com/cases/10008618
40. A download that fails says so and works again afterwards: https://tms.shopview.com/cases/10008619
41. Names that look like formulas get an apostrophe in the CSV, not in the PDF: https://tms.shopview.com/cases/10008620
42. A download right after a tab change has the new tab's figures: https://tms.shopview.com/cases/10008621
43. The My Timesheets card counts only the location you are signed in to: https://tms.shopview.com/cases/10008622
44. The card counts lines assigned to the technician that nobody clocked: https://tms.shopview.com/cases/10008624
45. The day changes at the location's midnight, not the computer's: https://tms.shopview.com/cases/10008626
46. The next user on the same computer sees only their own figures: https://tms.shopview.com/cases/10008628
47. My Timesheets does not apply a date range over 366 days: https://tms.shopview.com/cases/10008649
48. When Completed and Invoiced Hours cannot load, My Timesheets says so: https://tms.shopview.com/cases/10008396
49. Labor Delta matches Sales By Customer for the same work: https://tms.shopview.com/cases/10008584
50. Design: The Location chip shows how many locations are ticked: https://tms.shopview.com/cases/10008585
51. Design: Three blue dots show under a technician while the lines load: https://tms.shopview.com/cases/10008586

E. 8 tests to set up one day and finish the next: 5 never run, 3 to run again. Both days must be in the same month: set them up by December 30 and finish them by December 31, or start again in January.
1. A Complete line invoiced later counts once, on its completion date: https://tms.shopview.com/cases/10006230
2. Equal lines of one work order keep the newest first: https://tms.shopview.com/cases/10008609
3. A forgotten clock-out is listed as Not counted and left out of the totals: https://tms.shopview.com/cases/10008085
4. The card counts clocked, completed and invoiced work each on its own day: https://tms.shopview.com/cases/10008623
5. A clock running since yesterday counts only the hours after midnight: https://tms.shopview.com/cases/10008625
6. My Timesheets and Timesheet Activities give the same totals: https://tms.shopview.com/cases/10008627
7. A forgotten internal clock-in is left out of the Totals row: https://tms.shopview.com/cases/10008629
8. Design: A forgotten clock-in on My Timesheets is marked and struck through: https://tms.shopview.com/cases/10008089

DO NOT RUN YET
- 44 tests in the folder "On hold - waiting for the developer": the two switches, the limit of 4,000 work orders, and the block on deleting a technician with finished work. Nikola expects the switches and the delete block on 30 December and the 4,000 limit right after, and will post in the thread "What we need from the developer".
- 40 tests in the folder "To be Run On Staging": only once the report is on staging.
- "A CSV over 50,000 rows is refused" (https://tms.shopview.com/cases/10006378), in the folder "Run at the end - discuss with Bilal first": its setup text changed, so run it at the end with the new text.
- For the switch tests: register the new organization first, then post its name in that thread and say which switch to turn on or off. Nikola does it.

Do not change, reopen or invoice the records these tests name, and do not add work orders at South Dallas Service Center, Fort Worth Fleet Center or Test-SV-13755 Location C.
