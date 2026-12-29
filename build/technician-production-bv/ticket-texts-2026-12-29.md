# Technician Production: ticket texts, 29 Dec 2026

**Update, 16:30 UTC:** the requirements page is now version 45. Text 1: the quoted rules are unchanged in it. **Text 2 is WITHDRAWN (17:05 UTC):** version 47 (S11-E1b) says that a range ending before today leaves a running clock out until the clock-out. **Text 3 is WITHDRAWN:** its rule (S4-E5c) was removed. Tickets are filed by the test-running session, not by this one (QA lead, 29 Dec).

**Nothing here is filed or sent.** Each one was seen on the QA site on 29 Dec 2026, version v26.52.5-1bc8dfc, and compared with the requirements page as it reads today (version 44). Searched in Jira on 29 Dec 2026: no ticket for any of the three.
Shape when filed: Story Defect, priority Medium, under the story named, linked "relates to" that story, one picture added.

---

## Text 1: downloads with every technician unticked
**Title:** Technician Production - Downloads Are Greyed Out Instead of Showing "Empty export" When Every Technician Is Unticked
**Story:** SV-13761 (Technician Production - Exports)

**What the PRD requires:** with no rows on screen, a download makes no file and a warning says "Empty export".
**What happens instead:** when the user unticks every technician, all four downloads are greyed out. Nothing can be clicked and no message explains why.

**Steps to Reproduce**
1. Open **Reports > Technician Production**, **Completed** tab, with at least one technician listed.
2. Click the **Technician** chip and click **Select all**, so that nobody is ticked. Press Escape.
   - The table says "No record matches these filters".
3. Click the three dots at the top right of the report.

**Actual Result:** "Download Summary (PDF)", "Download Expanded View (PDF)", "Download Summary (CSV)" and "Download Expanded View (CSV)" are all greyed out. No message shows.
**Expected Result:** the download can be clicked. No file downloads, and a warning shows "Empty export" with "Export didn't yield any results" for about 5 seconds.

