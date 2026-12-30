# Chris Ward's answers of 30 Dec 2026 (notes word for word)

## Question 47, "Sales by Technician questions" (https://claude.ai/artifact/CYi119LPg4ya4TnqHRkfci), 14:37 UTC, choice b
May a technician be deleted whose only line on a finished work order was declined?

> Ben can be deleted. A declined line is not finished work, even on a Complete, Invoiced or Paid work order, and nobody worked on it. If Ben has any clock record on the declined line, Delete stays greyed out, as today. After the delete, the declined line reads Unassigned, which is right. The PRD now says this in S4-E5 and S4-E5a (version 48). You can run the two waiting tests. One more check needs a build change that is not on the QA site yet: on a Complete work order, delete Ben, then approve the declined line and complete it with nobody clocked. Its hours and dollars must go to Unassigned, not to "Deleted technician".

| Point in the note | Tests |
|---|---|
| Ben can be deleted; the declined line reads Unassigned (Complete, Invoiced, Paid) | 10008832 and 10008833 REWRITTEN, NEW S4-82 = 10008855 (Paid) |
| Any clock record on the declined line keeps Delete greyed out | NEW S4-85 = 10008858 (clocked out), S4-86 = 10008859 (still running) |
| Approved after the delete and completed with nobody clocked: Unassigned | NEW S4-83 = 10008856; shared line (S4-E5a, S4-R2) S4-84 = 10008857 |

## Question 15, "Technician Production PRD Review" (https://claude.ai/artifact/TknEYSoJJ6o5N7LdQKwFVd), 15:17 UTC, choice A

> Keep today's rule: any clock record blocks the delete, shop time included, for all staff and not only technicians. No build change, the new version already does this. S4-E5 says so in PRD version 49.

Tests: NEW S4-87 = 10008860 (office user, shop time only), S4-88 = 10008861 (technician, shop time still running). A finished clock record on a line: 10008834, 10008835, 10008840 already.

## Question T17, same page, 15:17 UTC, choice A

> Done in PRD version 49, with your sentence. One thing we saw in the code: a custom range fully in the future still lists an open clock, and for a clock open less than 24 hours the total can come out negative. We are asking Nikola to leave it out, so the page matches the PRD.

Tests: NEW S11-41 = 10008862 (Yesterday, open more than 24 hours), S11-42 = 10008863 (future range, running clock), S11-43 = 10008864 (future range, open more than 24 hours). Under 24 hours and Yesterday: 10008625, 10008848 already.

## Two older notes, kept here word for word (no effect on any test)
- PRD Review T11, 25 Dec 2026, A: Done: "always" is gone. While there, we made other sentences that repeat a rule match that rule (PRD version 37). Wording only: none of your answers or expected results change.
- Question 31 (first answer), 26 Dec 2026, a: Yes. The switch is on for "Test-SV-13755 Org B" on the QA site now, so you can run the test. Digital Inspections stays on there, and nothing else in that shop or the main QA shop changed. Refresh the page or sign in again to see the report. This is for the QA site only; release day is question 27.

Requirements version 48 (S4-E5, S4-E5a) and 49 (S4-E5, S11-E1, S11-E1b); technical plan version 16 says the same. In TMS since 30 Dec 2026 (`../tms-2026-12-30/`).
