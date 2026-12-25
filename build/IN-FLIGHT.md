# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 6 | 25 Dec 09:01 | 336 Passed Ship To tests re-run on test-site version v26.52.3-b97a067 | STOPPED 11:57 on his word: 244 fine, 9 slow-site or script misses (none a product fault), 83 not reached | the Staging run covers the rest |
| 8 | 25 Dec 09:36 | His words: "Once yoi are done with these 4 tickets. See if any test. Ases still require to be fixed" | checked; four kinds of corrections found, his yes asked (W38) | check every Ship To test for wording that still needs correcting (Rules 114/137/153/171), list to him, ask |
| 9 | 25 Dec 10:35 | Four corrections approved | 81 of 82 tests written, C10005833 Passed | 10005734 (and proof of 10005829, 10005867) in the Staging run; "Last checked" lines are set by the Staging run too |
| 10 | 25 Dec 11:07 | His words: "Once you are done with everything you are doing, prepare yourself for running the same Ship To tests on staging and there will be a separate Testing status … Make sure that if you need to capture any data from Quick Books or staging before the deployment you have that data handy … quickly test all this on staging … Check every hour for the feature … start automatically unattended … stop the automatic check on staging when you start testing" | 11:10 UTC: not on Staging (v26.52.3-236367c); new sign-in saved and alive; 16 before-records re-read, unchanged; hourly check task made (minute 21) | seeds on Staging, smoke run of the scripts there, run plan with order and lanes, separate status page, QuickBooks sign-in from him |
| 11 | 25 Dec 11:45 | His yes (A) to the 33 tests + a newcomer must be able to run them | 10 written after passing; QuickBooks sign-in works | the other 23 are run from the new words in the Staging run, then written |
| 12 | 25 Dec 11:55 | Rule 174 (a new tester can run every test I mark Passed); 12:00 his better idea: prove it in the Staging run, not now | rule and guard saved; all test texts read by newcomers (`ship-to/newcomer/`) | wording list sent 25 Dec 12:20 (W41); after his yes: `proposed_cases.py edits-1225/proposed-c.json`, literal Staging run, `apply_passed.py main --script edit_1225c.py --apply` |
