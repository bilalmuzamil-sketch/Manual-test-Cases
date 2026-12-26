# Technician Production (Sales by Technician): questions 27 to 30 for Chris Ward - DRAFT, not on his page
Read 26 Dec 2026: PRD v37, technical plan v3, his Slack message of 26 Dec 2026 (version v26.52.3-c7d8395), and the code of that version for facts only.

**27. Will every shop have the report on release day, now that it has an on/off switch?**
The PRD says "Available on release to every shop, for every user with 'Page Access → Reports', with no feature flag." The technical plan says the same. The new version has a switch, and a new shop starts with it off.
- (a) RECOMMENDED: the switch is only for the rollout. Every shop, new ones too, has it on from release day, and the PRD says so in one line. Why: the promise to shops stays as written.
- (b) The switch stays and shops are turned on one by one. The PRD then says who turns it on and when.
Test it decides: https://tms.shopview.com/cases/10006205

**28. When should "Too many lines to show. Narrow the date range or filters." appear, and will the new messages be in the PRD?**
Your message says Expand all can show it. In the new version Expand all with more than 10,000 lines opens every technician and loads them one by one, with no message; the message appears only for one technician with more than 50,000 lines. The PRD and the design have none of the new texts: this one, "Too many reports are running at once. Please wait for one to finish and try again.", and the message with the Retry button.
- (a) RECOMMENDED: keep it as the new version does it, and add the three messages with their limits to PRD section 8. Why: Expand all still works on a long range.
- (b) Expand all itself should show the message above a limit you name.

**29. How fast should Expand all be, now that lines load after the click?**
The PRD (S6-R18) says "Expand all on a year at one location (about 8,600 rows) shows the table within 1 second." That was written when the lines were already on the page.
- (a) RECOMMENDED: every technician opens within 1 second and the lines follow, all of them within a time you name (we suggest 5 seconds, as for the report itself in S2-R13).
- (b) All lines must still show within 1 second.
Test it decides: https://tms.shopview.com/cases/10006320

**30. A technician is deleted while a line is still open. Who gets the line when it is finished?**
Your message covers lines that were already finished. Example: a 2.00-hour line is assigned to Ana and Dan, Dan is deleted, then Ana's line is marked Complete and nobody clocked it. In the new version Dan is taken off open lines, so Ana gets 2.00 hours. The PRD (S4-E5, S4-E6) does not say which case it means.
- (a) RECOMMENDED: Ana gets the whole line; if Dan was the only one on it, it goes to "Deleted technician" as S4-E5 says. Why: Dan did not finish that work.
- (b) Dan's half still goes to "Deleted technician".
No test is waiting; one test will be added with the answer.
