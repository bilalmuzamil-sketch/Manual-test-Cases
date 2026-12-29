# Technician Production: what we need from the developer

Thread "What we need from the developer" in #fs-tech-production, started 29 Dec 2026 on the QA lead's order ("put everything now and going forward what we need from the developer", tag Nikola Mitrovic, his Slack key, not the connector):
https://shopview.slack.com/archives/C0D0689QH8F/p1798525569920859
Post in it: `chat.postMessage` with channel C0D0689QH8F, thread_ts 1798525569.920859, tag `<@U0BK0MLC198>`. Only Technician Production developer needs; every other Slack message still needs his order.

| # | Asked | What | Waiting tests | State |
|---|---|---|---|---|
| 1 | 29 Dec | Invoiced work order at location TP S4 with a $40.00 labor fee not tied to a line; two lines on TP-S5-53 Rate-A ($300.00) and TP-S5-53 Rate-B ($100.00); technician TP-S5-53 Ana. When it is there: put its number, location and invoice date in the test (it opens on "This month", so from January it needs a date step); ask before the write | https://tms.shopview.com/cases/10008596 | open |
| 2a | 29 Dec | Word when the reopened-lines change is on the test site | 10008397 to 10008401, 10008592, 10008593 | open |
| 2b | 29 Dec | Word when the dash in Billed Labor Rate is on the test site | 10008651 | open |
| 2c | 29 Dec | Word when the SV-15130 fix is on the test site | 10008394, 10008395 | open |
| 3 | 29 Dec | At least a day's notice before the report goes to staging | the 39 tests in "To be Run On Staging" (folder 10000232) | open |

Also asked by the QA lead himself, in the channel and in this thread (29 Dec): Accounting Hub on sv13755. Open. Not needed by a Technician Production test of ours.


29 Dec 2026, later: the 11 tests of rows 1, 2a, 2b and 2c were moved to the folder "On hold - waiting for the developer" (10000267) on the QA lead's order. When an item arrives: ask him, then move its tests back to their story folder (`tms-2026-12-29b/moved.json` holds where each came from).
