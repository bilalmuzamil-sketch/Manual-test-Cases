Technician Production (Sales by Technician): tests to build verify, 29 December 2026. This list replaces every earlier one.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (444 tests)
The same list in Excel, with what changed in each test and why a test is not ready: https://github.com/bilalmuzamil-sketch/manual-test-cases/blob/claude/slack-session-setup-7v5itm/build/technician-production/tms-2026-12-29d/Technician-Production-readiness-2026-12-29-updated.xlsx

If you already started from the earlier list of today: only these 9 are new.
1. Each labor rate alone keeps its part of a work order's labor fee: https://tms.shopview.com/cases/10008596
2. When a technician's lines cannot load, Retry loads them: https://tms.shopview.com/cases/10008149
3. When the report cannot load, it says so and Retry loads it: https://tms.shopview.com/cases/10008150
4. When more lines cannot load while scrolling, the lines already shown stay: https://tms.shopview.com/cases/10008160
5. When Completed and Invoiced Hours cannot load, My Timesheets says so: https://tms.shopview.com/cases/10008396
6. A part credited back on its own keeps its minus amount: https://tms.shopview.com/cases/10008587
7. Week and quarter ranges cover the same dates as Sales By Customer: https://tms.shopview.com/cases/10008604
8. A shared link opens with every filter the same: https://tms.shopview.com/cases/10006298
9. A CSV over 50,000 rows is refused: https://tms.shopview.com/cases/10006378

A. Run now: 55 tests that were never run
1. Every shop has the report with no setting to turn on: https://tms.shopview.com/cases/10006205
2. A download made after a change has the newer figures: https://tms.shopview.com/cases/10008406
3. A new shop sees the My Timesheets summary card with no setting to turn on: https://tms.shopview.com/cases/10008407
4. Jobs counts a work order once even when it has two lines: https://tms.shopview.com/cases/10008579
5. Labor, parts and rates show without See Financial Data: https://tms.shopview.com/cases/10008580
6. Clocked Hrs of 1,000 or more show no thousands separator: https://tms.shopview.com/cases/10008581
7. Opened again from the menu, every filter is back on its default: https://tms.shopview.com/cases/10008582
8. A work order reversed and invoiced again counts only the new invoice: https://tms.shopview.com/cases/10008583
9. Labor Delta matches Sales By Customer for the same work: https://tms.shopview.com/cases/10008584
10. Design: The Location chip shows how many locations are ticked: https://tms.shopview.com/cases/10008585
11. Design: Three blue dots show under a technician while the lines load: https://tms.shopview.com/cases/10008586
12. Negative parts split between technicians keep their minus amounts: https://tms.shopview.com/cases/10008588
13. A technician deleted after invoicing keeps the line on both tabs: https://tms.shopview.com/cases/10008589
14. A technician who clocks a line twice gets both times, on both tabs: https://tms.shopview.com/cases/10008590
15. A line clocked for a few minutes splits by the clock, not evenly: https://tms.shopview.com/cases/10008591
16. Parts Earned follows a part price changed before invoicing: https://tms.shopview.com/cases/10008594
17. Changing the technician on a finished line moves its credit: https://tms.shopview.com/cases/10008595
18. A link to another location opens for a user who has only one location: https://tms.shopview.com/cases/10008597
19. A link with a Custom range opens on the same two dates: https://tms.shopview.com/cases/10008598
20. A link copied with nothing selected still opens on the empty state: https://tms.shopview.com/cases/10008599
21. Labor Rate, Lines and Technician filters together keep the right figures: https://tms.shopview.com/cases/10008600
22. With every technician selected, one new to the list comes in selected: https://tms.shopview.com/cases/10008601
23. A labor rate list gets its search box at nine options, not at eight: https://tms.shopview.com/cases/10008602
24. Deleted technician is offered only for a location that has such work: https://tms.shopview.com/cases/10008603
25. Each figure column sorts the technicians, highest first: https://tms.shopview.com/cases/10008605
26. A technician's lines sort by each figure and a dash stays last: https://tms.shopview.com/cases/10008606
27. WO Line, Location and Billed Labor Rate sort lines inside each technician: https://tms.shopview.com/cases/10008607
28. Lines finished on the same day sort by work order number, not by time: https://tms.shopview.com/cases/10008608
29. On Invoiced the Invoice column sorts by the number after the prefix: https://tms.shopview.com/cases/10008610
30. An export of clocked lines only says so and leaves the other lines out: https://tms.shopview.com/cases/10008611
31. The Technicians line starts with Unassigned, then Deleted technician: https://tms.shopview.com/cases/10008612
32. The Summary leaves out Location and Billed Labor Rate shown on screen: https://tms.shopview.com/cases/10008613
33. In the Expanded CSV lines have no Jobs and technicians no labor rate: https://tms.shopview.com/cases/10008614
34. The Locations line names the two locations picked out of three: https://tms.shopview.com/cases/10008615
35. With every technician unticked a download makes no file: https://tms.shopview.com/cases/10008616
36. Negative parts keep their minus amount in the PDF and the CSV: https://tms.shopview.com/cases/10008617
37. With Subtotal hidden the PDF shows Parts Earned in bold: https://tms.shopview.com/cases/10008618
38. A download that fails says so and works again afterwards: https://tms.shopview.com/cases/10008619
39. Names that look like formulas get an apostrophe in the CSV, not in the PDF: https://tms.shopview.com/cases/10008620
40. A download right after a tab change has the new tab's figures: https://tms.shopview.com/cases/10008621
41. The My Timesheets card counts only the location you are signed in to: https://tms.shopview.com/cases/10008622
42. The card counts lines assigned to the technician that nobody clocked: https://tms.shopview.com/cases/10008624
43. The day changes at the location's midnight, not the computer's: https://tms.shopview.com/cases/10008626
44. The next user on the same computer sees only their own figures: https://tms.shopview.com/cases/10008628
45. A line whose Tech time was never filled in counts 0.00 Tech Hrs: https://tms.shopview.com/cases/10008647
46. A link made with no location ticked opens with No locations: https://tms.shopview.com/cases/10008648
47. My Timesheets does not apply a date range over 366 days: https://tms.shopview.com/cases/10008649
48. (No company) sorts as text, first from A to Z in Customer: https://tms.shopview.com/cases/10008650
49. Each labor rate alone keeps its part of a work order's labor fee: https://tms.shopview.com/cases/10008596
50. When a technician's lines cannot load, Retry loads them: https://tms.shopview.com/cases/10008149
51. When the report cannot load, it says so and Retry loads it: https://tms.shopview.com/cases/10008150
52. When more lines cannot load while scrolling, the lines already shown stay: https://tms.shopview.com/cases/10008160
53. When Completed and Invoiced Hours cannot load, My Timesheets says so: https://tms.shopview.com/cases/10008396
54. A part credited back on its own keeps its minus amount: https://tms.shopview.com/cases/10008587
55. Week and quarter ranges cover the same dates as Sales By Customer: https://tms.shopview.com/cases/10008604

