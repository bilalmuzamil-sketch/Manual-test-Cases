# Notes, group 1 (R98, R99, R101, R102, R103, R106, R112, R117, t13, Q156)

12 live tests changed, 28 new (PR-F8-1-01 to 28), 1 undelivered draft rewritten (PR-F6-1-31), 0 retired. R numbers are the card numbers on "Fast POs PRD Review"; refs use the page's own q numbers (R98 = Q116 ... R117 = Q135), as the live tests do.

## Retire proposals
None. Every live test found is still true or can be corrected.

## Moves for the coordinator
- PR-S15-S17 (10007431) and PR-S15-S18 (10007789): folder_path changed from "To be Run On Staging" to "Obtain and share the PO reference", because the second PO is now made in the new build. PR-F6-1-31 is drafted for the same folder. If the live ones cannot be moved, only folder_path differs.
- PR-F8-1-10 is the only one in "To be Run On Staging".

## Staging "before" needs
- PR-F8-1-10: engineering prepares one open work order with two POs on staging before the feature is deployed there (Q156). Then note both PO numbers, vendor, lines and quantities, and take the "before" pictures. PR-S15-S17, PR-S15-S18 and PR-F6-1-31 no longer need any.

## Contradictions with older statements (the answers hold)
- R98 and S1-R29. S1-R29 lists on Auth To Order only a part that comes off its PO "after its work order or part sale is invoiced, paid or closed". R98: "once the job was Complete or later". PR-S14-06 also had a never-ordered part there; changed.
- R112 is a stated exception to question 15 (the saved quantity is the one to order). Tests on Tasks stay as they are.
- R101 widens S15-R22 from jobs with several POs at release to all jobs.
- R106 adds Order to S1-R52, which names only leaving Tasks, switching tabs and Receive.

## Open question
1. PO and Receiving: which PO gets another job's part on a reserved PO placed by phone that already holds a job's part?
   - R99: "The part shows as Ordered on S2-1060's own PO, because the vendor already has the order."
   - R101: "A part entered on a reserved PO already placed by phone goes on that PO (question 39, S3-R17)."
   - Example: reserved PO I2-1050, placed by phone, holds a radiator for job S2-1057 and shows Parts Missing. Staff add a hose for job S2-1060. R99 sends it to S2-1060's own PO; R101 keeps it on I2-1050.
   - Recommendation: R99 decides once the PO holds a job's part, because it is then that job's PO; R101 decides while it is still empty. It keeps one job per PO.
   - No test is held. The R99 tests use a phoned PO that has the first job's own number, where only R99 applies.

## Assumptions to know
- PR-F8-1-03 uses a part sale. A work order can hardly be invoiced with a never-ordered part by hand: with Require Receiving Parts Before Completion off, completing orders every open part (PR-INV-100, PR-S1-15); with it on, completion is blocked. It assumes that completing a part sale does not order its open parts: S8-R17 says part sales "otherwise keep today's flow", and no source says completing orders them. If it does, only the setup of this test must change.
- PR-F8-1-12 needs two lines with the same part number on one stock PO (wrong and right core). R102 implies it; no source says it in words.
- PR-F8-1-14: the hose is credited and deleted before the invoice, because parts cannot be deleted from an invoiced job.
- PR-S2-09 and PR-S2-61 now save the quantity before "Order", so they keep testing the network error and the teammate's change, not the new question.
- PR-F6-4-25 and PR-F6-4-27: only the button checks were added.

## Not possible by hand
Nothing in these points.

## US and Canada
None of these points sends anything to QuickBooks, so the country cannot matter.

## What I read
- BRIEF.md, AMMAR-ANSWERS-2117.md (all), seeds q153 to q156, fifth-list WORKER-BRIEF.md, Rules 134 to 137, Rule 117 amendments 14 to 17 (RULES-61-96.md lines 2947 to 3040).
- PRD v146: S1-R1 to R50 (lines 190 to 215), and by id S1-R51, R52, S2-R4, R10, R11, R14, R18, R28, R29, R31, S3-R2, R5, R11, R14, R17, R25, S4-R3, R5, R13, R14, R15, R19, S5-R1 to R6, R12, R14, R16, R20 to R25, N1, N5, S6-R3, R4, R15, R37, S7-R18, S8-R4, R16, R17, S13-R44, R59, R60, R65, S15-R15, R22, R28, and the message table rows for S3-R14 and S14-R1.
- AMMAR-ANSWERS-127-152.md, AMMAR-PRD-REVIEW-NEWER.md, -q104-q113.md, -t9-t11.md, the PRD comment of 27 Dec (all), and contexts of q100, q103 and q114 to q136.
- Searches over the 1,714 live tests: by requirement id (S1-R25, R29, R43, R52, S2-R18, S5-R24), by words ("Unsaved", "Fulfilled", "Parts Missing", "Undo Placement", "details later", "vendor order", "two POs", "Phoned in at", "Order Qty", "split", invoiced or paid or closed with "Auth To Order", part sale with not ordered), and by script for every test that edits a cell and then clicks "Order" without saving. Every hit that could change was read in full.
- Proof script: every statement is verbatim and has a verdict, every CHANGE and NEW has a draft, steps and results pair one to one, titles at most 80 characters with no semicolon and no duplicate, every update differs from live.
