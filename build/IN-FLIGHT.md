# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 10 | 25 Dec 11:07 | His words: "Once you are done with everything you are doing, prepare yourself for running the same Ship To tests on staging and there will be a separate Testing status … Make sure that if you need to capture any data from Quick Books or staging before the deployment you have that data handy … quickly test all this on staging … Check every hour for the feature … start automatically unattended … stop the automatic check on staging when you start testing" | 11:10 UTC: not on Staging (v26.52.3-236367c); new sign-in saved and alive; 16 before-records re-read, unchanged; hourly check task made (minute 21) | seeds on Staging, smoke run of the scripts there, run plan with order and lanes, separate status page, QuickBooks sign-in from him |
| 17 | 25 Dec 14:07 | His words: "I want all the test cases to be reverted into the state where you ended up testing and passing the last remaining test case." | DONE 14:16: 486 tests put back to 10:53:35 UTC, 506 read again and equal, run results unchanged | tests run as they are on Staging; wording corrected there only where needed |
| 18 | 25 Dec ~14:25 | His words: "Also, remove the rules which you had created following my these prompts: …" (the new-tester words rule, the every-Passed rule, the planned-run addition) "ALso make a rule that you never edit any test case without my approval." | DONE: Rules 174 and 175 removed with tools and guards; Rule 176 + case_edit_guard.py | tell him what was removed and which older automatic edits now stop |
