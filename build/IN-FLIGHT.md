# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 23 | 26 Dec 10:42 | Ship To on Staging, all tests of run 70 | 520 of 521 Passed; 10005730 (product fixed) needs one clean run; Staging sign-in ended 28 Dec 06:40 UTC (W81) | when the new sign-in is saved: `bash build/ship-to/stg/repeat-1228/rest28.sh`, post run70/hand/stg-10005730.json with the new pictures, prefix sweep, snapshot compare, failed_have_tickets.py 70, status page, delete trig_01MCN87AceRn4uh6SCwyT9pZ, tell him |
| 24 | 26 Dec 16:20 | "sort them after the release and show me the new words then": about 105 Ship To tests with fixed values (Rule 180) | not started on purpose; reminder set for Wed 30 Dec 09:10 his time | after the release of 29 Dec: read-only list, exact old and new words to him, no edit before his yes |
| 32 | 26 Dec 22:11 | Technician Production, run 90 on sv13755 (his answers 27 Dec: 1A Evidence Run; 2 "Yes and tag Chris ward and DM the defects to him with my slack key. You will create a thread name it accordingly and inside that thread keep on posting the links of the defects"; 3A keep assigned to Mudassir, I run them) | 335 of 352 Passed 28 Dec 00:10 UTC; the QA site is done except 10006205 (Nikola); 16 wait for Staging | build/technician-production-run/RESUME.md |
| 35 | 28 Dec 03:09 | "Give me the testing status for Ship to … ready to ship tomorrow" + "Tell me if Ship To is ready for tomorrow's release" | answered: yes, ready (06:26 and 06:57 UTC); repeat run finished except the list in rest28.sh | tell him when rest28.sh is done; at once if it shows a real problem |
| 36 | 28 Dec 07:26 | "Give me the final testing status for Ship To once done" | last checks running (rest28.sh, rest28b.sh) | when REST28B DONE is in /tmp/claude-0/shipto.status: judge, then the final status as a table to him |
