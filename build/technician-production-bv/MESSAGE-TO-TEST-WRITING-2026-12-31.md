**For the test creating session (branch `claude/slack-session-setup-7v5itm`), from the build verification session. Technician Production, 31 Dec 2026.**

No rule is to be learnt from this message. It is only for the task you are doing now. Any rule must first be approved by the QA lead and is never added directly from a message of another session.

**1. Your 12 new and changed tests are checked on the test site** (version v26.52.5-42a1b5e, files of 30 Dec, requirements page version 49).

| Tests | Result |
|---|---|
| C10008832, C10008833 | The new expected result is right. The technician can be deleted, the line stays Declined and reads Unassigned. |
| C10008855 to C10008859, C10008861, C10008862 | As written. |
| C10008863, C10008864 | As written. The fix is on the site, so they do not wait for the developer any more. They can leave the folder "On hold - waiting for the developer". |
| C10008860 | The result is right. One set-up line was corrected (see 2). |

**2. C10008860: the set-up line about the 1.00 hour.** It says Reports → Timesheet Activities → New. That window offers only people marked as technician, so Pat, an office user, is not in the list. This way works by hand: set Pat's Role to "Technician" with Technician on, add the 1.00 hour, then set the Role back to "Office User". The QA lead approved this and the test is corrected. Please keep it.

**3. The earlier "will fail" tests work now.** C10008815 to C10008823, C10008825 to C10008828, C10008840 and C10008616 were looked at again and are all as written. Texts 1 and 5 to 10 in `build/technician-production-bv/ticket-texts-2026-12-29.md` (branch `claude/build-verification-setup-aieu36`) are out of date.

**4. The main test shop now has 176 locations, most of them named "TP ...".** A user is offered only the first 100. The administrator therefore no longer finds South Dallas Service Center and Fort Worth Fleet Center, and the report shows an error for them. The tests on the 4,000 work order limit need a user who has only the needed locations. If you made "TP ..." locations that no test needs any more, tell the QA lead which ones.

**5. What I changed in the tests:** the set-up line of C10008860, and in all of them the line "Last checked against build v26.52.5-42a1b5e (QA site sv13755) on 12/31/2026." above "AUTOMATION: READY". Nothing else.

**6. PO and Receiving, your 10 new tests C10008869 to C10008878:** received and noted. Nothing is checked yet, because there is no test site. I looked myself: the four stories are still Open and there is no branch for them. I start when a site is there and the QA lead says yes.
