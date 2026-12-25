# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 6 | 25 Dec 09:01 | 336 Passed Ship To tests re-run on test-site version v26.52.3-b97a067 | STOPPED 11:57 on his word: 244 fine, 9 slow-site or script misses (none a product fault), 83 not reached | the Staging run covers the rest |
| 8 | 25 Dec 09:36 | His words: "Once yoi are done with these 4 tickets. See if any test. Ases still require to be fixed" | checked; four kinds of corrections found, his yes asked (W38) | check every Ship To test for wording that still needs correcting (Rules 114/137/153/171), list to him, ask |
| 9 | 25 Dec 10:35 | Four corrections approved | 81 of 82 tests written, C10005833 Passed | all 82 written; proof in the Staging run (row 13); "Last checked" lines are set by the Staging run too |
| 10 | 25 Dec 11:07 | His words: "Once you are done with everything you are doing, prepare yourself for running the same Ship To tests on staging and there will be a separate Testing status … Make sure that if you need to capture any data from Quick Books or staging before the deployment you have that data handy … quickly test all this on staging … Check every hour for the feature … start automatically unattended … stop the automatic check on staging when you start testing" | 11:10 UTC: not on Staging (v26.52.3-236367c); new sign-in saved and alive; 16 before-records re-read, unchanged; hourly check task made (minute 21) | seeds on Staging, smoke run of the scripts there, run plan with order and lanes, separate status page, QuickBooks sign-in from him |
| 13 | 25 Dec 13:05 | His words: "1. Yes and make it a rule for future … a report too everytime … This time … do not run them on QA branch … we will do that part on staging" · "2. Yes, do explain him that how he did on QA branch for us …" | words written into 481 tests (run 70 results unchanged), Rule 175, report sent, draft for Dipesh saved (W43) | Staging run proves the words → `corrected_case_gate.py record`, then `new_tester_report.py` again and send the new report |
