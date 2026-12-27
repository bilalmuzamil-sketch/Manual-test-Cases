**REPLACED 27 Dec 2026 by `staging-records-2026-12-27/S4-E5b-DRAFTS-AND-QUESTION-34.md` (records made; expected result waits for question 34).**

# Draft S4-40 (staging, PRD v38 S4-E5b), NOT in TMS. Waits for the staging record: the staging sign-in expired (27 Dec 2026).

Title: A technician deleted before the release keeps their share of an open line
Folder: To be Run On Staging (10000232). Run 90. Refs: SV-13757, S4-E5b

Record to make BEFORE the feature reaches staging (staging is v26.52.3-752692a, feature not in it):
- Location Staging Heavy Duty - 9919; customer "TP-S4-40 Customer"; technicians "TP-S4-40 Ana" and "TP-S4-40 Dan".
- One work order, line "TP-S4-40 Line 1", Estimated time 2.00 hours, labor $200.00, no parts, approved, NOT complete; assigned to Ana first, then Dan; nobody clocks into it.
- Then delete the staff record of TP-S4-40 Dan while the line is open. Do not open, save or complete the line afterwards. Take pictures of the line before and after the delete.

Preconditions: sign in on staging, after the feature is deployed and switched on; the work order {number} is already there, do not make it again; its technician Dan was deleted before the release.
Steps: open the work order; mark Line 1 Complete; wait 30 seconds; Reports; Technician Production; chevron on TP-S4-40 Ana; chevron on "Deleted technician".
Expected: Ana has Line 1 with Estimated Hrs 1.00 and Labor Earned $100.00 and the "Not clocked" tag; "Deleted technician" lists Line 1 with 1.00 and $100.00.
Can be run once: completing the line uses the record up.
