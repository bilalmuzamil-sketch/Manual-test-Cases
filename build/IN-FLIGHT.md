# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 4 | 24 Dec 14:19 | Be ready for Staging | everything ready; no setting needed for Ship To (his answer 24 Dec) | wait for his word on the deploy; then STAGING-READY.md |
| 10 | 25 Dec 11:07 | His words: "Once you are done with everything you are doing, prepare yourself for running the same Ship To tests on staging and there will be a separate Testing status … Make sure that if you need to capture any data from Quick Books or staging before the deployment you have that data handy … quickly test all this on staging … Check every hour for the feature … start automatically unattended … stop the automatic check on staging when you start testing" | 11:10 UTC: not on Staging (v26.52.3-236367c); new sign-in saved and alive; 16 before-records re-read, unchanged; hourly check task made (minute 21) | seeds on Staging, smoke run of the scripts there, run plan with order and lanes, separate status page, QuickBooks sign-in from him |
| 23 | 26 Dec 10:42 | Ship To on Staging, all tests of run 70 | 518 of 521 Passed, 2 Failed (SV-15020), 1 asks for his yes (W61: 10005594) | retest SV-15020 when it is Ready for QA; 10005594 after his answer |
| 24 | 26 Dec 16:20 | "sort them after the release and show me the new words then": about 105 Ship To tests with fixed values (Rule 180) | not started on purpose; reminder set for Wed 30 Dec 09:10 his time | after the release of 29 Dec: read-only list, exact old and new words to him, no edit before his yes |
| 25 | 26 Dec 16:30 | "The 4 waiting on a colleague must be first attempted to be unblocked by you by any possible means … Make it the permanent rule and recheck those tests" | all four shown on Staging; 10005698, 10006539, 10005906 posted Passed (122958, 122959, 122957); 10005594 waits for his yes (W61); rule 157 amended | on his yes: case_edit_guard approve, edit, run again, post hand/stg-10005594.json, Slack to Dipesh |
| 26 | 26 Dec 16:53 | "If you unblock yourself on something and … you do not need that to be done by dipesh for which we have already sent the dm, edit that dm and remove that part" | edited 16:54 UTC: points 1 and 2 out, the old address stays until his answer (W61) | told to him |
