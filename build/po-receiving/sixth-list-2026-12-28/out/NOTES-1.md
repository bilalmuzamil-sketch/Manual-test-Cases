# Notes, group 1: tasks, ordering, POs (drafts only, nothing written anywhere else)

51 updates, 37 new tests, 0 retired. 14 points, 88 statements, each with a verdict in POINTS-1.json.

## Updates (51)
- **Held for SV-14295 (26): only the automation line changes.** PR-S1-10, 70 to 82, 133, 140; PR-A2-05, 06, 10; PR-F5-1-11, 12, 35; PR-F5-6-04; PR-S14-44; PR-D-26; PR-TP-D-06. What each test checks is a sell price deciding Requested or Quoted.
- **Not held, set-up rewritten (17):** PR-S1-11, 17, 83, 84; PR-S2-47, 60; PR-TP-A-02, 05; PR-F5-3-11; PR-INV-098; PR-D-05, 17, 96; PR-S5-22, 23, 45, 46. The sell price only served to set up the part. The part is now Requested or Quoted both with today's rule and with SV-14295, so these tests can run now.
- **Wrong text or set-up (8):** PR-F5-2-09, PR-S4-12, PR-S3-50, PR-F5-4-26, PR-F5-4-27, PR-S12-01, PR-INV-054, PR-TP-A-04.
- **For the writer:** the live PR-S1-133 and PR-TP-D-06 have a block of staging "Before" files in the preconditions. It is not repeated in the drafts (`keep_before_block: true`). Write only their automation line, or keep the block.

## Retire proposals
None.

## Sentences the new answers replace
- PRD v146 S12-R9 shows a dash when "the work order has no PO". Q152: "The dash shows only when nothing is waiting."
- PRD v146 S4-R19 and S5-R24 (Order on a Complete line or work order): R q103 is newer. The live tests already agree with it.
- Q20, Q56 and Q77, and items 9 and 48 of the 27 Dec PRD comment (an emptied PO stays listed with Parts Missing): R q101 replaces them for a PO emptied by "Not A Separate Vendor Invoice". PR-F5-2-10 stays true: there the vendor invoice still exists.
- No other live test in this group was found to contradict the answers.

## Open questions
1. **Hold these five too?** PR-S1-86, PR-S1-136, PR-A2-18, PR-F5-1-13 and PR-D-27 have a part that is Requested only because its description is missing. SV-14295 brings that rule as well, but Ammar's sentence names only the sell price: "hold the tests where a part is Requested or Quoted because of its sell price." I did not change them. I recommend holding them.
2. **SV-14295 and old parts (PO or engineering).** Older parts can store a $0.00 sell price, and SV-14295 counts $0.00 as priced. A part that is Requested today could then become Quoted at release. PR-S1-133 and PR-TP-D-06 expect it to stay as it was. Both are held, so nothing is wrong today.
3. **How the app refuses to split an invoiced, paid or closed work order** is in no source ("can't be split, as today"). PR-F6-1-02 accepts a missing or greyed-out action as well as a refusal, and checks that no new work order is made. The same goes for a future "Phoned in at" (PR-F6-1-22).

## Not possible by hand
- Q134, "Engineering only needs to check that the plan's word 'reassign' doesn't add another move": a check of the plan.
- R q103, "It stops once the work order is invoiced, paid or closed": completing a work order orders its vendor parts and nothing can be added later, so no never-ordered part is left on such a job. The parts S5-R24 allows are covered by PR-S5-14 and PR-S5-27.
- Q139 with a Requested result: units left after a receipt already have a cost and a price, so PR-F6-1-10 covers Quoted only. PR-F6-1-06 covers Requested for a line with nothing received.

## Staging and long set-ups
- **PR-F6-1-31 needs "before" data on staging before the feature is deployed:** a work order with one approved line and two ordered POs from the test's vendor, the older with "PR-F6-1-31 Belt" ($30.00) and the newer with "PR-F6-1-31 Filter" ($20.00), nothing received. It goes in "To be Run On Staging".
- PR-F6-1-24 needs one order recorded 11 days before the test day.
- PR-F6-1-35 and PR-F6-1-36 need two locations that share the same company books and no accounting connection.
- PR-F6-1-23 needs a computer set to another time zone.
- PR-S4-14, PR-S4-17 and PR-F5-1-01 say "phoned in at 09:00". Still true, but the set-up must be done after 09:00 that day.

## What I read
- In full: BRIEF.md; the answers of 28 Dec for my points; the fifth-list worker brief and open questions; the seed notes for questions 132 to 152; the entries for q44, q78, q94, q100, q101 and q103; the 27 Dec PRD comment.
- **Not read top to bottom:** PRD v146 (`sources/CONFLUENCE-943128585-v146-read-2026-12-21.md`). I read the requirement lines my points touch, found by search.
- Jira, read only: SV-14295 (Board Backlog, not built) and SV-14135 (Done).
- Live tests, from the local copy (`cases-all.txt` and its data), not opened again in TMS: searched by word for Requested/Quoted with sell price, Remove Item, Delete PO, split, decline, Receive Later, Phoned in at, Overdue, Parts Waiting, Read-only/Locked, Assign Vendor, New PO, Not A Separate, Complete, Turn off, Destination. Tests named in POINTS-1.json were read.

## Checks run
- Own script: every statement has a verdict, every CHANGE and NEW test has a draft, one result per step, titles at most 80 characters with no semicolon and no duplicates, every update differs from the live copy (for the 26 held ones, only in the automation line).
- `tester_readiness_check.py` on all 88 drafts: 0 hard problems (the first run found 7 on dates and comparisons, all fixed).
- No test was run on the app.
- A helper script of mine in the shared scratch folder was overwritten by another worker, and I may have overwritten one of theirs. Scratch only, no output file is affected.
