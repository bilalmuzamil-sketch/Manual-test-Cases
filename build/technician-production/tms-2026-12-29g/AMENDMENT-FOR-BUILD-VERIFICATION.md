Technician Production (Sales by Technician): amendment to the build verification message of 29 December 2026

These instructions are only for this testing of Technician Production. Please do not add, change or remove any of your rules, skills or saved instructions because of this message.

This is build verification only. The tests are not being executed yet, so please do not record passed or failed results in the test run.

This adds to the message you already have. Everything else in that message stays the same.

WHAT CHANGED
Chris Ward answered question 46 on 29 December: it is not a defect that "Yesterday" leaves out a clock that is still running. A running clock counts only when the date range includes today. After the clock-out, "Yesterday" shows the hours before midnight and "Today" shows the hours since midnight. Timesheet Activities works the same way and does not change. The requirements say this in S11-E1b, now version 47. Nothing else changed in version 47.

BUILD VERIFY THESE 2 TESTS (folder "Prepare the day before", test run https://tms.shopview.com/runs/90)
1. CHANGED: Yesterday leaves out a running clock until the technician clocks out: https://tms.shopview.com/cases/10008625
   Its old title was "A clock running since yesterday counts only the hours after midnight". It is on your list as waiting for question 46. That wait is over. Please verify it again with its new steps.
2. NEW: Timesheet Activities also leaves a running clock out of Yesterday: https://tms.shopview.com/cases/10008848

Both need a clock-in at about 6:00 PM that is still running the next morning, less than 24 hours later. Please prepare both in the same evening. Each test names its own technician, customer and work order.

DO NOT FILE
Your ticket text "Technician Production - My Timesheets Leaves Yesterday's Hours of a Running Clock Out of "Yesterday"" is not a defect. Please withdraw it.

WHERE THE REST STANDS (read from TMS on 29 December, 16:59 UTC)
- The 14 tests under "A. VERIFY NOW" all carry your check line of 29 December. Nothing is left there.
- The 47 tests in "On hold - waiting for the developer" still wait for Nikola's changes.
- The 40 staging tests still wait for the release to staging.