B. Run again now: 66 tests whose content changed after they passed
1. Performance keeps the same order without Internal Work Orders: https://tms.shopview.com/cases/10006198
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
13. In an even split each deleted technician counts as one: https://tms.shopview.com/cases/10006271
14. Clocked lines only drops every line nobody clocked: https://tms.shopview.com/cases/10006281
15. Labor rates sharing a name show as one option: https://tms.shopview.com/cases/10006289
16. A deleted labor rate keeps its old name while a counted line uses it: https://tms.shopview.com/cases/10006290
17. A labor rate made after a link was narrowed comes in selected: https://tms.shopview.com/cases/10006301
18. Chips that do not fit move to their own line under the tabs: https://tms.shopview.com/cases/10006302
19. Another location's labor rate is never called Deleted labor rate: https://tms.shopview.com/cases/10006303
20. A line on Completed shows Date, Work Order and every shown column: https://tms.shopview.com/cases/10006310
21. Long technician, customer, line and location names end in an ellipsis: https://tms.shopview.com/cases/10006319
22. A line clocked for under 36 seconds shows a dash in ELR: https://tms.shopview.com/cases/10006325
23. The columns run in a fixed order from Technician to Subtotal: https://tms.shopview.com/cases/10006330
24. The last money column is pinned when Subtotal is hidden: https://tms.shopview.com/cases/10006336
25. No column header wraps onto a second line: https://tms.shopview.com/cases/10006339
26. Text and numbers sort ascending first, figures descending first: https://tms.shopview.com/cases/10006343
27. A line column sorts lines inside each technician only: https://tms.shopview.com/cases/10006346
28. A figure column sorts lines inside each technician too: https://tms.shopview.com/cases/10006347
29. Numbers sort by the number after the location prefix: https://tms.shopview.com/cases/10006350
30. Empty values sort last both ways: https://tms.shopview.com/cases/10006352
31. Ties fall back to the technician name: https://tms.shopview.com/cases/10006353
32. Column choice, sort and tab are remembered but other filters are not: https://tms.shopview.com/cases/10006354
33. The Expanded PDF holds every line under its technician: https://tms.shopview.com/cases/10006359
34. An export follows the screen's filters, sort and shown columns: https://tms.shopview.com/cases/10006361
35. A narrowed Technician filter adds a Technicians line: https://tms.shopview.com/cases/10006365
36. A narrowed Labor Rate filter adds a Labor Rates line: https://tms.shopview.com/cases/10006366
37. The CSV holds plain numbers with signed Labor Delta: https://tms.shopview.com/cases/10006370
38. Exports trim spaces around text values: https://tms.shopview.com/cases/10006372
39. A PDF over 1,000 rows is refused: https://tms.shopview.com/cases/10006377
40. Clear all filters does not show when only Date or Hours differs: https://tms.shopview.com/cases/10006381
41. Switching location in the top bar keeps the tab and every filter: https://tms.shopview.com/cases/10006384
42. A deselected technician stays deselected after a location switch: https://tms.shopview.com/cases/10006385
43. Below 1,024 px the filters become the mobile chip row: https://tms.shopview.com/cases/10006395
44. WO Hours counts only time clocked on work orders: https://tms.shopview.com/cases/10006397
45. A Tech view user sees only Tech Time rows: https://tms.shopview.com/cases/10006402
46. Changing the Date Range updates every figure: https://tms.shopview.com/cases/10006404
47. The card shows only the user's own hours and share: https://tms.shopview.com/cases/10006408
48. A user without Time Clock cannot open My Timesheets: https://tms.shopview.com/cases/10006412
49. Opening and exporting the report changes no work order, timesheet or pay: https://tms.shopview.com/cases/10006415
50. Sales takes off credits and supplies that this report leaves out: https://tms.shopview.com/cases/10006423
51. Estimated Hrs read the same line estimate as the other reports: https://tms.shopview.com/cases/10006425
52. Design: Expanded lines show blue links, colored deltas and a bold Subtotal: https://tms.shopview.com/cases/10006437
53. Design: The CSV files are plain grids with the filter lines on top: https://tms.shopview.com/cases/10006452
54. Design: The empty state shows a magnifier and two lines of text: https://tms.shopview.com/cases/10006456
55. Design: Long and special names stay on one line on the report: https://tms.shopview.com/cases/10006468
56. Clearing every labor rate shows the empty state: https://tms.shopview.com/cases/10008055
57. Daily reports can add up to a few cents away from the report for both days: https://tms.shopview.com/cases/10008057
58. Negative parts are taken off the Totals row: https://tms.shopview.com/cases/10008061
59. A reopened filter panel lists the ticked values first: https://tms.shopview.com/cases/10008076
60. My Timesheets counts a 26-hour entry typed in by hand, with no tag: https://tms.shopview.com/cases/10008094
61. Sorting a technician with over 500 lines sorts all of their lines: https://tms.shopview.com/cases/10008147
62. A technician deleted before the line is finished leaves it to the others: https://tms.shopview.com/cases/10008155
63. After opening a filtered link, a technician new to the list comes in unselected: https://tms.shopview.com/cases/10008163
64. The report loads with only one labor rate selected from a long list: https://tms.shopview.com/cases/10008169
65. A shared link opens with every filter the same: https://tms.shopview.com/cases/10006298
66. A CSV over 50,000 rows is refused: https://tms.shopview.com/cases/10006378

