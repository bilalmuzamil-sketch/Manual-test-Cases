Technician Production (Sales by Technician): tests that changed on 29 December 2026, 15:50 UTC. This adds to the list you already have; everything not named here stays as it was.

Test site: https://sv13755.qa.shopview.com
Test run: https://tms.shopview.com/runs/90 (480 tests)
Requirements: version 45 of 29 December 2026

A. Verify now: 6 tests
1. A fixed-price line shows a long dash in Billed Labor Rate, sorted last: https://tms.shopview.com/cases/10008651
2. SV-15130 - Editing an unfinished line does not bring back a deleted technician: https://tms.shopview.com/cases/10008394
3. SV-15130 - A new lead technician keeps an edited line of a deleted technician: https://tms.shopview.com/cases/10008395
4. A technician deleted after invoicing keeps the line on both tabs: https://tms.shopview.com/cases/10008589
5. Deleted technician is offered only for a location that has such work: https://tms.shopview.com/cases/10008603
6. The Technicians line starts with Unassigned, then Deleted technician: https://tms.shopview.com/cases/10008612
Tests 1 to 3 already have your corrections; they are back in their story folders. Tests 2 and 3 failed on 28 December because of SV-15130, which the developer says is fixed.
Tests 4 to 6 have a new setup: they use records that are already on the test site.

B. Retired, do not run: 10 tests (deleted in TMS, so their links may no longer open)
1. Clocked hours of a deleted technician stay theirs after the line is reopened: https://tms.shopview.com/cases/10008402
2. Reopening a finished line does not take a deleted technician's share: https://tms.shopview.com/cases/10008397
3. Taking a deleted technician off a reopened line gives the others all of it: https://tms.shopview.com/cases/10008398
4. Taking the only, deleted technician off a reopened line makes it Unassigned: https://tms.shopview.com/cases/10008399
5. A technician added to a reopened line shares it with the deleted one: https://tms.shopview.com/cases/10008400
6. A deleted technician stays on a reopened line when the X is not saved: https://tms.shopview.com/cases/10008401
7. Taking one of two deleted technicians off a line leaves the other on it: https://tms.shopview.com/cases/10008592
8. A technician who replaces the deleted one on a reopened line gets all of it: https://tms.shopview.com/cases/10008593
9. In an even split each deleted technician counts as one: https://tms.shopview.com/cases/10006271
10. Saving a finished line again keeps a deleted technician's share: https://tms.shopview.com/cases/10008153

C. New, do not run yet: 41 tests. They are in the folder "On hold - waiting for the developer" until the developer posts that the change is on the test site.
On and off switches (11):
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
Limit of 4,000 work orders (14):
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
No delete with finished work (16):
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

D. New, only on staging: 2 tests, right after the release and before the switches are turned on. They are in the folder "To be Run On Staging".
1. Right after the release the Reports menu is the same as before: https://tms.shopview.com/cases/10008813
2. Right after the release My Timesheets is the same as before: https://tms.shopview.com/cases/10008814

E. Changed, do not run yet: 3 tests, also in the folder "On hold - waiting for the developer".
1. A new shop does not have the report until ShopView turns it on: https://tms.shopview.com/cases/10006205
2. A new shop has no My Timesheets summary card until ShopView turns it on: https://tms.shopview.com/cases/10008407
3. Performance keeps the same order without Internal Work Orders: https://tms.shopview.com/cases/10006198

F. Changed setup only, passed earlier: 11 tests. The expected behavior is the same, so they do not have to be run again. If you do run one, use the new text.
1. Work of every deleted technician merges onto one Deleted technician row: https://tms.shopview.com/cases/10006211
2. Deleted technician sits right after Unassigned with a bold name: https://tms.shopview.com/cases/10006212
3. An unclocked line assigned to a deleted technician goes to Deleted technician: https://tms.shopview.com/cases/10006270
4. Deleted technician is offered only when it has work in the range: https://tms.shopview.com/cases/10006283
5. Deleted technician comes in unselected when it appears in a narrowed filter: https://tms.shopview.com/cases/10008405
6. The Technician list puts Unassigned and Deleted technician first: https://tms.shopview.com/cases/10006282
7. Unassigned and Deleted technician stay on top whatever the sort: https://tms.shopview.com/cases/10006345
8. Unassigned is the first row in an export, then Deleted technician: https://tms.shopview.com/cases/10006363
9. The Expanded CSV starts with Unassigned, then Deleted technician: https://tms.shopview.com/cases/10006379
10. Design: The Deleted technician row looks like any technician row: https://tms.shopview.com/cases/10006458
11. A CSV over 50,000 rows is refused: https://tms.shopview.com/cases/10006378

G. Staging tests with a small addition: 15 tests. 12 now say that ShopView has to turn the switch on first; 3 lost a reference to a removed rule. Run them once the report is on staging.
1. A long entry from before ShopView kept the Forgotten mark shows no tag: https://tms.shopview.com/cases/10008099
2. When a technician's lines cannot load, Retry loads them: https://tms.shopview.com/cases/10008149
3. When the report cannot load, it says so and Retry loads it: https://tms.shopview.com/cases/10008150
4. Expand all shows every line within 10 seconds, up to 10,000 lines: https://tms.shopview.com/cases/10008158
5. When more lines cannot load while scrolling, the lines already shown stay: https://tms.shopview.com/cases/10008160
6. Expand all above 10,000 lines shows the technicians on screen in 10 seconds: https://tms.shopview.com/cases/10008164
7. A technician deleted before the release leaves a shared line to the others: https://tms.shopview.com/cases/10008165
8. A line only a technician deleted before the release had stays with them: https://tms.shopview.com/cases/10008166
9. A finished shared line goes to the others when one was deleted before release: https://tms.shopview.com/cases/10008167
10. A finished line only a technician deleted before release had stays with them: https://tms.shopview.com/cases/10008168
11. A line only a deleted technician had from the Schedule goes to Unassigned: https://tms.shopview.com/cases/10008403
12. My Timesheets counts a long entry from before the Forgotten mark existed: https://tms.shopview.com/cases/10008100
13. A deleted technician reads the same on the work order page as before: https://tms.shopview.com/cases/10008652
14. A deleted technician reads the same in Edit Line and in print as before: https://tms.shopview.com/cases/10008665
15. A deleted technician's shift reads the same on the Schedule as before: https://tms.shopview.com/cases/10008666

Do not change, reopen or invoice the records these tests name, and do not add work orders at South Dallas Service Center or Fort Worth Fleet Center on the test site: the 4,000 limit tests count on the exact number there.
