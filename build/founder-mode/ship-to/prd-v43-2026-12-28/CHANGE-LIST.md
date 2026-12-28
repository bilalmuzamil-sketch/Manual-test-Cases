# Ship To: PRD v43 (28 Dec 2026) and PRD Review answers 21, 22, 23 against our tests

Sources read 28 Dec 2026: PRD Confluence 1044676610 v43 (full diff v42 to v43 in `../sources/PRD-DIFF-v42-to-v43-2026-12-28.txt`), "Ship To PRD Review" page answers (saved 13:34:38 UTC, `answers-raw.jsonl`), ticket SV-15114 (Board Backlog, Dipesh). Compared with the 525 live tests of run 70 (`tms-live.json` is not committed; `fetch_live.py` makes it again). 521 of the 525 tests are passed.
Status: list A WRITTEN 28 Dec 2026 with the QA lead's yes: 10008370 to 10008393, in order 1 to 24, all in run 70 (549 tests; no result or existing test changed, `../tms-2026-12-28-v43/`). Lists B and C wait for SV-15114 and his yes.

## A. Behaviour the PO confirmed as already built: 24 new tests, can run on today's build
Q21 (closed No Charge or Internal job follows the invoiced rules):
1. A reopened No Charge work order's Ship To can be changed again (read-only while closed) - S5-N3, State by action
2. The same for an Internal work order
3. "Update All" does not list or change a closed work order - S10-R2
4. A closed work order's Ship To tax can be deleted - S9-E1
5. A closed work order has no Change Customer until it is reopened - S8-N2
6. The No Charge Work Order document prints the Ship To (modern layout) - S11-R7
7. The Internal Work Order document prints it (modern)
8. The Internal Work Order document prints it (legacy). Legacy No Charge exists: C10005893
9. A closed work order reopened after its Ship To tax was deleted falls back quietly - S8-R5, Terminology "same rules"
10. Deleting a saved address leaves a closed work order's copy - State by action, S10-R7
Q22 (where the own-address question stays):
11. Work order, add the own address: "Keep This Address" saves it as typed - S3-R18 (C10005585 covers "Use This Customer")
12. Work order, edit the one-off address to the own address: the question shows, "Use This Customer" works - S3-R17
13. Part sale, add the own address: the question shows
14. An invoiced part sale shows today's invoiced message - M1
Q23 (seven points):
15. Saved addresses are listed A to Z by name - S6-R1
16. A new address not saved yet is listed after the saved ones - S6-R1
17. A tax the app filled in changes to the new match when the address changes - S4-R2
18. A tax the app filled in is cleared when nothing matches - S4-R2
19. The "Used before" line names the most recently updated document's tax - S4-R3
20. The "Used before" line leaves out a deleted tax - S4-R3
21. Work order: another user saved the same address first: pop-up, red words in the window, correct and save works - S3-N3
22. Legacy invoice banner prints Address 2 - S11-R5 (modern with Address 2: C10005730)
23. Print Work Order prints Address 2 and no phone - S11-R9
24. A phone-only change writes a Ship To changed entry with the same address on both sides - S12-R1
Already covered: save box hidden (C10005627, C10005628), same address in Edit Customer (C10007918), same Ship To again writes nothing (C10005753).

## B. Needs the developer's change SV-15114: 14 new tests, wait until it is on the test site
1. Edit Customer, add the own address: no question, saved as typed (takes over C10005583 and C10005584)
2. New Customer: no question (takes over C10005884)
3. Edit Customer, edit another saved address to the own address: no question, the default stays
4. Customer page "Ship To" window, add: no question
5. Customer page "Ship To" window, edit: no question, the default stays
6. Edit Asset: no question, the next work order ships to the typed address
7. New Asset: no question
8. Work order, edit a saved address to the own address: no question, the work order keeps its one-off Ship To and tax
9. The same on a part sale
10. Edit Customer, address used by open documents: no own-address question, but the update question (M2) still shows
11. Closed No Charge work order: new message on hover and on click
12. Closed Internal work order: new message
13. Work order closed in another tab: the change is refused with the new message - S5-E2
14. Design of the question window, on a work order (takes over C10005822)

## C. Existing tests
- C10005583, C10005584, C10005884, C10005822 expect the question inside New/Edit Customer. Right for today's build, wrong for v43 once SV-15114 is built. All passed 26 Dec (inside 5 days): leave them now; replace them by B1, B2 and B14 when SV-15114 is on the test site.
- All other tests agree with v43.
