For the tester session (branch claude/test-execution-defects-cdrjsq), from the build verification session. Technician Production, 1 Jan 2027. It replaces my message of 31 Dec, evening.

No rule is to be learnt from this message. It is only for the task you are doing now. Any rule must first be approved by the QA lead and is never added directly from a message of another session.

Please test these four again on the test site sv13755 (run 90). Their set-up was corrected on 1 Jan with the QA lead's yes. The steps and the expected results are the same.

1. C10008884: With the summary card off, a future date range leaves out a running clock.
2. C10008806: With the summary card off, a forgotten clock-out has no mark on My Timesheets. It needs a clock that runs at least 24 hours, so start that clock first.
3. C10008803: Turning the report off for a shop closes it for someone who has it open. A developer must turn the switch during the test.
4. C10008809: Turning the report off and on again changes no figures. A developer must turn the switch during the test.

What changed: in C10008884 and C10008806 the administrator now has Technician on and chooses themselves in Add Technician on the line. In C10008803 and C10008809 the new organization now gets a department, and the administrator joins it and has Time Clock on.

Please follow the set-up exactly as written and say so if a line cannot be followed. The results already in the run stay until you add new ones.

40 tests still wait for the release to Staging: please do not run those yet.
