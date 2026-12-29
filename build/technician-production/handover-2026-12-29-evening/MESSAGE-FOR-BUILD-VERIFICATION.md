Technician Production (Sales by Technician): tests to build verify, 29 December 2026, evening. This replaces the earlier build verification lists of today.

These instructions are only for this testing of Technician Production. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

Test site: https://sv13755.qa.shopview.com (version v26.52.5-1bc8dfc when this list was made)
Test run: https://tms.shopview.com/runs/90 (483 tests)
Requirements: version 46 of 29 December 2026

How this list was made: for every test, its last text change was compared with your last check. 373 tests carry your check line of 29 December and have not changed since, so they are not listed. The 101 tests below were created or changed and have no check after that.

A. VERIFY NOW: 14 tests
Their setup was changed on 29 December, after your check. They use records that are already on the test site. Please do not edit, reopen or invoice those records and do not make them again. Verify them before the next version arrives.
1. Work of every deleted technician merges onto one Deleted technician row: https://tms.shopview.com/cases/10006211
2. Deleted technician sits right after Unassigned with a bold name: https://tms.shopview.com/cases/10006212
3. An unclocked line assigned to a deleted technician goes to Deleted technician: https://tms.shopview.com/cases/10006270
4. A technician deleted after invoicing keeps the line on both tabs: https://tms.shopview.com/cases/10008589
5. The Technician list puts Unassigned and Deleted technician first: https://tms.shopview.com/cases/10006282
6. Deleted technician is offered only when it has work in the range: https://tms.shopview.com/cases/10006283
7. Deleted technician comes in unselected when it appears in a narrowed filter: https://tms.shopview.com/cases/10008405
8. Deleted technician is offered only for a location that has such work: https://tms.shopview.com/cases/10008603
9. Unassigned and Deleted technician stay on top whatever the sort: https://tms.shopview.com/cases/10006345
10. Unassigned is the first row in an export, then Deleted technician: https://tms.shopview.com/cases/10006363
11. The Expanded CSV starts with Unassigned, then Deleted technician: https://tms.shopview.com/cases/10006379
12. The Technicians line starts with Unassigned, then Deleted technician: https://tms.shopview.com/cases/10008612
13. Design: The Deleted technician row looks like any technician row: https://tms.shopview.com/cases/10006458
14. A CSV over 50,000 rows is refused: https://tms.shopview.com/cases/10006378
You can run "A CSV over 50,000 rows is refused" now. No need to talk to Bilal first, although the test itself says so. Its data is already on the test site: 3,971 work orders, just under the limit of 4,000 that Nikola is adding, so please run it before that limit arrives and do not finish more work orders at its three locations before that.

B. VERIFY WHEN NIKOLA POSTS THAT THE CHANGE IS ON THE TEST SITE: 47 tests in the folder "On hold - waiting for the developer"
The site does not have these changes yet, so these tests cannot be verified today. Nikola posts in the Slack thread "What we need from the developer".

B1. The on/off switches: 14 tests (expected 30 December). A tester registers the new organization, then its name and the switch to turn on or off go to Nikola in that thread.
1. Turning the report on for a shop makes it appear at once: https://tms.shopview.com/cases/10008802
2. Turning the report off for a shop closes it for someone who has it open: https://tms.shopview.com/cases/10008803
3. With only the report on, My Timesheets has no summary card: https://tms.shopview.com/cases/10008804
4. With only the summary card on, My Timesheets has it but the report is absent: https://tms.shopview.com/cases/10008805
5. With the summary card off, a forgotten clock-out has no mark on My Timesheets: https://tms.shopview.com/cases/10008806
6. With the summary card off, Totals adds up only the rows loaded so far: https://tms.shopview.com/cases/10008807
7. Turning the summary card on changes nothing else on My Timesheets: https://tms.shopview.com/cases/10008808
8. Turning the report off and on again changes no figures: https://tms.shopview.com/cases/10008809
9. Turning the summary card off and on again changes no hours: https://tms.shopview.com/cases/10008810
10. A shop has no setting for the report or the summary card: https://tms.shopview.com/cases/10008811
11. With the report off, the phone menu does not list it: https://tms.shopview.com/cases/10008812
12. A new shop does not have the report until ShopView turns it on: https://tms.shopview.com/cases/10006205
13. A new shop has no My Timesheets summary card until ShopView turns it on: https://tms.shopview.com/cases/10008407
14. Performance keeps the same order without Internal Work Orders: https://tms.shopview.com/cases/10006198

