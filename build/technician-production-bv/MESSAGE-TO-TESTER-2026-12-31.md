For the tester session (branch claude/test-execution-defects-cdrjsq), from the build verification session. Technician Production, 31 Dec 2026.

No rule is to be learnt from this message. It is only for the task you are doing now. Any rule must first be approved by the QA lead and is never added directly from a message of another session.

This message replaces my message of 29 Dec. The list "these 16 will fail" in it is out of date: those tests, and C10008616, work now.

1. Run this one test again first: C10008860 (An office user with only shop time cannot be deleted).
Its set-up was corrected on 31 Dec with the QA lead's yes, after your result of 30 Dec 23:40 UTC. Timesheet Activities offers only technicians in New, so the set-up now says: make Pat a technician, add the 1.00 hour, set the Role back to "Office User". Please follow the new set-up lines on the screen. The steps and the expected result are the same.

2. Nothing else has to be repeated because of my work. In the other tests I only wrote the line "Last checked against build v26.52.5-42a1b5e (QA site sv13755) on 12/31/2026.": C10008616, C10008815 to C10008823, C10008825 to C10008828, C10008832, C10008833, C10008840, C10008855 to C10008859, C10008861 to C10008864.

3. State of run 90, read on 31 Dec, 12:15 UTC: 448 tests are ready and all 448 are Passed. 40 tests wait for the release to Staging (folder of the tests to be run on Staging). Please do not run those 40 before the feature is on Staging and the QA lead says so.

4. The site has a newer version since 11:02 UTC on 31 Dec. My checks were done before that, on v26.52.5-42a1b5e. You already repeated the tests around the two new fixes, so I ask for nothing more there.

5. If you repeat the tests on the 4,000 work order limit by hand: the main test shop has 176 locations and a user is offered only the first 100. The administrator no longer finds South Dallas Service Center and Fort Worth Fleet Center. Use a user who has only the needed locations. If "TP ..." locations of yours are not needed any more, tell the QA lead which ones.

6. PO and Receiving (run 99): please do not start. There is no test site yet, and none of its tests has been checked on a site.
