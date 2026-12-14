# FM - Sales by Technician: staging records for S3-13, S4-20 and S4-E8 (14 Dec 2026)

QA lead, 14 Dec 2026 (Rule 151): set the data on staging and run these cases there once the feature is deployed to staging.
Chris Ward (question 13): today's app cannot put a work order in these states; the PRD rules are a safety net for records already in them.

## 1. Existing records — none on staging
`inv_all.mjs` read every invoice at all 9 staging locations the admin quick-login reaches (QB Location 24, ZZAUTOTEST R365 Location C 6,
ZZAUTOTEST V1R-87 Location C 1, Staging Heavy Duty - 9919 4,968, Las Goku 0, Staging Lethbridge - 4310 4,061, US Location 5, DVI Test 30,
ZZAUTOTEST Location Empty 0): **no work order has more than one invoice** (statuses: paid, pending, partially paid, sent; one void).
QA sites are copies of staging data, so they hold none either.

## 2. Creating them — the server refuses every route (probe.mjs / probe2.mjs, throwaway ZZAUTOTEST work order S2-43752)
Work order created, line completed, work order completed, invoiced (201, status Invoiced). Then:
| Try | Answer |
|---|---|
| Reopen the line (`lines/change-status` authorized) | 409 "Lines cannot be changed on an invoiced or paid work order." |
| Move the work order to estimate / approved / in progress (`change-status`) | 409 "Someone else just changed this work order, so it could not be finished." (same with version fields; the guard, not a race) |
| Second invoice (`invoices/create`) | 400 "Work order is not complete." |
| Add a line (`create-from-canned-line`) | 409 "Lines cannot be added to an invoiced or paid work order." |
| Reverse the invoice | 200, and the invoice is GONE (not void): a reversed invoice never counts as a second, non-void invoice |
Before invoicing, a Complete work order reopens only through a line (line back to approved → work order Approved), as Chris said.
Clean-up: invoice reversed, line reopened, work order deleted (201; reading it afterwards answers 400).

## 3. Conclusion
The three states can be made on staging only by a developer changing the database. Spec for the request (one work order each, at
Staging Heavy Duty - 9919, technician clocked, labor priced):
- S3-13: a work order with two invoices that are not void: the first for $200.00 labor, the later one for $260.00 labor.
- S4-20: an invoiced work order put back to Approved (reopened) while its invoice stays (not void, not reversed).
- S4-E8: an invoiced work order with one line on the invoice and a second line added after invoicing, not on the invoice.