B2. A technician with finished work cannot be deleted: 19 tests (expected 30 December). "A shop with the report switched off also cannot delete a technician with work" needs the switches too. The three new tests of this evening are here: "A technician put on a finished line from the Schedule cannot be deleted", "Removing the shift lets a technician on a finished line be deleted" and "A technician with only an unfinished line from the Schedule can be deleted".
1. A technician with a finished line cannot be deleted: https://tms.shopview.com/cases/10008829
2. A technician with a line on an invoiced work order cannot be deleted: https://tms.shopview.com/cases/10008830
3. A technician with a line on a paid work order cannot be deleted: https://tms.shopview.com/cases/10008831
4. A technician on a declined line of a Complete work order cannot be deleted: https://tms.shopview.com/cases/10008832
5. A technician on a declined line of an invoiced work order cannot be deleted: https://tms.shopview.com/cases/10008833
6. A technician with clocked time on an unfinished line cannot be deleted: https://tms.shopview.com/cases/10008834
7. A technician who is clocked in right now cannot be deleted: https://tms.shopview.com/cases/10008835
8. A technician with finished work at another location cannot be deleted: https://tms.shopview.com/cases/10008836
9. A deactivated technician with finished work still cannot be deleted: https://tms.shopview.com/cases/10008837
10. A shop with the report switched off also cannot delete a technician with work: https://tms.shopview.com/cases/10008838
11. A line finished while the staff window is open still stops the delete: https://tms.shopview.com/cases/10008839
12. A clock-in made while the staff window is open still stops the delete: https://tms.shopview.com/cases/10008840
13. A technician taken off a finished line can be deleted, and the others get it: https://tms.shopview.com/cases/10008841
14. A technician whose only finished line is reopened can be deleted: https://tms.shopview.com/cases/10008842
15. A technician whose reopened line is finished again cannot be deleted: https://tms.shopview.com/cases/10008843
16. A technician with no work can still be deleted: https://tms.shopview.com/cases/10008844
17. A technician put on a finished line from the Schedule cannot be deleted: https://tms.shopview.com/cases/10008845
18. Removing the shift lets a technician on a finished line be deleted: https://tms.shopview.com/cases/10008846
19. A technician with only an unfinished line from the Schedule can be deleted: https://tms.shopview.com/cases/10008847

B3. The limit of 4,000 work orders: 14 tests (expected right after the first two)
1. Over 4,000 work orders the report shows a message with Retry: https://tms.shopview.com/cases/10008815
2. The report still loads at exactly 4,000 work orders and stops at 4,001: https://tms.shopview.com/cases/10008816
3. Picking a shorter date range loads the report again after the limit message: https://tms.shopview.com/cases/10008817
4. Unticking a location loads the report again after the limit message: https://tms.shopview.com/cases/10008818
5. The 4,000 limit counts every work order, also with one technician selected: https://tms.shopview.com/cases/10008819
6. The 4,000 limit counts every work order, also with Lines and Labor Rate narrowed: https://tms.shopview.com/cases/10008820
7. With every technician unticked the empty state shows, not the limit message: https://tms.shopview.com/cases/10008821
8. With every labor rate unticked the empty state shows, not the limit message: https://tms.shopview.com/cases/10008822
9. The 4,000 limit counts only the work orders of the open tab: https://tms.shopview.com/cases/10008823
10. A quick change from a too long range to this month leaves no limit message: https://tms.shopview.com/cases/10008824
11. A link to a range over 4,000 work orders opens with the limit message: https://tms.shopview.com/cases/10008825
12. Over 4,000 work orders all four downloads are refused: https://tms.shopview.com/cases/10008826
13. The 4,000 limit message comes before the 50,000 row message: https://tms.shopview.com/cases/10008827
14. The 4,000 limit message comes before the Empty export message: https://tms.shopview.com/cases/10008828

