Tests to build verify, 30 December 2026: Technician Production, PO and Receiving

These instructions are only for this testing of Technician Production and PO and Receiving. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

This is build verification only. Please do not record passed or failed results in the test run because of this message.

=== TECHNICIAN PRODUCTION (Sales By Technician) ===
Test run: https://tms.shopview.com/runs/90
Test site: https://sv13755.qa.shopview.com (v26.52.5-42a1b5e, updated 30 December, 15:59 UTC)
Requirements: version 49 of 30 December: https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1042710552/Technician+Production+Report

WHAT CHANGED
- A declined line is not finished work. A technician who is only on a declined line of a Complete, Invoiced or Paid work order can now be deleted, and the line then reads Unassigned (S4-E5, S4-E5a; Chris Ward, question 47 on "Sales by Technician questions").
- Any clock record still blocks the delete, for every staff member, shop time included, also while the clock is running (S4-E5; question 15 on "Technician Production PRD Review").
- On My Timesheets a clock that is still open is listed only when the date range includes today (S11-E1, S11-E1b; question T17 on the same page).

UPDATED, verify again (2). The expected result is now the opposite of before.
1. A technician only on a declined line of a Complete work order can be deleted: https://tms.shopview.com/cases/10008832
2. A technician only on a declined line of an invoiced work order can be deleted: https://tms.shopview.com/cases/10008833

NEW, verify now (8)
3. A technician only on a declined line of a paid work order can be deleted: https://tms.shopview.com/cases/10008855
4. A declined line approved after the delete goes to Unassigned: https://tms.shopview.com/cases/10008856
5. A declined line approved after the delete goes to the technician left on it: https://tms.shopview.com/cases/10008857
6. A technician with clocked time on a declined line cannot be deleted: https://tms.shopview.com/cases/10008858
7. A technician still clocked into a declined line cannot be deleted: https://tms.shopview.com/cases/10008859
8. An office user with only shop time cannot be deleted: https://tms.shopview.com/cases/10008860
9. A technician whose shop time is still running cannot be deleted: https://tms.shopview.com/cases/10008861
10. Yesterday does not list a clock still open after 24 hours: https://tms.shopview.com/cases/10008862

NEW, please wait (2). The developer's change was made on 30 December but is not on the test site yet. They are in the folder "On hold - waiting for the developer".
11. A date range in the future leaves out a running clock: https://tms.shopview.com/cases/10008863
12. A date range in the future leaves out a clock open more than 24 hours: https://tms.shopview.com/cases/10008864

RETIRED: none.
DO NOT FILE: the ticket text "Staff - Technician on a Declined Line of a Complete or Invoiced Work Order Can Be Deleted". It is not a defect.

=== PO AND RECEIVING ===
Nothing to verify. No test was updated, added or retired: there is no new answer on "PO and Receiving questions" or "Fast POs PRD Review" since the last update of the tests.
