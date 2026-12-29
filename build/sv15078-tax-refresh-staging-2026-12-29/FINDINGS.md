# SV-15078 - faster "can this tax be deleted" refresh, Staging, 29 Dec 2026: PASSED
Recall: "tax deletable Ship To" -> used taxes CRUD, one-off Ship To, invoice/reverse recipes and the Open API key recipe.
Comment 85132 (2 pictures, 29 s silent recording). Status Ready for Production (no QA Complete transition offered). QA assignee stays Mudassir. The QA lead confirmed testing although Mudassir is the assignee; API mode, recording yes, no voice-over, no technical section.
- Build v26.52.4-487fd3d = exactly the merge commit of PR 5404 (read at start and before posting).
- Times: times.txt (343-344 taxes, 138 timed saves, slowest 2.40 s). The first `wotax` row (06:38Z) is INVALID: my body lacked `tax`, nothing was changed; the 06:43Z row is the valid one.
- Before on Staging: 32.7 s with 301 taxes (28 Dec, v26.52.3-11911a6) and 51.6 s with 578 - measured by the QA lead's other session, committed on branch claude/test-execution-defects-cdrjsq (slow-tax-save-1228), including the picture used. About nine tests ran beside it, so I also measured nine people saving at once: 1.8 s at most.
- Vendor save 1.7-1.9 s also with an unchanged tax = the save sends the vendor to QuickBooks, not the tax refresh (ChangeVendorCommandHandler refreshes only on a changed tax). Production, old code, 62 taxes: vendor same tax 0.17 s, other tax 1.05 s; customer 1.0 s.
- Production has no Ship To yet (404), so it can't be the "before" for Ship To.
- Delete rules: flags.txt. Two BAD rows, both explained: 08 = my wrong request body (right body passes, m3.py); "all six back at once" = simultaneous saves, see next.
- Simultaneous saves (race.txt): when several people let go of the same tax at the same moment, the trash icon can stay locked until the next save. New code 7/7 (2 people) and 6/6 (6 people); old code on sv13755 8/8 and 4/8. Not caused by this change, heals at the next save, delete itself checks live. Already noted in comment 85086.
- Default tax moved in my second Staging test company (Shop B) so the shared one was never changed; put back.
- Not seen: Datadog alert (no access), number of queries (no screen; Sentry holds no staging traces).
- Restored: Spare Location tax HST, Shop B default Zero Tax. Left: ZZAUTOTEST SV-15078 customers, ZZ78 QA Tax 01-11, S2-76484.
Annotation check: 6 marks, 6 review crops viewed, all clean. Recording 42.4 s -> 29.0 s, 13.5 s idle removed, decoded, frame sheet viewed.

## Repeat with 605-611 taxes, Staging, 29 Dec 2026 07:11-07:16 UTC (same build v26.52.4-487fd3d)
- QA lead asked for the higher number and said to KEEP the taxes: 262 added ("ZZ78 QA Fill 000-261", 343 -> 605). Dipesh asked about the Datadog alert: comment 85133.
- All saves 200/201; slowest 3.03 s (one work order tax change at 07:11:52, median 0.44). Medians: Ship To 0.44, customer tax 0.93, customer name 1.24, new work order 0.81, delete 0.40, invoice 1.34, reverse 1.02, location 0.40, vendor 1.81; six people at once 0.84 (max 2.43); nine people at once through the public API 0.87 (max 1.43).
- The "wrong: 05" rows in flags.txt: my vendor still holds tax 05 because the vendor run stopped at its time limit; "in use" is right (public API confirms).
- DONE after fresh cookies (611 taxes, 07:17-07:26 UTC): on screen Ship To 0.71-1.99 s (6), Edit Customer 1.11-1.88 s (6); nine at once by the normal app 1.82 s, max 2.82. Posted as comment 85136; status stays Ready for Production (the QA lead asked not to keep it there if not fixed; it is fixed).
- BAD rows after 07:18 in flags.txt are my own data, checked: 02 = the main work order still shipped to Yard Y; 03 = S2-76510 left complete by an interrupted run (released, then ok); 08 = the old wrong request body in m1.py. Clean rows: 07:19-07:26.
- Dipesh, comment 85137: the 30-second Datadog alert has not fired on Staging from the deploy (06:05 UTC) until 07:23 UTC, which covers the 343- and 611-tax runs; his slowest: Ship To 2.6 s, customer save 1.9 s. The ticket's last "How to verify" point is met.