B4. Please look at these 5 again on that version too. You already checked them, but the app is being changed again in what they test (SV-15130 and deleting a technician on an unfinished line).
1. SV-15130 - Editing an unfinished line does not bring back a deleted technician: https://tms.shopview.com/cases/10008394
2. SV-15130 - A new lead technician keeps an edited line of a deleted technician: https://tms.shopview.com/cases/10008395
3. A technician deleted before the line is finished leaves it to the others: https://tms.shopview.com/cases/10008155
4. When the first technician on an unfinished line is deleted, the others get it: https://tms.shopview.com/cases/10008156
5. When the only technician on an unfinished line is deleted, it goes to Unassigned: https://tms.shopview.com/cases/10008157

C. VERIFY WHEN THE REPORT IS ON STAGING: 40 tests in the folder "To be Run On Staging"
No date yet. Nikola tells us at least a day before.
1. Technician Efficiency shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10006416
2. Sales By Customer shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10006417
3. Technician Utilization shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10006418
4. Sales By Representative shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10006419
5. Timesheet Activities shows the same records once the feature is on staging: https://tms.shopview.com/cases/10006420
6. A long entry from before ShopView kept the Forgotten mark shows no tag: https://tms.shopview.com/cases/10008099
7. My Timesheets counts a long entry from before the Forgotten mark existed: https://tms.shopview.com/cases/10008100
8. Expand all shows every line within 10 seconds, up to 10,000 lines: https://tms.shopview.com/cases/10008158
9. Expand all above 10,000 lines shows the technicians on screen in 10 seconds: https://tms.shopview.com/cases/10008164
10. A technician deleted before the release leaves a shared line to the others: https://tms.shopview.com/cases/10008165
11. A line only a technician deleted before the release had stays with them: https://tms.shopview.com/cases/10008166
12. A finished shared line goes to the others when one was deleted before release: https://tms.shopview.com/cases/10008167
13. A finished line only a technician deleted before release had stays with them: https://tms.shopview.com/cases/10008168
14. A line only a deleted technician had from the Schedule goes to Unassigned: https://tms.shopview.com/cases/10008403
15. Sales shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008630
16. Advisor Analysis shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008631
17. Shop Efficiency shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008632
18. Work In Progress shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008633
19. Internal Work Orders shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008634
20. Sales By Tier shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008635
21. Sales By Category shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008636
22. Parts Velocity shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008637
23. Inventory Value shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008638
24. Sales Tax Collected shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008639
25. A/R Aging Summary shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008640
26. A/R Aging Detail keeps its figures and pinned row once the feature is on staging: https://tms.shopview.com/cases/10008641
27. A/R Aging Collection shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008642
28. A/P Aging Summary shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008643
29. A/P Aging Detail keeps its figures and pinned row once the feature is on staging: https://tms.shopview.com/cases/10008644
30. A/P Unpaid Invoices shows the same figures once the feature is on staging: https://tms.shopview.com/cases/10008645
31. Saved links of two other reports still open with the same filters: https://tms.shopview.com/cases/10008646
32. A deleted technician reads the same on the work order page as before: https://tms.shopview.com/cases/10008652
33. A deleted technician reads the same in Edit Line and in print as before: https://tms.shopview.com/cases/10008665
34. A deleted technician's shift reads the same on the Schedule as before: https://tms.shopview.com/cases/10008666
35. The Part Sales list shows the same prices once the feature is on staging: https://tms.shopview.com/cases/10008667
36. When a technician's lines cannot load, Retry loads them: https://tms.shopview.com/cases/10008149
37. When the report cannot load, it says so and Retry loads it: https://tms.shopview.com/cases/10008150
38. When more lines cannot load while scrolling, the lines already shown stay: https://tms.shopview.com/cases/10008160
39. Right after the release the Reports menu is the same as before: https://tms.shopview.com/cases/10008813
40. Right after the release My Timesheets is the same as before: https://tms.shopview.com/cases/10008814

Already checked by you, so not listed above. You found a difference in both. The second one is now question 46 to Chris Ward (29 December), so please wait for the answer before anyone files it:
1. With every technician unticked a download makes no file: https://tms.shopview.com/cases/10008616
2. A clock running since yesterday counts only the hours after midnight: https://tms.shopview.com/cases/10008625
