# Verifying fixes on tickets we created (30 December 2026, from 04:55 UTC)
Asked by the QA lead: verify tickets in Testing Stage, or where a developer commented "fixed"; never Code Review. API mode, no recording, no technical section.
Recall: "imported/Add Part/ZZ12410" → seed idea from build/sv11413; "deleted technician" → nothing saved; "wake" → playbook QA branch asleep.
List read live 04:55 UTC: 142 of our tickets not closed (reporter = shared account). Testing Stage 0, TESTING QA 1 (SV-12410), "fixed" comments 2 (SV-10548 Chris, SV-15130 Nikola). Waiting in Code Review: SV-15096, SV-15105, SV-15106, SV-15043.

## SV-12410 PASSED → comment 85283, QAcomplete, QA Complete
QA site sv12410 v26.52.5-60c5775 (last-mod 29 Dec 15:57 GMT; it was asleep, woken 04:57), PR #5441. Before = Production v26.52.5-725af6b read the same day: S2-1943, "ZZ12410" stops at 200 of 210.
Data: 210 stocked parts ZZ12410-001..210 (every 7th has 4 tags) at South Dallas Service Center; 215 library-only parts ZZLIBO-001..215 (stocked at Fort Worth); order S12410-19850. All 210 stocked and 210 library rows seen; 201-210 stocked listed; 210 picked, saved, there after reload. Library only 215/215. Typed on after the end, reopened after a pick, few/one/none, page failed on purpose + retry, search changed while loading (0 stray rows), exact number first, New Part Request, New PO, technician login, iPhone 12 Pro preset. No page errors. Annotation check: 2 marks, 2 crops viewed.
## SV-10548 PASSED → comment 85284, QAcomplete, Done (Chris asked to close it; the fix is on Production since September)
Staging v26.52.5-16c3ca9: searches 9898, NEW-98, ZQW-98, SP-NEW-9898, a long description; label "Part description", whole value, only the match marked. Production label also right. Test parts on S2-83862 (Staging) and ZZLONG-1 on S2-1943 (Production). Annotation check: 1 mark, 1 crop viewed.
**Side point, not filed, ask the QA lead:** with a long part description the unit and vehicle vanish from the search row (two stray dots stay) and the label is cut to "Part descripti…"; Staging and Production alike. No Jira ticket found.
## SV-15130 PASSED → comment 85285, QAcomplete; status left at In Progress (its pull request #5336 and story SV-13755 are still in Code Review)
QA site sv13755 v26.52.5-6d91f64 (Staging doesn't have the report). Technician role checked against its template first: Save stayed grey, nothing changed.
Orders S13755-21594..21603 (A to J). Case 1: A, F. Case 2: B, G. Shared: C edited, I not edited. D not edited. H finished then reopened, technician deleted. J control. Report = Completed tab, Today. Delete greyed out with the work-history message (PRD S4-E5).
E and H first showed under Unassigned: my set-up, not a bug. I had created them by API with only `assigned_techs`; the New Line window also sends the line's main technician. Repeated on screen (I, J): right.
Annotation check: 4 marks, 4 crops viewed.
**Side point, not filed, ask the QA lead:** after deleting one of two technicians, the Lines tab still shows "Deleted user" above the remaining one until the line is edited (3 of 3: C, E, I); Edit Line and the report are right. QA site only, not checked on Staging or Production. Same family as SV-15300 (Open).

## Follow-up tickets filed (30 December 2026, after the QA lead's yes; scripts and pictures in follow-ups/)
- **SV-15346** (Nikola Mitrovic, epic SV-12778): "Deleted user" stays on a shared line. Production v26.52.5-725af6b, Trucks Hill 2: S2-2322 lines 1 and 2, S2-2323 line 1 (added on screen, deleted on screen) = 3 of 3; line 3 with only the deleted technician = "Unassigned". Edit Line on Production also still lists "Deleted user" (that part is SV-15130, fixed on its QA site). Source: Technician Production PRD v47 S4-E5a. SV-3883 (2025) had accepted the label; said so in the ticket.
- **SV-15347** (Nikola Milosevic, epic SV-9160, which is Done): a long part description hides unit and vehicle in the search row. Descriptions of 16, 43, 58 and 95 characters on S2-2323. Source: Global Search PRD v17 section 4.
- Technician role on Production compared with its template first: Save stayed grey. Test staff ZZAUTOTEST Stay/Gone/Goner 80174 (example.com addresses); Gone and Goner deleted.
- Annotation check: 5 marks, 5 crops made, 5 crops and both pictures viewed, all clean.