C. Set up one day, run the next: 9 tests, in the folder "Prepare the day before - needs a wait past midnight". Both days must be in the same month: set them up by December 30 and run them by December 31, or start again in January (not across the month change).
1. Equal lines of one work order keep the newest first: https://tms.shopview.com/cases/10008609
2. The card counts clocked, completed and invoiced work each on its own day: https://tms.shopview.com/cases/10008623
3. A clock running since yesterday counts only the hours after midnight: https://tms.shopview.com/cases/10008625
4. My Timesheets and Timesheet Activities give the same totals: https://tms.shopview.com/cases/10008627
5. A forgotten internal clock-in is left out of the Totals row: https://tms.shopview.com/cases/10008629
6. A Complete line invoiced later counts once, on its completion date: https://tms.shopview.com/cases/10006230
7. Design: The Deleted technician row looks like any technician row: https://tms.shopview.com/cases/10006458
8. A forgotten clock-out is listed as Not counted and left out of the totals: https://tms.shopview.com/cases/10008085
9. Design: A forgotten clock-in on My Timesheets is marked and struck through: https://tms.shopview.com/cases/10008089

D. Do not run yet: 45 tests
- 10 tests in the folder "On hold - waiting for the developer".
- 35 tests in the folder "To be Run On Staging": only once Technician Production is on staging.

Do not change or add to: work order S13755-20874 (TP S4), work order S3-11305 (Fort Worth Fleet Center), and anything at Test-SV-13755 Location C.