**How often:** every time (4 out of 4, on two versions).
**What works right:** with technicians ticked all four can be clicked. In a month with no work at all, the download can be clicked and the "Empty export" warning shows.
**Environment:** https://sv13755.qa.shopview.com/reports/technician-production, build v26.52.5-1bc8dfc, Admin, 29 Dec 2026.
**Source:** Technician Production Report PRD, version 44 (Confluence page 1042710552, read 29 Dec 2026), S8-N1: *"With no rows on screen, no file is made; a warning toast shows "Empty export" with "Export didn't yield any results" and fades after 5 seconds."* S5-N5: *"Deselecting every technician, every labor rate or every location shows the empty state (S9-R1)."*
**Test:** [C10008616: With every technician unticked a download makes no file](https://tms.shopview.com/cases/10008616)

---

## Text 2, WITHDRAWN: a clock running since yesterday
**Title:** Technician Production - My Timesheets Leaves Yesterday's Hours of a Running Clock Out of "Yesterday"
**Story:** SV-14146 (Technician Production - My Timesheets summary)

**What the PRD requires:** WO Hours counts the user's own time clocked in the chosen dates, and a clock running for less than 24 hours counts up to now.
**What happens instead:** when a technician clocked in yesterday evening and is still clocked in, "Yesterday" does not list that clock and counts none of its hours. "Today" counts its hours since midnight correctly.

**Steps to Reproduce**
1. As a technician, clock in on a work order line at 8:00 PM and do not clock out.
2. The next morning open **My Timesheets** and set **Date Range** to **Today**.
   - WO Hours counts the hours since midnight. This is right.
3. Set **Date Range** to **Yesterday**.
4. Clock out, and set **Date Range** to **Yesterday** again.

**Actual Result:** in step 3 the clock is not listed and its 4.00 hours (8:00 PM to midnight) are missing. In step 4, after the clock-out, the 4.00 hours appear.
**Expected Result:** in step 3 "Yesterday" already counts the 4.00 hours from 8:00 PM to midnight.

**Numbers seen:** while running, Yesterday WO Hours 2.00; after the clock-out, 6.00. Repeated with a second clock with the same start: 6.00 while running, 10.00 after.
**How often:** every time (2 out of 2 clocks on My Timesheets, on two versions).
**Good to know before filing:** **Reports > Timesheet Activities** does the same: "Yesterday" leaves the running clock out there too. The PRD also says that both pages must give the same hours ("My Timesheets Totals count what Timesheet Activities counts"). A developer can therefore answer that it works as agreed. The product owner should say which of the two lines wins.
**Environment:** https://sv13755.qa.shopview.com, build v26.52.5-1bc8dfc, a technician of our own at our own test location, 29 Dec 2026.
**Source:** same PRD, version 44, S11-R3: *"Clocked Hours has one row, "WO Hours": the user's own time clocked on work orders in the date range at the signed-in location. Internal time is not counted."* S11-E1b: *"A clock running for less than 24 hours counts up to now."*
**Test:** [C10008625: A clock running since yesterday counts only the hours after midnight](https://tms.shopview.com/cases/10008625)

---

## Text 3, WITHDRAWN (new, found today, not asked for): Edit Line of a finished line
**Title:** Technician Production - Edit Line Says "Deleted technician" on a Finished Line That Was Never Reopened
**Story:** SV-13757 (Technician Production - How a line is credited)

**What the PRD requires:** only a reopened line shows "Deleted technician" in Edit Line. On every other line Edit Line stays as it is today.
**What happens instead:** a finished line that was never reopened shows "Deleted technician" as well.

**Steps to Reproduce**
1. On a work order, put two technicians on a line and complete the line without anyone clocking time on it.
2. Delete one of the two in **Settings > Staff**.
3. Open the work order and click the title of that finished line. Do not reopen it.

**Actual Result:** Technicians shows the first technician and "Deleted technician", each with an X.
**Expected Result:** the window reads as it did before this feature. On staging, which does not have the feature yet, such a line reads "Deleted user" (picture of 28 Dec 2026 in the test).

**How often:** 2 out of 2 looks at a new line made for this check, and on every other finished line looked at today.
**Environment:** https://sv13755.qa.shopview.com, build v26.52.5-1bc8dfc, Admin, South Dallas Service Center, 29 Dec 2026.
**Source:** same PRD, version 44, S4-E5c: *"Outside this report, only Edit Line on a reopened line changes how a deleted technician appears. Edit Line on every other line, the work order page, Schedule, prints and other reports stay as they are today."*
**Test:** [C10008665: A deleted technician reads the same in Edit Line and in print as before](https://tms.shopview.com/cases/10008665) (it runs on staging after the release and would fail there)

---

## Text 4 (new, found while checking the fix for SV-15130): the lead technician is lost
**Title:** Work Order - New Lead Technician Is Dropped From an Unassigned Line When Edit Line Is Saved Right After Picking the Lead
**Where it belongs:** the work order page, not the report. Not checked on staging yet, so it is not known whether today's version does it too.

**Steps to Reproduce**
1. Open a work order with one unfinished line that has nobody on it.
2. Pick a technician in **Lead Technician**.
3. Within about 4 seconds click the line's title. Under Technicians the list is empty at first, then the new lead shows.
4. Change the **Title** and click **Save & Close**.
5. Reload the page and open **Edit Line** again.

**Actual Result:** the line has no technician, although the window showed the new lead when it was saved. When the line is finished, its hours are under "Unassigned" in Technician Production.
**Expected Result:** the new lead stays on the line.

**How often:** 6 out of 6 when Edit Line was opened within about 4 seconds; waiting 12 seconds inside the window did not help. 0 out of 2 when the page was reloaded, or 20 seconds passed, before opening Edit Line. It happens with and without a deleted technician, so it is not part of SV-15130.
**Environment:** https://sv13755.qa.shopview.com, build v26.52.5-1bc8dfc, Admin, South Dallas Service Center, 29 Dec 2026. Work orders S13755-20943, S13755-20944, S13755-20949 to S13755-20952.
**Seen in:** [C10008395: A new lead technician keeps an edited line of a deleted technician](https://tms.shopview.com/cases/10008395), when its steps 2 and 3 are done very fast.
