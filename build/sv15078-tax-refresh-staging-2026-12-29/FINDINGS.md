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
