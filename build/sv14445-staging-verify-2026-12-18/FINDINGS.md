# SV-14445 — staging verification after merge (18 Dec 2026)
Ticket status when started: Merged to Staging (QA lead: "please test this on staging now"). Settings as before for this ticket: API mode, no recording, no technical section.
Staging build v26.50.3-f5bc1a7 (index last-modified 15:13:50 GMT) = PR #5071 merge commit f5bc1a73 (merged 15:00:21Z).
PR #5071 gained a functional commit after my QA-branch test (branch tested 10:36 UTC): 5969b33a5 12:46Z "Restore cancelled invoice drafts and guard delayed work-order refreshes" → full matrix re-run on staging, plus a recreate-after-Cancel check.
Location US Location (41369a91), customer BT-S10-10 Original 73506, picker target 10 Trucking. Seed: build/sv14445-billto-discount-race-2026-12-18/scripts/seed.mjs. Method (comparison only, test browser): Bill To save held 6 s, discount-warning chunk held 3 s, failure = save answered 500, offline = browser offline.

| Check | Runs (work orders) | Result |
|---|---|---|
| 1 gap: Bill To changed in the gap, Continue while saving | S4-46251, S4-46252 | warning stays open, spinner on Continue; save 200 then ONE invoices/create 201; Bill To 10 Trucking; printed INV-S4-46252: CUSTOMER BT-S10-10 Original 73506, BILL TO 10 Trucking. 2/2 PASS |
| 2 normal speed, no Bill To change | S4-46253 | one invoice 201. PASS |
| 3 Bill To first, then Create Invoice | S4-46272 | invoice 201, Bill To 10 Trucking. PASS. (Run S4-46254 was a script fault: it clicked Create Invoice while it was still greyed out during the held save — correct product behaviour — and then made a second Bill To change; no invoice.) |
| 4 save fails after Continue | S4-46257/58/59 + S4-46276 | "Invoice not created. The Bill To change could not be saved." no invoice, Bill To unchanged. 4/4 PASS |
| 5 save fails before Continue | S4-46260/61/62 + S4-46277 | same message, no invoice, Bill To unchanged. 4/4 PASS |
| 6 Cancel while saving | S4-46255, S4-46256 | no invoice, Bill To change still saved. 2/2 PASS. Then Create Invoice again on S4-46255 → invoice created, Bill To 10 Trucking (new commit). PASS |
| 7 offline when Bill To picked | S4-46263/64/65 + S4-46278 | "…is waiting for a connection." no invoice; back online the save goes through (10 Trucking), no invoice made by itself. 4/4 PASS |
| 8 connection lost right after save | S4-46266/67/68 + S4-46279 | "…connection was lost before the work order could be reloaded." no invoice; Bill To 10 Trucking. 4/4 PASS |
Final state of every work order: ev/final-state.txt. Before (staging 4c1633a, same steps, no invoice no message): exhibit from this morning's pass (build/sv14445-fix-qa-2026-12-18/ev/SV-14445_before-staging.png).
Annotation check: 3 marks (Continue spinner, CUSTOMER, BILL TO), 3 review crops viewed full size; messages shown as measured toast crops from 2800-px-wide runs (no text sliced).

## Posting (18 Dec 2026)
- Pre-post gate: staging marker re-read v26.50.3-f5bc1a7 (15:13:50 GMT) unchanged; ticket re-read (Merged to Staging, no new comments); every figure from final-state.txt / matrix.log; 2 new pictures uploaded as attachments + this morning's before picture reused; voice scan clean; no technical section.
- Comment **84151** posted, read back: verdict first, 3 pictures, 8 rows. Ready-made work order for the steps: S4-46287 (not invoiced).
- Transitions: Merged to Staging → TESTING STAGE (14) → Ready for Production (9). QAcomplete label already present; QA Assignee Bilal already set.
- Learning: from "Merged to Staging" the only route on is TESTING STAGE; race.mjs `pickfirstnormal` mode added (pick Bill To at normal speed, wait for Create Invoice to be enabled).
