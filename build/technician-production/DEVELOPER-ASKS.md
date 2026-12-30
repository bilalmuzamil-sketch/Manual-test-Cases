# Technician Production: what we need from the developer

Thread "What we need from the developer" in #fs-tech-production, started 29 Dec 2026 on the QA lead's order ("put everything now and going forward what we need from the developer", tag Nikola Mitrovic, his Slack key, not the connector):
https://shopview.slack.com/archives/C0D0689QH8F/p1798525569920859
Post in it: `chat.postMessage` with channel C0D0689QH8F, thread_ts 1798525569.920859, tag `<@U0BK0MLC198>`. Only Technician Production developer needs; every other Slack message still needs his order.

| # | Asked | What | Waiting tests | State |
|---|---|---|---|---|
| 1 | 29 Dec | Invoiced work order at location TP S4 with a $40.00 labor fee not tied to a line; two lines on TP-S5-53 Rate-A ($300.00) and TP-S5-53 Rate-B ($100.00); technician TP-S5-53 Ana. When it is there: put its number, location and invoice date in the test (it opens on "This month", so from January it needs a date step); ask before the write | https://tms.shopview.com/cases/10008596 | **withdrawn 29 Dec**: we made it ourselves (work order S13755-20874, TP S4); Nikola told in the thread |
| 2a | 29 Dec | Word when the reopened-lines change is on the test site | 10008397 to 10008401, 10008592, 10008593 | **arrived 29 Dec 14:47 UTC, but the rule was withdrawn at 14:57 UTC (PRD v45): paused** |
| 2b | 29 Dec | Word when the dash in Billed Labor Rate is on the test site | 10008651 | **on the site 29 Dec 14:47 UTC** |
| 2c | 29 Dec | Word when the SV-15130 fix is on the test site | 10008394, 10008395 | **on the site 29 Dec 14:47 UTC (v26.52.5-1bc8dfc)** |
| 3 | 29 Dec | At least a day's notice before the report goes to staging | the 35 tests in "To be Run On Staging" (folder 10000232) | open |

Also asked by the QA lead himself, in the channel and in this thread (29 Dec): Accounting Hub on sv13755. On for Iron Ridge since 29 Dec 14:47 UTC. Not needed by a Technician Production test of ours.


29 Dec 2026, later: the 11 tests of rows 1, 2a, 2b and 2c were moved to the folder "On hold - waiting for the developer" (10000267) on the QA lead's order. When an item arrives: ask him, then move its tests back to their story folder (`tms-2026-12-29b/moved.json` holds where each came from).

29 Dec 2026, 08:40 UTC: 10008596 left "On hold" for Story 5; 10 tests stay there (rows 2a, 2b, 2c).

29 Dec 2026, 10:51 UTC: on the QA lead's order this thread, Chris's messages and Ship To's SV-15114 are no longer checked. He tells us when there is news.

## 29 Dec 2026, 15:49 UTC, sent to Nikola in the thread (ts 1798559331.767209)
1. Who turns the two switches on and off for a new organization on sv13755 (11 switch tests, 1 delete test and 3 changed tests need one).
2. Staging: both switches off for the first hour after the release, then on for the shop with Staging Heavy Duty - 9919.
3. A post when each of the three is on the test site: switches, 4,000 limit, delete block (44 tests wait).

**Nikola, 29 Dec 2026, 15:55 UTC (ts 1798559716.889289), word for word:** "Switches on QA: I'll do it. Send me the new organization's name and which switch you need on or off, and I'll flip it. / Staging: yes, both switches stay off for the first hour, then I turn both on for the shop with Staging Heavy Duty - 9919. / I'll post here when each of the three is on sv13755. The switches and the delete block should be there tomorrow, the 4,000 limit right after."
Checked 29 Dec, 16:13 UTC: sv13755 still shows v26.52.5-1bc8dfc; the switches (d729e44e657) and the delete block (87d5c865a4d) are on the branch only.

Checked 29 Dec, 18:15 UTC: no new post from Nikola. The branch commit 472a6b008d0 (17:00 UTC) is being deployed to sv13755: the app part finished 18:11:49 UTC, the server part was still running. It holds all three awaited changes: switches (d729e44e657), delete block (87d5c865a4d, with the Schedule shift of version 46) and the 4,000 limit (e6741b124e5). The site now shows v26.52.5-15cfb97, which is develop's commit: staging shows the same version but does NOT have the report (its files don't name it). So the version text alone does not prove what is on a site.

Checked 29 Dec, 20:15 UTC: deployment of 472a6b008d0 finished 18:17:09 UTC (success); sv13755 shows v26.52.5-472a6b0. Switches, delete block and 4,000 limit are on the test site. Nikola has not posted. In the thread the QA lead's side already asked him (18:14 UTC) to turn on the My Timesheets card for Iron Ridge. The build verification session reports (ef6cce78d) the card is on and all 47 on-hold tests walked: 25 as written, 16 where the site differs from the requirements (its ticket texts 5 to 10; every quote checked against the PRD wording it names, expected results stay), 6 need a developer to turn a switch during the test (10008802, 10008803, 10008805, 10008808, 10008809, 10008810). STILL WAITED FOR: the staging date only.

Read 30 Dec, 08:20 UTC: Nikola posted 29 Dec 21:54 UTC (ts 1798581242.086859) that all three changes are on sv13755 (v26.52.5-472a6b0), the card switch is on for Iron Ridge (sign out and in again if the card is missing). The test-running session asked in the thread 30 Dec 03:46 UTC (ts 1798602393.069579) for the report on for TP-S0-2, -3, -8 Organization and the card on for TP-S0-4, -9 Organization. Still open: that request and the staging date.

30 Dec 2026, 16:05 UTC: (1) declined-line release (commit 69ce1aedef1) is on sv13755 since 15:59 UTC. (2) OPEN: open clock left out of a range in the future (commit 4c821f5fce7) is on the branch, not on the site; 10008863 and 10008864 wait in "On hold - waiting for the developer". (3) OPEN: SV-15358 switch off and on for TP-S0-8. (4) OPEN: staging date.
