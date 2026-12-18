# SV-14155 — Scope or remove the Customer lookups listed in the tenant ratchet baselines (staging regression)

Task, Product Area Platform Features, parent SV-11135. Mode: API (set-up by API, every flow driven on screen). No recording, no technical section (QA lead).
Source checklist: Stefan Mitrovic comments 83947 (PR1 #5003, af77e09bfe) and 83970 (PR2 #5051, 2d8c697747). PR3 #5072 (contact lookup) still OPEN — not in this test.
Staging app v26.50.3-4c1633a (index last-modified 09:08:19 GMT, etag a2099cfb…), both merge commits are ancestors of 4c1633a and not of production 108db2b.
Location: Staging Heavy Duty - 9919 (QuickBooks: STAGING Canada sandbox, 9341456794918254). Date 18 Dec 2026.

## Test data (all ZZAUTOTEST, left in place)
- Customer **1-Parth-customer** (9a4cea63…, account f6caa16b…): WOs S2-46072…46079, S2-46080 (rolled back), S2-46081, S2-46090 (deposit).
- IBS customer **Mud V10-04 C7** (59dc858d…, account e6906033…): IBS number set to ZZ14155 for the test, then cleared (was "" → now null). Invoices S2-46093…46098; credit CM-4861 $10; batches 5b37f5bf (paid $153.16) and ac5c10a7 ($83.99 + credit).
- Production: customer @QA11885, Truck Hill 1, invoice S1-2055, credit CM-4419 $20.
- Second organization for the cross-company check: "ZZAUTOTEST SV-14179 Org B 298" (9b16aed7…), its own admin session.

## Results (all on screen unless marked)
| # | Check (Stefan's list) | Result |
|---|---|---|
| 1 | Remove an invoice from a payment: S2-46080 Create Invoice → payment window → X | invoices/create 201 → remove-customer-transaction 200; WO back to Complete; S2-46080 not in unpaid list and never sent to QuickBooks. PASS |
| 2 | Reverse a customer payment (cash $127.63, S2-46073) | Payments tab bin → "Reverse this payment…" + reason → Reverse → 201, row "Reversed", invoice back to $127.63. QuickBooks: payment Voided. PASS |
| 3 | Customer payment that applies a credit (CM2-4858 $20 → S2-46074, cash $119.23) | 201; credit consumed; invoice paid. PASS |
| 4 | Remove an applied credit memo (reverse #3) | Window lists "Credit CM-4858 restored $20.00"; 201; credit back $20 unapplied, invoice $139.23. PASS |
| 5 | Create a deposit (Add Deposit $30 on open WO S2-46090) and apply it | /api/deposits 201; on invoicing, deposit applied (total $232.05, balance $202.05, DEP fully consumed). Method recorded as Exmerce (my script's pick, not Cash). PASS |
| 6 | Deposit from an overpayment and apply it (S2-46076 + $15 → DEP2-5103; applied to S2-46077, cash $147.44) | 201 both; deposit fully consumed. PASS |
| 7 | Remove an applied deposit (reverse #6) | "Deposit DEP-5103 restored $15.00"; 201; deposit back to Held $15, S2-46077 $162.44. PASS. (A deposit applied at invoice creation has no remove control; Reverse invoice is blocked with "linked to other accounting activity" — by design.) |
| 8 | Cash-out (credit CM-4858 $20) | Cash Out Credit dialog → 200; credit leaves open list; QuickBooks: Cheque Expense $20 "Refund of credit CM-4858". PASS |
| 9 | Remove an invoice from a batch payment (IBS batch 5b37f5bf, S2-46098) | "Remove from batch? INV-S2-46098 will be moved back to Ready to Send." → 200; back on Ready To Send. PASS |
| 10 | IBS batch payment (5b37f5bf, $153.16 cash) | ibs/payment 201, batch Paid. PASS |
| 11 | IBS batch payment that uses a customer's credit (batch ac5c10a7: S2-46098 + CM-4861 $10) | Window shows credit "Fully consumed -$10.00", payment $83.99 → 201, batch Paid. PASS |
| 12 | Reverse an IBS batch payment (#11) | "This action will reverse the payment…" → 201; batch $83.99 unpaid, invoice unpaid, credit back $10. Reversed batch payment drops off the Payments list (by design, SV-8376). PASS |
| 13 | QuickBooks: reverse a synced payment | Payments #2/#4/#7 show Voided in STAGING Canada. PASS |
| 14 | QuickBooks: retry of a failed reverse still completes | Built the failure: in QuickBooks put receipt DEP-5103 ($15 excess payment of payment 8e5bc916, $165.83) into a bank deposit → reversed the payment in ShopView (201) → QB Unexported "Payment Reverse" row 5d1fb285 with QuickBooks' message "This transaction has been deposited. If you want to change or delete it, you must edit the deposit it appears on and remove it first." → deleted the bank deposit in QuickBooks → pressed Export on the row → retry 200, row gone; QuickBooks: DEP-5103 "Voided - Excess Payment", $150.83 payment Voided, S2-46076 Due. PASS |
| 15 | Extra (API, the ticket's own subject): another organization's admin acting on these records | reverse payment / reverse IBS payment / remove from batch / remove invoice from payment / cash out credit / cash out deposit / reverse deposit: each answered exactly like a made-up id ("Not found" / "Credit memo not found." / "Deposit not found." / 404); first organization's records unchanged after. PASS |
| — | Production before (same flow as #3/#4) | v26.50.3-108db2b: same reverse window ("Credit CM-4419 restored $20.00"), same results. |

QuickBooks failures for my records in QB Unexported: none (other than the deliberate #14, now cleared).
QuickBooks changes made: DEP-5103 "Deposit to" set to Undeposited Funds (receipt is now voided), bank deposit txn 3993 created then deleted.

## Observations (not raised; asked QA lead)
- Number prefix differs between screens: payment window and Invoices tab show CM2-4858 / DEP2-5103, the reverse window and Deposits tab show CM-4858 / DEP-5103. Same on production (CM-4419). Not changed by this ticket (no screen code).

## Pre-post gate — see bottom (filled at posting time)

## Pre-post gate (18 Dec 2026, 13:57 UTC) and posting
- Build marker re-read: v26.50.3-4c1633a, last-modified 09:08:19 GMT, etag a2099cfb… — unchanged since testing.
- Ticket re-read: TESTING STAGE, last comment Stefan 83999 (03:50 CST), no labels. Nothing new.
- Every figure in the comment traced to a live read this pass (batch 5b37f5bf re-read: $153.16, balance 0, paid).
- Pictures uploaded as Jira attachments (4); voice scan clean; no technical section (QA lead); annotation check: no boxes drawn, 9 crops cut inside measured dialog rects, all exhibits viewed full size.
- Posted comment **84044** (09:00 CST); read back: verdict first, 4 media in order, 15 table rows.
- Label QAcomplete + QA assignee Bilal Muzamil set; transition 5 → **Ready for Production**.
- Learning check: new recipe (QuickBooks failed-reverse + retry) → playbook §BP.
