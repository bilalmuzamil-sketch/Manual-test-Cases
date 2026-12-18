# SV-14463 — Customer page: credit and deposit numbers shown with and without the shop number
Filed 18 Dec 2026 (QA lead: "Raise separately in a new ticket and start the ticket with 'Found while testing....'"). Found while testing SV-14155.
Duplicate search: none (JQL on CM2/DEP2/credit number/deposit number/prefix). Related precedent SV-10762 (Done): "make every deposit surface consistent".

## Live checks (production v26.50.3-108db2b, test org, Truck Hill 1, customer @QA11885 ac451dff…)
| Screen | Credit | Deposit |
|---|---|---|
| Invoices tab (Open only off) | CM1-4419 | — |
| New Payment window | CM1-4419 | DEP1-5042 |
| Payments tab, opened $140.00 row | CM-4419 | — |
| Reverse window | CM-4419 | (staging: "Deposit DEP-5103 restored") |
| Deposits tab | — | DEP-5042 |
Staging v26.50.3-4c1633a, 1-Parth-customer: CM2-4858 vs CM-4858, DEP2-5103 vs DEP-5103.

Test data left on production (ZZAUTOTEST): invoices S1-2055 (paid by payment 4489d538 $140 with CM1-4419), S1-2056 (unpaid, left for step 6), S1-2057 (unpaid), deposit DEP-5042 $5 held, credit CM1-4421 $200 unapplied.
An attempt to part-use CM1-4421 on S1-2057 failed in my script (payment method field is locked while the payment total is $0); nothing was saved.

## Ticket
SV-14463: Bug, Medium, parent SV-11135, Product Area Platform Features, Relates SV-14155, Milos + Chris tagged for the format decision, 2 pictures (Rule 131: 5 measured boxes, review crops viewed; deposit payment-window row shown as a measured crop with no box because its grey row background leaves no blank pixels for a box line).
Learning check: playbook §BP addendum (Open only switch, grey rows).
