# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 10 | 25 Dec 11:07 | His words: "Once you are done with everything you are doing, prepare yourself for running the same Ship To tests on staging and there will be a separate Testing status … Make sure that if you need to capture any data from Quick Books or staging before the deployment you have that data handy … quickly test all this on staging … Check every hour for the feature … start automatically unattended … stop the automatic check on staging when you start testing" | 11:10 UTC: not on Staging (v26.52.3-236367c); new sign-in saved and alive; 16 before-records re-read, unchanged; hourly check task made (minute 21) | seeds on Staging, smoke run of the scripts there, run plan with order and lanes, separate status page, QuickBooks sign-in from him |
| 21 | 26 Dec 11:52 | Run the 18 new tests of "Stefan's check list" | running on Staging (st-g93a..d), three US ones repeat after a fix of mine | results posted, told to him |
| 22 | 26 Dec 11:52 | The "New Line" sentence in 86 tests, then their results | texts changed and read back; repeat runs queued (stg/nl_again.sh) | posted, told to him |
| 23 | 26 Dec 10:42 | Ship To on Staging, all tests of run 70 | main lanes running, 153 posted | all posted, end report |
| 24 | 26 Dec 13:10 | His words: "if you have completely checked the check list of Stefan from that jora link post the resukts in the repky there too with the annotated screenshots amd if anybtest/check has failed fike a defect and me tion in that reply the kink of that defect" | left: 9 tests of the list, portal, QuickBooks release-day | when the list is complete: reply to comment 84906 on SV-13430 through his Jira key, pictures inline, SV-15020 named |
