# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 2 | 24 Dec 14:17 | Chris answered questions 53-59 (PRD v41) | all seven applied: 10005833 Failed (SV-14859), 10007811 Failed (SV-14862), 10007910/10007911 run with the new words, waiting for his yes (W33) | tell him; after his yes `edit_v41.py --apply 10007910 10007911`, post |
| 4 | 24 Dec 14:19 | Be ready for Staging; a setting has to be off there before the deploy | ready list ship-to/STAGING-READY.md; asked W31 (which setting), W32 (sign-ins) | wait for his word; then re-read the before records |
| 6 | 24 Dec 14:24 | Second run of 10007910, 10007911, 10007811 (lanes v41b) | running since 14:43 UTC | read the result; 10007811 must fail at step 22 (SV-14862) |
