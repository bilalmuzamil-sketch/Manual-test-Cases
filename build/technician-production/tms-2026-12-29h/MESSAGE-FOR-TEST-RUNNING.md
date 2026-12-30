**Technician Production: folder change in TMS, and two tests that wait for Chris**

These instructions are only for this testing of Technician Production. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

**1. What changed in TMS (30 Dec 2026, 08:15 UTC)**
The 47 tests from the folder "On hold - waiting for the developer" are now in their story folders. Only the folder changed. The test texts, the test numbers and all results in the run https://tms.shopview.com/runs/90 are the same, so nothing has to be run again.
- Story 0: Turn the report and the card on or off for a shop (new folder): 11 tests
- Story 1: 2 tests
- Story 4: 19 tests
- Story 8: 3 tests
- Story 9: 11 tests
- Story 11: 1 test

The on-hold folder no longer exists. If a script or a status page looks for that folder, please use the story folders instead.

**2. Two tests wait for question 47**
- A technician on a declined line of a Complete work order cannot be deleted: https://tms.shopview.com/cases/10008832
- A technician on a declined line of an invoiced work order cannot be deleted: https://tms.shopview.com/cases/10008833

Please leave both without a result and file no ticket for them until Chris answers question 47 on "Sales by Technician questions": https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci
- If Chris answers that Delete is greyed out: both tests are right as they are. Please run them, and if the technician can still be deleted, mark them Failed and ask Bilal about a ticket.
- If Chris answers that the technician can be deleted: please don't run them yet. The test-writing session corrects both tests first, after Bilal's yes.

**3. The other 8 tests without a result**
They are the switch tests in Story 0. Nothing changes for them: please go on as you planned with Nikola's switches.
