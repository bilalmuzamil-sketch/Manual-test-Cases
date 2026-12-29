# Technician Production: PRD v45 (Chris Ward, 29 Dec 2026 15:02 UTC) and Nikola's messages, what they change

Read-only analysis, NOTHING WRITTEN TO TMS. Waits for the QA lead's yes (named set or full pass, Rule 122).

Sources: PRD 1042710552 v45 (diff beside this file); #fs-tech-production 18:47 (thread), 18:50, 18:54 and 18:57 +04 on 29 Dec (Nikola, Chris, Nikola: "all three are final", "three new sets of test cases", "only pause the 7 reopened-line tests with deleted technicians", "I'll post here when each is on the QA site"). Tickets SV-13754, SV-13757, SV-13762, SV-14146 changed 15:03 UTC. Tech plan still v11 (not yet updated).
Site sv13755 on 29 Dec 15:1x UTC: v26.52.5-1bc8dfc = the commit Nikola names in SV-15130.

## Ready now on sv13755
10008651 (dash in Billed Labor Rate), 10008394 and 10008395 (SV-15130; take the EXPECT FAIL marker and note off). All three still hold under v45 (S4-E5a: a technician without finished or clocked work can still be deleted).

## Paused, and to be removed: S4-E5c and S4-E6 are gone from the PRD
10008397, 10008398, 10008399, 10008400, 10008401, 10008592, 10008593 (never run). Also 10008402 (skipped, retired earlier) and 10008153 (passed: "saving a finished line again keeps a deleted technician's share"; v45 S4-E5b gives the line to the others).

## Setup deletes a technician AFTER the finished work: impossible once the block is on the site
Never run: 10008589, 10008603, 10008612 -> run before the block arrives, or their records must exist by then.
Passed: 10006211, 10006212, 10006269, 10006270, 10006271, 10006283, 10008405, 10006345, 10006363, 10006379, 10006458 -> results stay; the setup must name records of technicians deleted before the block.

## "Every shop has it, no setting": contradicted by Story 0
10006205, 10008407 (never run) -> replace with "off at release". 10006198 (passed; makes a second shop) needs the switch on there. 10008152 (skipped) and the removed 10008151 describe the switched-off state again.

## Staging (35 tests)
Both switches are off at release: they need "both switches are on for the staging shop" (developer turns them on). 10008158, 10008164: the range must stay within 4,000 work orders. 10008652, 10008665, 10008666: reference S4-E5c goes, the check stays ("No other report changes" and NO-OTHER). 10006378 (CSV over 50,000 rows): check that its data is within 4,000 work orders, because the new message wins over the row limit.

## New tests needed (about 25)
1. Switches (S0-R1 to R5): report off (menu, order of the others, link, data and exports refused); card off (no card, no forgotten mark, Totals only loaded rows); each alone; both on; off again changes no data; no setting for the shop.
2. 4,000 work orders (S9-N4, S9 error state, export toast): over, exactly at the limit, message + Retry + no empty state, other dates load, counted before the filters, every technician deselected, all four exports, wins over "Empty export" and the row limits, per tab, My Timesheets without a limit.
3. Delete blocked (S4-E5): Complete line, Invoiced and Paid work order, clock record, running clock; tooltip; Deactivate beside it; window opened before the line was finished (toast); taken off or reopened -> can be deleted; also with both switches off.

## To ask the developer (thread), when the QA lead says yes
A shop on sv13755 with a switch off, both switches on for the staging shop after deployment, and a location with more than 4,000 work orders.
