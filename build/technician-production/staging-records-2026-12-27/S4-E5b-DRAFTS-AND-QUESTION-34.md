**27 Dec 2026: approved and done (C10008165, C10008166, question 34 is on the page). The final wording is in `source-check-2026-12-27d/CHANGE-LIST.json`.**

# S4-E5b: technicians deleted before the release (27 Dec 2026). NOT in TMS, question 34 NOT on Chris's page: waits for the QA lead's yes.

Made on staging v26.52.3-752692a (feature not on it), Staging Heavy Duty - 9919. Every line: Approved, Estimated time 2.00 hours, labor $200, no parts, nobody clocks. Pictures before-/after- in this folder.

| Work order | Line | Technicians | After the delete the work order shows |
|---|---|---|---|
| S2-54998 (run), S2-54999 (spare) | TP-S4-40 Line 1 / Spare Line 1 | Ana first, then Dan (Dan deleted) | "TP-S4-40 Ana" and "Deleted user" |
| S2-55000 (run), S2-55001 (spare) | TP-S4-41 Line 1 / Spare Line 1 | Dan only (deleted) | "Unassigned" |

S2-55002 was used to look at the Complete windows only; not for any test. Do not edit, clock into or complete the other four before the test.

## Why the expected result is not settled (Rules 57, 58)
- PRD v40 S4-E5b: "If nobody clocks a line that is still assigned to a technician deleted before then, that technician keeps their even share, on the "Deleted technician" row."
- Fact (code, both versions): today, deleting a staff member also deletes them from the line's technician list (Version20260729120001, ON DELETE CASCADE; removed by the feature's Version20261225182059). Only the line's own (first) technician field stays. The report reads the list, and that field only when the list is empty. API after the delete: only Ana on S2-54998.
- So, read from the code (not seen on a screen): shared line = Ana 2.00, nothing for the deleted one (differs from S4-E5b); one-technician line = "Deleted technician" 2.00 (agrees with S4-E5b, but the work order shows "Unassigned").
- The same holds for lines already finished before the release whose technician is deleted before the release.

## Question 34 for Chris (draft)
A technician was deleted before the report is released. Who gets a line that nobody clocked?
Example: a 2.00-hour, $200.00 line. (1) It was assigned to Ana and Dan. (2) It was assigned to Dan only. Dan was deleted last month, before the release.
PRD version 40 (S4-E5b) says Dan keeps his even share on the "Deleted technician" row. But today, deleting a technician also takes them off the line's stored list of technicians, so for (1) the app no longer knows Dan's share.
- a) (Recommended) Shared line: Ana gets all 2.00 hours. Dan-only line: "Deleted technician" gets the 2.00 hours. This is how we read the code today, so no build change; S4-E5b would say it applies only when the deleted technician was the only one on the line.
- b) Dan keeps his even share in both cases (1.00 for Ana, 1.00 for "Deleted technician"), as S4-E5b is written. Needs a build change.
- c) Same as after the release: Ana gets all of the shared line, and the Dan-only line goes to Unassigned, as the work order shows. Needs a build change.

## Draft tests (folder "To be Run On Staging", run 90)
Shared start. Preconditions: signed in on staging, after the feature is deployed and switched on, role with 'Page Access → Reports' and 'Work Orders' create and edit; location Staging Heavy Duty - 9919; the work order is already there, do not make it again; the technician was deleted on 27 Dec 2026, before the release; if the test must run again, use the spare.
Steps: open the work order; click Complete on the line; in "Tech stories" type a story, click Next; in "Missing Details" type a VIN/Serial #, click Complete Line; wait 30 seconds; Reports; Technician Production; open the row(s).
- S4-40 "A technician deleted before the release: a line they shared" (S2-54998). a) and c) Ana Estimated Hrs 2.00, Labor Earned $200.00, line not under "Deleted technician"; b) Ana 1.00 / $100.00 and "Deleted technician" 1.00 / $100.00.
- S4-41 "A technician deleted before the release: a line only they had" (S2-55000). a) and b) under "Deleted technician" 2.00 / $200.00, "Not clocked" tag; c) under Unassigned.
Not seen: the end of the Complete windows (stopped at the required VIN/Serial #), and any result in the report.
