# "To this address" prints no Remit Payment To — Staging and production agree (16 Dec 2026)

Case 10000926 (run 62 item 296729), step 2 expects a REMIT PAYMENT TO box with the location's own details when the location's Remit To is "To this address".

| Where | Build | Location (Remit To) | Invoices made with the Create Invoice button | Remit Payment To |
|---|---|---|---|---|
| Staging | v26.50.2-f74af8d | Staging Lethbridge - 4310 ("To this address") | S3-44394, S3-44396, S3-44397, S3-44398, S3-44399 (payer-billed and self-billed, 2 attempts) | none — Finance tab and PDF |
| Staging (positive control) | v26.50.2-f74af8d | Staging Heavy Duty - 9919 (remits to Lethbridge) | S2-44400, S2-44401 | printed |
| Production, 20:06 UTC | v26.50.2-1311e90 | Truck Hill 1 ("To this address") | S1-1787 | none — Finance tab |
| QA site qb1, 10 Dec (result 91384) | v26.48.3-eb29626 | South Dallas (setting never read back; a script comment says "To this address") | S12289-20235 — made BEHIND the screen (seedE.mjs invoiceWO), NOT button-made | printed — not comparable (L0900) |

- Source quoted by the case: Bill To PRD v28 S8-R5 "Remit Payment To prints only when the location has a Remit To set, as today." The sentence after it in the case ("With Remit To set to 'To this address' … its own name, address and phone print") is our wording from the QA lead's 10 Dec decision, not the PRD.
- Production today prints none for a new button-made invoice ⇒ Staging matches "as today" ⇒ NOT a defect (Rules 121, 140 check 4, 146). The case's step 2/4 wording disagrees with today's behaviour ⇒ put to the QA lead; Expected untouched (Rule 114).
- Tools: `e2e/tests/zz-verify-remit.spec.ts` (Staging, asserts nothing), `prod/pr16_remit_tothis.mjs` (production). Pictures stay in /tmp/claude-0/verify-remit/ and prod/pr16/ (not committed).

## Re-checked 17 Dec 2026 (same morning, both sides)
| Where | Build | Location (Remit To) | Invoices (Create Invoice button) | Remit Payment To |
|---|---|---|---|---|
| Production, 09:54 UTC | v26.50.3-108db2b | Truck Hill 1 ("To this address") | S1-1064 | none |
| Staging, 09:56 UTC | v26.50.2-a88001a | Staging Lethbridge - 4310 ("To this address") | S3-44448 (payer), S3-44449 (self) | none |
| Staging (control), 09:58 UTC | v26.50.2-a88001a | Staging Heavy Duty - 9919 (remits to Lethbridge) | S2-44450, S2-44451 | printed |
