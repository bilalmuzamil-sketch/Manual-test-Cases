Tests to build verify, 31 December 2026: Technician Production

These instructions are only for this testing of Technician Production. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

This is build verification only. Please do not record passed or failed results in the test run because of this message. When you are done, please prepare the list for the tester session, so that it can run these tests.

Test run: https://tms.shopview.com/runs/90
Test site: https://sv13755.qa.shopview.com (v26.53.1-e1be285)
Requirements: version 50 of 31 December: https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1042710552/Technician+Production+Report

WHAT CHANGED (Chris Ward, question 16 and T18 on "Technician Production PRD Review": https://claude.ai/artifact/TknEYSoJJ6o5N7LdQKwFVd)
- One date picked and Apply clicked shows that one day, in the report and on My Timesheets (S5-R2a, S11-N3).
- A date range that is all in the future leaves out an open clock, with the My Timesheets summary card switched on or off (S11-E1b).
Both are already on the test site; Chris says no build change is needed.

NEW, verify now (4)
1. One date picked and applied on the report shows only that day: https://tms.shopview.com/cases/10008882
2. One date picked and applied on My Timesheets shows only that day: https://tms.shopview.com/cases/10008883
3. With the summary card off, a future date range leaves out a running clock: https://tms.shopview.com/cases/10008884
4. With the summary card off, a future range leaves out a clock open over 24 hours: https://tms.shopview.com/cases/10008885
Tests 3 and 4 each need a new organization. The summary card is off there from the start, so the developer is not needed.

UPDATED: none. RETIRED: none. WAITING: none of the four.

NOT NOW: "A link copied with nothing selected still opens on the empty state" (https://tms.shopview.com/cases/10008599, ticket https://shopview.atlassian.net/browse/SV-15412) stays Failed. Chris decided that the fix comes with the second release, not the first. Run it again when the second release is on the test site.
