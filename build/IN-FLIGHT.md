# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 10 | 25 Dec 11:07 | His words: "Once you are done with everything you are doing, prepare yourself for running the same Ship To tests on staging and there will be a separate Testing status … Make sure that if you need to capture any data from Quick Books or staging before the deployment you have that data handy … quickly test all this on staging … Check every hour for the feature … start automatically unattended … stop the automatic check on staging when you start testing" | 11:10 UTC: not on Staging (v26.52.3-236367c); new sign-in saved and alive; 16 before-records re-read, unchanged; hourly check task made (minute 21) | seeds on Staging, smoke run of the scripts there, run plan with order and lanes, separate status page, QuickBooks sign-in from him |
| 20 | 26 Dec 10:36 | Save the Ship To state, then tests of another feature on its QA branch | Ship To turned out to be on Staging: Staging run started 10:42 UTC. No other feature has a QA site (TMS runs 99, 90, 89 not built; only a draft code change for Technician Production) | tell him; ask which feature after Ship To |
