# Hand-over proof — Bill To suite on Staging (252 tests)

Updated 2026-12-18 21:25 UTC from passes: h1, h2, h3, headed, h4, fix1, fix2, fix3, fix4, fix5, fix6, h5, headed2 (parts: fix1, fix2, fix3, fix4, fix5, fix6, h1, h1b, h2, h3, h3-08, h3-08b, h3-10, h3-11, h3-12, h3-13, h3-14, h3-15, h3-16, h3-17, h3-18, h3-19, h3-20, h3-22, h3-23, h3b, h4-01, h4-02, h4-03, h4-04, h4-05, h4-06, h4-07, h4-08, h4-08b, h4-09, h4-10, h4-11, h4-12, h4-13, h4-14, h4-15, h4-16, h4-17, h4-18, h4-19, h4-20, h4-22, h4-23, h5-01, h5-02, h5-03, h5-04, h5-05, h5-06, headed-01, headed-02, headed-03, headed-04, headed-05, headed-06, headed-07, headed-08, headed-08b, headed-09, headed-10, headed-11, headed-12, headed-13, headed-14, headed-15, headed-16, headed-17, headed-18, headed-19, headed-20, headed-22, headed-23, headed2-01, headed2-02, headed2-03, headed2-04, headed2-05, headed2-06, headed2-07, headed2-08, headed2-08b, headed2-09, headed2-10, headed2-11, headed2-12, headed2-13, headed2-14, headed2-17, headed2-18, headed2-19, headed2-20, headed2-22, headed2-23). Each pass = the whole hand-over set (`playwright.handover.config.ts`), one worker, no retries; `headed` runs with the browser on screen (Xvfb). A pass cut by a container restart is resumed from the file it stopped in (h3b, h3c …); a time of 0 s means the result was read from the log.

- **h1**: 18 failed, 226 passed, 7 skipped
- **h2**: 6 failed, 208 passed
- **h3**: 2 failed, 249 passed
- **headed**: 8 failed, 234 passed, 9 timedOut
- **h4**: 3 failed, 248 passed
- **fix1**: 12 passed
- **fix2**: 5 failed, 8 passed
- **fix3**: 1 failed, 10 passed
- **fix4**: 5 passed
- **fix5**: 3 failed, 2 passed, 1 timedOut
- **fix6**: 6 passed
- **h5**: 1 failed, 91 passed
- **headed2**: 2 failed, 249 passed

## Failed in at least one pass (47)

| Test | File | h1 | h2 | h3 | headed | h4 | fix1 | fix2 | fix3 | fix4 | fix5 | fix6 | h5 | headed2 | First error |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10000628 · Bill Invoices To lists this customer first and narrows as you type @c10000628 | 01-saved-default-bill-to.spec.ts | passed | passed | passed | passed | failed | - | - | - | - | - | - | passed | passed | Error: expect(received).toBe(expected) // Object.is equality |
| 10000638 · The Counter Sale customer's page offers no way to set Bill Invoices To @c10000638 | 01-saved-default-bill-to.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | passed | passed | Error: no Counter Sale customer (is_system_default) found — set BT_COUNTER_SALE to its name |
| 10000655 · Neither customer window offers Counter Sale in Bill Invoices To @c10000655 | 02-bill-invoices-to-in-customer-windows.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | passed | passed | Error: no Counter Sale customer (is_system_default) found — set BT_COUNTER_SALE to its name |
| 10000682 · In history mode the Bill To is read-only with no lock message @c10000682 | 03-bill-to-on-job-customer-card.spec.ts | failed | passed | passed | passed | passed | passed | - | - | - | - | - | passed | passed | see log |
| 10000689 · A new Bill To clears a payer contact as Authorizer but keeps the customer contact @c10000689 | 04-authorizer-list.spec.ts | failed | passed | passed | passed | passed | passed | - | passed | - | - | - | passed | passed | see log |
| 10000694 · On a phone the Authorizer list shows the payer contacts with its name @c10000694 | 04-authorizer-list.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | passed | passed | TimeoutError: locator.click: Timeout 60000ms exceeded. |
| 10000727 · Invoiced work order: reverse, Change Customer, invoice again (S6-16) @c10000727 | 06-change-customer.spec.ts | failed | passed | passed | passed | passed | passed | - | - | - | - | - | passed | passed | see log |
| 10000728 · Invoiced work order: reverse, Change Customer, invoice again (S6-6) @c10000728 | 06-change-customer.spec.ts | passed | failed | passed | passed | passed | - | - | - | - | timedOut | passed | passed | passed | see log |
| 10000732 · Changing the Bill To does not change the work order total @c10000732 | 07-invoicing-to-the-bill-to.spec.ts | passed | failed | passed | passed | passed | - | - | - | - | failed | passed | - | passed | see log |
| 10000734 · The customer own PO is required setting does not apply when someone else pays @c10000734 | 07-invoicing-to-the-bill-to.spec.ts | passed | passed | passed | passed | passed | - | - | - | - | - | - | - | failed | Error: complete: HTTP 502 "relay: read ECONNRESET" |
| 10000753 · An invoice billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000753 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000755 · An estimate billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000755 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000762 · A part sale invoice with a vehicle prints Customer, Bill To and Remit boxes (text) @c10000762 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000763 · A part sale invoice without a vehicle prints Customer, Bill To and Remit boxes (text) @c10000763 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000764 · A batch invoice gives only the invoice billed to someone else a Customer block (text) @c10000764 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000766 · A self-billed invoice keeps one joined Bill To and Remit box (text) @c10000766 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000770 · Extra recipients and For Customer attachments are sent only when chosen (window and send) @c10000770 | 09-invoice-email.spec.ts | failed | passed | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10000786 · Reverse removes the invoice and reopens the work order to Complete @c10000786 | 11-reverse-and-invoice-again.spec.ts | failed | passed | passed | passed | passed | - | passed | passed | - | - | - | - | passed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000793 · Reverse is refused once a credit issued from the invoice has been used @c10000793 | 11-reverse-and-invoice-again.spec.ts | passed | failed | passed | passed | passed | - | - | - | - | passed | passed | - | passed | see log |
| 10000803 · A customer that is the Bill To on a part sale cannot be deleted @c10000803 | 12-delete-payer.spec.ts | passed | passed | failed | passed | passed | - | - | - | - | - | - | - | passed | Error: expect(locator).toBeVisible() failed |
| 10000807 · Changing a work order Bill To adds a Bill To changed entry with both links @c10000807 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | passed | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10000809 · Changing a part sale Bill To adds a Bill To changed entry with both links @c10000809 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | passed | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10000810 · Change Customer that moves the Bill To to the new default adds a log entry @c10000810 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | - | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10000811 · Plain Change Customer on a self-billed work order logs only the customer change @c10000811 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | - | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10000812 · Without Customers View the Bill To changed entry shows the names without links @c10000812 | 13-work-order-log.spec.ts | passed | passed | failed | timedOut | passed | - | - | - | - | - | - | - | passed | Error: a menu offers Audit Log |
| 10000813 · The asset Work Orders tab lists every owner work orders at this location @c10000813 | 14-asset-work-orders-tab.spec.ts | failed | failed | passed | passed | passed | - | passed | passed | passed | passed | passed | - | passed | Error: expect(received).toContain(expected) // indexOf |
| 10000826 · An internal work order shows no Bill To field, while a billable work order does @c10000826 | 23-internal-and-no-charge.spec.ts | failed | - | passed | passed | passed | - | failed | passed | passed | - | - | - | passed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000827 · No Charge hides the Bill To, and converting back drops the picked payer @c10000827 | 23-internal-and-no-charge.spec.ts | failed | - | passed | passed | passed | - | failed | passed | - | - | - | - | passed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000828 · Converting a No Charge work order back to billable starts from the default @c10000828 | 23-internal-and-no-charge.spec.ts | failed | - | passed | passed | passed | - | failed | passed | - | - | - | - | passed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000829 · Changing to an internal customer removes the Bill To, even one picked by hand @c10000829 | 23-internal-and-no-charge.spec.ts | failed | - | passed | passed | passed | - | failed | passed | passed | - | - | - | passed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000873 · The payer balance matches on its Invoices tab, A/R Aging and statement @c10000873 | 20-totals-and-balances.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | - | passed | Error: create customer BT-TOT-1 Branch 73482: HTTP 401 {"errors":[{"error":"session_expired"}]} |
| 10000926 · Modern prints the location's own details in Remit Payment To when its Remit To is "To this address" (text) @c10000926 | 08-documents-address-row.spec.ts | failed | - | - | - | - | - | - | - | - | - | - | - | - | see log |
| 10001726 · Long and unusual names stay inside the customer card and its two windows @c10001726 | 01-saved-default-bill-to.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | passed | passed | Error: BT-S1-12-NorthernPlainsHeavyTruckandTrailerRepairServicesWest74586 is listed |
| 10001741 · Long and unusual customer names stay inside the Work Order Log Details cell @c10001741 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | - | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10001762 · Design: Long and special-character names stay inside their address blocks (text) @c10001762 | 08-documents-address-row.spec.ts | failed | - | passed | passed | passed | passed | - | - | - | - | - | - | passed | see log |
| 10005175 · A self-billed invoice keeps one Bill To block after Reverse and Change Customer (text) @c10005175 | 08-documents-address-row.spec.ts | passed | - | passed | passed | failed | - | - | - | - | - | - | - | passed | Error: locator.click: Element is outside of the viewport |
| 10005184 · Reversing and invoicing a new payer moves the balance off the old payer @c10005184 | 20-totals-and-balances.spec.ts | passed | failed | passed | passed | passed | - | - | - | - | failed | passed | - | passed | see log |
| 10005186 · Change Customer to a customer with a default adds a Bill To changed entry @c10005186 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | - | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10005311 · Counter Sale is never offered in the Bill Invoices To window @c10005311 | 01-saved-default-bill-to.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | passed | passed | Error: no Counter Sale customer (is_system_default) found — set BT_COUNTER_SALE to its name |
| 10005312 · Counter Sale Edit Customer window has no Bill Invoices To field @c10005312 | 02-bill-invoices-to-in-customer-windows.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | passed | passed | Error: no Counter Sale customer (is_system_default) found — set BT_COUNTER_SALE to its name |
| 10005341 · Self-billed invoiced work order: after Reverse and Change Customer, a payment lands on the new customer @c10005341 | 10-receivables.spec.ts | passed | failed | passed | passed | passed | - | - | - | - | failed | passed | - | passed | see log |
| 10005342 · Picking the current Bill To again adds no Bill To changed entry @c10005342 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | failed | - | - | - | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10005343 · Invoiced bill-to work order: after Reverse, Change Customer logs its Bill To change @c10005343 | 13-work-order-log.spec.ts | passed | passed | passed | timedOut | passed | - | - | - | - | - | - | - | passed | Test timeout of 240000ms exceeded. |
| 10005349 · A work order created through the Public API starts billed to the saved default @c10005349 | 19-public-api.spec.ts | skipped | passed | passed | passed | passed | - | failed | failed | passed | - | - | - | passed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10005352 · The Customers list, asset Invoices tab and a contact page load with Bill To data @c10005352 | 22-what-must-not-change.spec.ts | passed | - | passed | passed | passed | - | - | - | - | - | - | - | failed | Error: expect(received).not.toMatch(expected) |
| 10005474 · On a phone, tapping a long Bill To name shows the full name @c10005474 | 03-bill-to-on-job-customer-card.spec.ts | passed | passed | passed | passed | passed | - | - | - | - | - | - | failed | passed | Error: the full name shows on the tap, no hover |
| 10005940 · New Work Order credit prompt (self-hold-default-ok) @c10005940 | 07-invoicing-to-the-bill-to.spec.ts | passed | passed | passed | failed | passed | - | - | - | - | - | - | - | passed | Error: no prompt: only the customer is on hold/over, not its default |

## Every test

| Test | h1 (s) | h2 (s) | h3 (s) | headed (s) | h4 (s) | fix1 (s) | fix2 (s) | fix3 (s) | fix4 (s) | fix5 (s) | fix6 (s) | h5 (s) | headed2 (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10000626 · The customer page shows Bill Invoices To with Change @c10000626 | passed 0 | passed 0 | passed 0 | passed 53 | passed 52 | - | - | - | - | - | - | passed 53 | passed 55 |
| 10000628 · Bill Invoices To lists this customer first and narrows as you type @c10000628 | passed 0 | passed 0 | passed 0 | passed 48 | failed 43 | - | - | - | - | - | - | passed 49 | passed 49 |
| 10000629 · Saving (this customer) clears the default and the payer's Pays for counter @c10000629 | passed 0 | passed 0 | passed 0 | passed 109 | passed 125 | - | - | - | - | - | - | passed 109 | passed 112 |
| 10000630 · A changed default applies only to work orders and part sales created afterwards @c10000630 | passed 0 | passed 0 | passed 0 | passed 70 | passed 78 | - | - | - | - | - | - | passed 73 | passed 69 |
| 10000631 · The Pays for counter, tooltip and window list the customers billed to it @c10000631 | passed 0 | passed 0 | passed 0 | passed 40 | passed 40 | - | - | - | - | - | - | passed 40 | passed 41 |
| 10000634 · A long Pays for list scrolls inside its window @c10000634 | passed 0 | passed 0 | passed 0 | passed 58 | passed 57 | - | - | - | - | - | - | passed 58 | passed 59 |
| 10000635 · A customer that bills itself shows no Bill Invoices To line on its page @c10000635 | passed 0 | passed 0 | passed 0 | passed 39 | passed 38 | - | - | - | - | - | - | passed 38 | passed 39 |
| 10000636 · Without AP/AR Data access the Bill Invoices To line shows without Change @c10000636 | passed 0 | passed 0 | passed 0 | passed 24 | passed 8 | - | - | - | - | - | - | passed 8 | passed 9 |
| 10000637 · Without Customers Create & Edit the Bill Invoices To line shows without Change @c10000637 | passed 0 | passed 0 | passed 0 | passed 8 | passed 7 | - | - | - | - | - | - | passed 7 | passed 8 |
| 10000638 · The Counter Sale customer's page offers no way to set Bill Invoices To @c10000638 | passed 0 | passed 0 | passed 0 | failed 44 | passed 43 | - | - | - | - | - | - | passed 54 | passed 49 |
| 10000641 · A new work order bills the payer, not the payer's own default (one hop) @c10000641 | passed 0 | passed 0 | passed 0 | passed 46 | passed 29 | - | - | - | - | - | - | passed 29 | passed 30 |
| 10000642 · New Customer offers Bill Invoices To and saves the pick with the window Save @c10000642 | passed 0 | passed 0 | passed 0 | passed 79 | passed 79 | - | - | - | - | - | - | passed 79 | passed 86 |
| 10000644 · Edit Customer shows Bill Invoices To, keeps it on Cancel and saves it on Save @c10000644 | passed 0 | passed 0 | passed 0 | passed 69 | passed 69 | - | - | - | - | - | - | passed 67 | passed 74 |
| 10000649 · New Customer hides an empty Address 2 behind a + and the x clears and hides it @c10000649 | passed 0 | passed 0 | passed 0 | passed 11 | passed 12 | - | - | - | - | - | - | passed 13 | passed 12 |
| 10000650 · Removing Address 2 in Edit Customer saves nothing until Save @c10000650 | passed 0 | passed 0 | passed 0 | passed 54 | passed 52 | - | - | - | - | - | - | passed 58 | passed 53 |
| 10000652 · Edit Customer shows Address 2 when only Address 2 holds a value @c10000652 | passed 0 | passed 0 | passed 0 | passed 40 | passed 40 | - | - | - | - | - | - | passed 40 | passed 40 |
| 10000653 · Without AP/AR Data access New Customer has no Bill Invoices To field @c10000653 | passed 0 | passed 0 | passed 0 | passed 28 | passed 13 | - | - | - | - | - | - | passed 12 | passed 12 |
| 10000654 · Without AP/AR Data access Edit Customer hides the field and keeps the default @c10000654 | passed 0 | passed 0 | passed 0 | passed 43 | passed 43 | - | - | - | - | - | - | passed 43 | passed 44 |
| 10000655 · Neither customer window offers Counter Sale in Bill Invoices To @c10000655 | passed 0 | passed 0 | passed 0 | failed 45 | passed 98 | - | - | - | - | - | - | passed 107 | passed 112 |
| 10000657 · Work order Bill To saves a picked payer at once and resets with this customer @c10000657 | passed 0 | passed 0 | passed 0 | passed 73 | passed 79 | - | - | - | - | - | - | passed 69 | passed 75 |
| 10000658 · Part sale Bill To saves a picked payer at once and resets with this customer @c10000658 | passed 0 | passed 0 | passed 0 | passed 44 | passed 48 | - | - | - | - | - | - | passed 45 | passed 46 |
| 10000659 · A work order billed to someone else shows the payer name in Bill To @c10000659 | passed 0 | passed 0 | passed 0 | passed 16 | passed 16 | - | - | - | - | - | - | passed 16 | passed 15 |
| 10000660 · The Bill To list starts with this customer, sorts A to Z and narrows by typing @c10000660 | passed 0 | passed 0 | passed 0 | passed 80 | passed 72 | - | - | - | - | - | - | passed 91 | passed 84 |
| 10000661 · The Bill To list shows at most the first 50 matching customers, A to Z @c10000661 | passed 0 | passed 0 | passed 0 | passed 128 | passed 102 | - | - | - | - | - | - | passed 116 | passed 94 |
| 10000666 · New Work Order and New Part Sale show no Bill To and start billed to the default @c10000666 | passed 0 | passed 0 | passed 0 | passed 52 | passed 106 | - | - | - | - | - | - | passed 106 | passed 111 |
| 10000668 · New Work Order and New Part Sale show no Bill To and start billed to the customer itself @c10000668 | passed 0 | passed 0 | passed 0 | passed 41 | passed 104 | - | - | - | - | - | - | passed 100 | passed 105 |
| 10000671 · Splitting a work order copies its Bill To to the new work order @c10000671 | passed 0 | passed 0 | passed 0 | passed 47 | passed 50 | - | - | - | - | - | - | passed 47 | passed 57 |
| 10000672 · Splitting a part sale copies its Bill To to the new part sale @c10000672 | passed 0 | passed 0 | passed 0 | passed 60 | passed 65 | - | - | - | - | - | - | passed 57 | passed 56 |
| 10000674 · A Counter Sale work order and part sale can bill any other customer @c10000674 | passed 0 | passed 0 | passed 0 | passed 45 | passed 39 | - | - | - | - | - | - | passed 53 | passed 41 |
| 10000677 · Without Work orders Create & Edit the Bill To is read-only or hidden @c10000677 | passed 0 | passed 0 | passed 0 | passed 22 | passed 20 | - | - | - | - | - | - | passed 20 | passed 20 |
| 10000679 · Part sales Create & Edit alone is enough to change a part sale Bill To @c10000679 | passed 0 | passed 0 | passed 0 | passed 17 | passed 17 | - | - | - | - | - | - | passed 17 | passed 17 |
| 10000680 · Work orders Create & Edit alone is enough to change a part sale Bill To @c10000680 | passed 0 | passed 0 | passed 0 | passed 16 | passed 16 | - | - | - | - | - | - | passed 16 | passed 17 |
| 10000681 · Without either Create & Edit right a part sale Bill To is read-only or hidden @c10000681 | passed 0 | passed 0 | passed 0 | passed 17 | passed 17 | - | - | - | - | - | - | passed 17 | passed 18 |
| 10000682 · In history mode the Bill To is read-only with no lock message @c10000682 | failed 0 | passed 0 | passed 0 | passed 109 | passed 104 | passed 100 | - | - | - | - | - | passed 101 | passed 99 |
| 10000684 · A Declined work order Bill To can still be changed @c10000684 | passed 0 | passed 0 | passed 0 | passed 25 | passed 26 | - | - | - | - | - | - | passed 26 | passed 29 |
| 10000685 · On a phone the work order Details show the same Bill To field, set by tapping @c10000685 | passed 0 | passed 0 | passed 0 | passed 21 | passed 21 | - | - | - | - | - | - | passed 21 | passed 21 |
| 10000686 · Long and unusual Bill To names stay inside the card and the list @c10000686 | passed 0 | passed 0 | passed 0 | passed 63 | passed 62 | - | - | - | - | - | - | passed 78 | passed 63 |
| 10000687 · Authorizer shows the customer contacts first, then the payer contacts @c10000687 | passed 0 | passed 0 | passed 0 | passed 41 | passed 38 | - | - | - | - | - | - | passed 47 | passed 38 |
| 10000688 · A payer contact saved as Authorizer prints as the authorizer on the estimate @c10000688 | passed 0 | passed 0 | passed 0 | passed 63 | passed 57 | - | - | - | - | - | - | passed 58 | passed 50 |
| 10000689 · A new Bill To clears a payer contact as Authorizer but keeps the customer contact @c10000689 | failed 0 | passed 0 | passed 0 | passed 87 | passed 136 | passed 55 | - | passed 70 | - | - | - | passed 78 | passed 82 |
| 10000690 · Change Customer clears an Authorizer who is a contact of a Bill To that stays @c10000690 | passed 0 | passed 0 | passed 0 | passed 65 | passed 57 | - | - | - | - | - | - | passed 60 | passed 58 |
| 10000691 · Authorizer has one line per contact until someone else pays @c10000691 | passed 0 | passed 0 | passed 0 | passed 47 | passed 45 | - | - | - | - | - | - | passed 43 | passed 44 |
| 10000693 · A contact of a customer that is no longer the Bill To is refused as Authorizer @c10000693 | passed 0 | passed 0 | passed 0 | passed 56 | passed 61 | - | - | - | - | - | - | passed 55 | passed 51 |
| 10000694 · On a phone the Authorizer list shows the payer contacts with its name @c10000694 | passed 0 | passed 0 | passed 0 | failed 73 | passed 93 | - | - | - | - | - | - | passed 19 | passed 19 |
| 10000695 · An invoiced work order Bill To is locked and its toast offers Go To Invoice @c10000695 | passed 0 | passed 0 | passed 0 | passed 80 | passed 73 | - | - | - | - | - | - | passed 83 | passed 80 |
| 10000697 · After the invoice is reversed the Bill To unlocks and can be changed @c10000697 | passed 0 | passed 0 | passed 0 | passed 131 | passed 131 | - | - | - | - | - | - | passed 134 | passed 127 |
| 10000698 · An invoiced part sale Bill To is locked and its toast offers Go To Invoice @c10000698 | passed 0 | passed 0 | passed 0 | passed 34 | passed 27 | - | - | - | - | - | - | passed 29 | passed 28 |
| 10000699 · A Paid work order Bill To is locked like an invoiced one @c10000699 | passed 0 | passed 0 | passed 0 | passed 30 | passed 30 | - | - | - | - | - | - | passed 32 | passed 29 |
| 10000700 · A held deposit locks the Bill To and Open Deposits opens the payer Deposits @c10000700 | passed 0 | passed 0 | passed 0 | passed 58 | passed 59 | - | - | - | - | - | - | passed 55 | passed 46 |
| 10000704 · On a part sale the deposit message says part sale @c10000704 | passed 0 | passed 0 | passed 0 | passed 21 | passed 20 | - | - | - | - | - | - | passed 20 | passed 22 |
| 10000705 · Deposit message counts only unreversed deposits, and reversing all unlocks @c10000705 | passed 0 | passed 0 | passed 0 | passed 227 | passed 216 | - | - | - | - | - | - | passed 229 | passed 216 |
| 10000709 · As a user without the right (nosfd) the Invoiced toast shows only Close @c10000709 | passed 0 | passed 0 | passed 0 | passed 16 | passed 15 | - | - | - | - | - | - | passed 16 | passed 19 |
| 10000710 · As a user without the right (noinvview) the Invoiced toast shows only Close @c10000710 | passed 0 | passed 0 | passed 0 | passed 16 | passed 15 | - | - | - | - | - | - | passed 16 | passed 15 |
| 10000711 · As a user without the right (noapar) the deposit toast shows only Close @c10000711 | passed 0 | passed 0 | passed 0 | passed 25 | passed 24 | - | - | - | - | - | - | passed 23 | passed 23 |
| 10000712 · As a user without the right (nocustview) the deposit toast shows only Close @c10000712 | passed 0 | passed 0 | passed 0 | passed 13 | passed 12 | - | - | - | - | - | - | passed 12 | passed 13 |
| 10000713 · As a user without the right (nojobedit) the Invoiced toast shows only Close @c10000713 | passed 0 | passed 0 | passed 0 | passed 16 | passed 16 | - | - | - | - | - | - | passed 15 | passed 15 |
| 10000714 · As a user without the right (nojobedit) the deposit toast shows only Close @c10000714 | passed 0 | passed 0 | passed 0 | passed 15 | passed 12 | - | - | - | - | - | - | passed 13 | passed 13 |
| 10000715 · A Bill To change after invoicing in another tab is refused and the field locks @c10000715 | passed 0 | passed 0 | passed 0 | passed 54 | passed 53 | - | - | - | - | - | - | passed 51 | passed 55 |
| 10000716 · A Bill To change after a deposit in another tab is refused and the field locks @c10000716 | passed 0 | passed 0 | passed 0 | passed 55 | passed 53 | - | - | - | - | - | - | passed 53 | passed 55 |
| 10000717 · An invoiced work order that also holds a deposit shows the Invoiced message @c10000717 | passed 0 | passed 0 | passed 0 | passed 30 | passed 29 | - | - | - | - | - | - | passed 28 | passed 28 |
| 10000718 · As a user without the right (noapar) the deposit toast shows only Close @c10000718 | passed 0 | passed 0 | passed 0 | passed 14 | passed 14 | - | - | - | - | - | - | passed 14 | passed 14 |
| 10000719 · Change Customer: self-billed → new customer with a default ⇒ the new default @c10000719 | passed 0 | passed 0 | passed 0 | passed 54 | passed 54 | - | - | - | - | - | - | passed 53 | passed 53 |
| 10000721 · Change Customer: old default → new customer with a default ⇒ the new default @c10000721 | passed 0 | passed 0 | passed 0 | passed 35 | passed 34 | - | - | - | - | - | - | passed 39 | passed 35 |
| 10000722 · Invoiced work order: reverse, Change Customer, invoice again (S6-7) @c10000722 | passed 0 | passed 0 | passed 0 | passed 168 | passed 118 | - | - | - | - | - | - | passed 120 | passed 121 |
| 10000723 · Change Customer: picked on purpose → stays @c10000723 | passed 0 | passed 0 | passed 0 | passed 44 | passed 35 | - | - | - | - | - | - | passed 34 | passed 41 |
| 10000725 · With a deposit held, Change Customer goes through when the Bill To stays @c10000725 | passed 0 | passed 0 | passed 0 | passed 77 | passed 85 | - | - | - | - | - | - | passed 82 | passed 76 |
| 10000727 · Invoiced work order: reverse, Change Customer, invoice again (S6-16) @c10000727 | failed 0 | passed 0 | passed 0 | passed 150 | passed 109 | passed 85 | - | - | - | - | - | passed 116 | passed 113 |
| 10000728 · Invoiced work order: reverse, Change Customer, invoice again (S6-6) @c10000728 | passed 0 | failed 0 | passed 0 | passed 174 | passed 122 | - | - | - | - | timedOut 240 | passed 217 | passed 113 | passed 116 |
| 10000729 · A new invoice prints the payer details and the due date from its credit term @c10000729 | passed 0 | passed 0 | passed 0 | passed 89 | passed 74 | - | - | - | - | - | - | - | passed 76 |
| 10000730 · Later changes to the payer do not change an existing invoice @c10000730 | passed 0 | passed 0 | passed 0 | passed 116 | passed 100 | - | - | - | - | - | - | - | passed 100 |
| 10000732 · Changing the Bill To does not change the work order total @c10000732 | passed 0 | failed 0 | passed 0 | passed 52 | passed 43 | - | - | - | - | failed 64 | passed 62 | - | passed 41 |
| 10000733 · The payer PO is required setting refuses an invoice with an empty Customer PO @c10000733 | passed 0 | passed 0 | passed 0 | passed 69 | passed 71 | - | - | - | - | - | - | - | passed 64 |
| 10000734 · The customer own PO is required setting does not apply when someone else pays @c10000734 | passed 0 | passed 0 | passed 0 | passed 101 | passed 91 | - | - | - | - | - | - | - | failed 11 |
| 10000735 · The Over Limit badge measures the payer, and invoicing adds no warning @c10000735 | passed 0 | passed 0 | passed 0 | passed 108 | passed 104 | - | - | - | - | - | - | - | passed 113 |
| 10000736 · An over-limit customer shows no Over Limit badge when its payer is under limit @c10000736 | passed 0 | passed 0 | passed 0 | passed 66 | passed 55 | - | - | - | - | - | - | - | passed 58 |
| 10000737 · Payer on Credit Hold: banner, Credit Hold badge and a disabled Create Invoice @c10000737 | passed 0 | passed 0 | passed 0 | passed 29 | passed 28 | - | - | - | - | - | - | - | passed 26 |
| 10000738 · Part sale with a payer on Credit Hold shows the banner and blocks Create Invoice @c10000738 | passed 0 | passed 0 | passed 0 | passed 28 | passed 26 | - | - | - | - | - | - | - | passed 26 |
| 10000739 · Change Bill To opens the Bill To list, and picking the customer clears the hold @c10000739 | passed 0 | passed 0 | passed 0 | passed 57 | passed 60 | - | - | - | - | - | - | - | passed 46 |
| 10000740 · On a phone, Change Bill To opens the Details at the Bill To list @c10000740 | passed 0 | passed 0 | passed 0 | passed 21 | passed 21 | - | - | - | - | - | - | - | passed 18 |
| 10000742 · Create Invoice on a page opened before the payer Credit Hold is refused @c10000742 | passed 0 | passed 0 | passed 0 | passed 96 | passed 88 | - | - | - | - | - | - | - | passed 84 |
| 10000745 · The customer own Credit Hold does not block an invoice billed to someone else @c10000745 | passed 0 | passed 0 | passed 0 | passed 82 | passed 81 | - | - | - | - | - | - | - | passed 72 |
| 10000746 · A self-billed customer on Credit Hold keeps its own Credit Hold messages @c10000746 | passed 0 | passed 0 | passed 0 | passed 43 | passed 29 | - | - | - | - | - | - | - | passed 30 |
| 10000747 · Without Work orders Create & Edit the payer hold banner has no Change Bill To @c10000747 | passed 0 | passed 0 | passed 0 | passed 14 | passed 13 | - | - | - | - | - | - | - | passed 13 |
| 10000748 · Once invoiced, a payer on Credit Hold shows no Credit Hold banner @c10000748 | passed 0 | passed 0 | passed 0 | passed 86 | passed 75 | - | - | - | - | - | - | - | passed 76 |
| 10000750 · New Work Order credit prompt (payer-hold) @c10000750 | passed 0 | passed 0 | passed 0 | passed 28 | passed 30 | - | - | - | - | - | - | - | passed 29 |
| 10000751 · The modern invoice Bill To block prints the payer name, address and phone @c10000751 | passed 0 | passed 0 | passed 0 | passed 89 | passed 65 | - | - | - | - | - | - | - | passed 60 |
| 10000752 · A self-billed invoice keeps the phone it was created with @c10000752 | passed 0 | passed 0 | passed 0 | passed 127 | passed 99 | - | - | - | - | - | - | - | passed 97 |
| 10000753 · An invoice billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000753 | failed 0 | - | passed 37 | passed 37 | passed 36 | passed 35 | - | - | - | - | - | - | passed 39 |
| 10000755 · An estimate billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000755 | failed 0 | - | passed 27 | passed 27 | passed 27 | passed 25 | - | - | - | - | - | - | passed 28 |
| 10000758 · The Customer block drops missing address parts and prints the name alone (text) @c10000758 | passed 0 | - | passed 107 | passed 114 | passed 100 | - | - | - | - | - | - | - | passed 102 |
| 10000762 · A part sale invoice with a vehicle prints Customer, Bill To and Remit boxes (text) @c10000762 | failed 0 | - | passed 32 | passed 43 | passed 29 | passed 30 | - | - | - | - | - | - | passed 34 |
| 10000763 · A part sale invoice without a vehicle prints Customer, Bill To and Remit boxes (text) @c10000763 | failed 0 | - | passed 29 | passed 35 | passed 29 | passed 29 | - | - | - | - | - | - | passed 28 |
| 10000764 · A batch invoice gives only the invoice billed to someone else a Customer block (text) @c10000764 | failed 0 | - | passed 85 | passed 87 | passed 82 | passed 79 | - | - | - | - | - | - | passed 80 |
| 10000766 · A self-billed invoice keeps one joined Bill To and Remit box (text) @c10000766 | failed 0 | - | passed 67 | passed 74 | passed 67 | passed 63 | - | - | - | - | - | - | passed 66 |
| 10000768 · The send window and a Billing contact with an email @c10000768 | passed 0 | passed 0 | passed 0 | passed 74 | passed 76 | - | - | - | - | - | - | - | passed 69 |
| 10000769 · With no Billing contact the first Bill To contact A to Z with an email is ticked @c10000769 | passed 0 | passed 0 | passed 0 | passed 36 | passed 41 | - | - | - | - | - | - | - | passed 33 |
| 10000770 · Extra recipients and For Customer attachments are sent only when chosen (window and send) @c10000770 | failed 0 | passed 0 | passed 0 | passed 45 | passed 46 | passed 38 | - | - | - | - | - | - | passed 42 |
| 10000771 · With no Bill To contact email, nothing is ticked and a typed address gets it (window and send) @c10000771 | passed 0 | passed 0 | passed 0 | passed 36 | passed 37 | - | - | - | - | - | - | - | passed 40 |
| 10000773 · A self-billed invoice send window lists the customer own contacts @c10000773 | passed 0 | passed 0 | passed 0 | passed 50 | passed 52 | - | - | - | - | - | - | - | passed 50 |
| 10000774 · An invoice billed to the payer sits on the payer tab, A/R Aging and statement @c10000774 | passed 63 | passed 0 | passed 0 | passed 130 | passed 129 | - | - | - | - | - | - | - | passed 126 |
| 10000777 · A deposit lands on the account of the Bill To at the time it is taken @c10000777 | passed 49 | passed 0 | passed 112 | passed 120 | passed 113 | - | - | - | - | - | - | - | passed 118 |
| 10000778 · A credit for a returned part on a part sale goes to the Bill To @c10000778 | passed 99 | passed 0 | passed 168 | passed 175 | passed 175 | - | - | - | - | - | - | - | passed 163 |
| 10000779 · One payment from the payer settles its invoices for two different customers @c10000779 | passed 44 | passed 0 | passed 93 | passed 90 | passed 86 | - | - | - | - | - | - | - | passed 88 |
| 10000780 · Paying an invoice that moved to another payer is refused with an error toast @c10000780 | passed 92 | passed 0 | passed 224 | passed 232 | passed 224 | - | - | - | - | - | - | - | passed 224 |
| 10000781 · The payer Invoices tab Customer column keeps the name saved on the invoice @c10000781 | passed 51 | passed 0 | passed 87 | passed 103 | passed 88 | - | - | - | - | - | - | - | passed 86 |
| 10000782 · No Customer column on an Invoices tab with no invoice billed for someone else @c10000782 | passed 37 | passed 0 | passed 99 | passed 99 | passed 94 | - | - | - | - | - | - | - | passed 95 |
| 10000784 · A credit on an invoice billed to the payer leaves Sales By Customer as today and never counts against the payer @c10000784 | passed 94 | passed 0 | passed 161 | passed 151 | passed 148 | - | - | - | - | - | - | - | passed 149 |
| 10000786 · Reverse removes the invoice and reopens the work order to Complete @c10000786 | failed 82 | passed 0 | passed 219 | passed 201 | passed 204 | - | passed 105 | passed 89 | - | - | - | - | passed 194 |
| 10000787 · After Reverse the Bill To unlocks and invoicing again bills the new payer @c10000787 | passed 128 | passed 0 | passed 172 | passed 156 | passed 158 | - | - | - | - | - | - | - | passed 154 |
| 10000789 · Reverse on a paid self-billed invoice shows the paid warning and Open Payments @c10000789 | passed 34 | passed 0 | passed 58 | passed 64 | passed 41 | - | - | - | - | - | - | - | passed 39 |
| 10000790 · Reverse on a partly paid bill-to invoice names the payer with Open Payments @c10000790 | passed 142 | passed 0 | passed 169 | passed 175 | passed 173 | - | - | - | - | - | - | - | passed 170 |
| 10000791 · A deposit under the wrong payer is reversed and taken again under the new one @c10000791 | passed 113 | passed 0 | passed 207 | passed 195 | passed 233 | - | - | - | - | - | - | - | passed 198 |
| 10000792 · Reverse with only a deposit applied warns and opens the payer Payments @c10000792 | passed 41 | passed 0 | passed 51 | passed 55 | passed 50 | - | - | - | - | - | - | - | passed 53 |
| 10000793 · Reverse is refused once a credit issued from the invoice has been used @c10000793 | passed 139 | failed 0 | passed 170 | passed 170 | passed 181 | - | - | - | - | passed 221 | passed 276 | - | passed 151 |
| 10000794 · Deleting a customer that is a default opens Delete Customer, and Cancel keeps it @c10000794 | passed 28 | passed 0 | passed 170 | passed 172 | passed 170 | - | - | - | - | - | - | - | passed 177 |
| 10000795 · Remove As Default Bill To clears both defaults and returns to the Confirmation @c10000795 | passed 38 | passed 0 | passed 216 | passed 199 | passed 199 | - | - | - | - | - | - | - | passed 195 |
| 10000800 · After Remove As Default Bill To, deleting again removes the payer @c10000800 | passed 34 | passed 0 | passed 135 | passed 133 | passed 131 | - | - | - | - | - | - | - | passed 131 |
| 10000802 · A customer that is the Bill To on a work order cannot be deleted @c10000802 | passed 24 | passed 0 | passed 122 | passed 119 | passed 121 | - | - | - | - | - | - | - | passed 117 |
| 10000803 · A customer that is the Bill To on a part sale cannot be deleted @c10000803 | passed 23 | passed 0 | failed 114 | passed 117 | passed 119 | - | - | - | - | - | - | - | passed 115 |
| 10000804 · A payer on a work order gets the work order refusal before Delete Customer @c10000804 | passed 47 | passed 0 | passed 173 | passed 143 | passed 145 | - | - | - | - | - | - | - | passed 141 |
| 10000805 · Without AP/AR Data, Delete Customer has no Remove As Default Bill To @c10000805 | passed 24 | passed 0 | passed 54 | passed 55 | passed 55 | - | - | - | - | - | - | - | passed 54 |
| 10000807 · Changing a work order Bill To adds a Bill To changed entry with both links @c10000807 | passed 35 | passed 0 | passed 68 | timedOut 240 | passed 65 | - | - | passed 35 | - | - | - | - | passed 58 |
| 10000809 · Changing a part sale Bill To adds a Bill To changed entry with both links @c10000809 | passed 21 | passed 0 | passed 32 | timedOut 240 | passed 28 | - | - | passed 22 | - | - | - | - | passed 26 |
| 10000810 · Change Customer that moves the Bill To to the new default adds a log entry @c10000810 | passed 36 | passed 0 | passed 55 | timedOut 240 | passed 52 | - | - | - | - | - | - | - | passed 48 |
| 10000811 · Plain Change Customer on a self-billed work order logs only the customer change @c10000811 | passed 31 | passed 0 | passed 46 | timedOut 240 | passed 50 | - | - | - | - | - | - | - | passed 40 |
| 10000812 · Without Customers View the Bill To changed entry shows the names without links @c10000812 | passed 15 | passed 0 | failed 34 | timedOut 240 | passed 16 | - | - | - | - | - | - | - | passed 16 |
| 10000813 · The asset Work Orders tab lists every owner work orders at this location @c10000813 | failed 42 | failed 0 | passed 119 | passed 73 | passed 72 | - | passed 42 | passed 42 | passed 57 | passed 56 | passed 90 | - | passed 62 |
| 10000816 · The Customer chip lists customers and Bill Tos A to Z and filters by either @c10000816 | passed 48 | passed 0 | passed 39 | passed 40 | passed 36 | - | - | - | - | - | - | - | passed 40 |
| 10000819 · The Customer chip offers search only once it has more than 8 options @c10000819 | passed 66 | passed 0 | passed 79 | passed 76 | passed 78 | - | - | - | - | - | - | - | passed 71 |
| 10000823 · The Customer filter resets when another asset is opened @c10000823 | passed 48 | passed 0 | passed 59 | passed 60 | passed 55 | - | - | - | - | - | - | - | passed 56 |
| 10000824 · Adding Imported to the Status filter disables and clears the Customer filter @c10000824 | passed 37 | passed 0 | passed 49 | passed 53 | passed 49 | - | - | - | - | - | - | - | passed 43 |
| 10000825 · The Bill To column shows even before the rows that bill someone else load @c10000825 | passed 120 | passed 0 | passed 124 | passed 119 | passed 116 | - | - | - | - | - | - | - | passed 115 |
| 10000826 · An internal work order shows no Bill To field, while a billable work order does @c10000826 | failed 48 | - | passed 32 | passed 33 | passed 33 | - | failed 77 | passed 32 | passed 33 | - | - | - | passed 33 |
| 10000827 · No Charge hides the Bill To, and converting back drops the picked payer @c10000827 | failed 54 | - | passed 67 | passed 63 | passed 61 | - | failed 87 | passed 58 | - | - | - | - | passed 64 |
| 10000828 · Converting a No Charge work order back to billable starts from the default @c10000828 | failed 57 | - | passed 68 | passed 67 | passed 67 | - | failed 88 | passed 59 | - | - | - | - | passed 64 |
| 10000829 · Changing to an internal customer removes the Bill To, even one picked by hand @c10000829 | failed 61 | - | passed 59 | passed 48 | passed 54 | - | failed 91 | passed 47 | passed 48 | - | - | - | passed 54 |
| 10000830 · An internal customer is never offered in the Bill To list @c10000830 | passed 18 | - | passed 21 | passed 22 | passed 21 | - | - | - | - | - | - | - | passed 22 |
| 10000831 · Billing a payer does not make a billable work order internal @c10000831 | passed 27 | - | passed 38 | passed 38 | passed 38 | - | - | - | - | - | - | - | passed 38 |
| 10000848 · A bill-to invoice reaches AccountingHub and its AR aging under the payer @c10000848 | passed 97 | passed 0 | passed 143 | passed 121 | passed 135 | - | - | - | - | - | - | - | passed 145 |
| 10000850 · Reverse keeps the AccountingHub reversal and the new invoice arrives as new @c10000850 | passed 168 | passed 0 | passed 248 | passed 241 | passed 234 | - | - | - | - | - | - | - | passed 224 |
| 10000851 · A deposit, invoice and payment reach AccountingHub under the payer's account @c10000851 | passed 117 | passed 0 | passed 189 | passed 160 | passed 159 | - | - | - | - | - | - | - | passed 157 |
| 10000852 · A self-billed invoice reaches AccountingHub on its own customer @c10000852 | passed 90 | passed 0 | passed 143 | passed 138 | passed 136 | - | - | - | - | - | - | - | passed 138 |
| 10000853 · An estimate and invoice billed to a payer use the payer's IBS account and batch @c10000853 | passed 94 | passed 0 | passed 131 | passed 122 | passed 110 | - | - | - | - | - | - | - | passed 122 |
| 10000855 · An invoice to a payer without IBS skips IBS, even if the customer has IBS @c10000855 | passed 155 | passed 0 | passed 205 | passed 196 | passed 188 | - | - | - | - | - | - | - | passed 185 |
| 10000856 · The payer's new IBS number reaches the estimate but not the existing invoice @c10000856 | passed 65 | passed 0 | passed 131 | passed 129 | passed 127 | - | - | - | - | - | - | - | passed 128 |
| 10000858 · The invoice CSV shows the payer's current name and the saved term and customer @c10000858 | passed 62 | passed 0 | passed 102 | passed 112 | passed 102 | - | - | - | - | - | - | - | passed 99 |
| 10000861 · Public API work orders and invoices add the Bill To and keep the customer fields @c10000861 | skipped 0 | passed 0 | passed 27 | passed 29 | passed 26 | - | passed 11 | - | passed 11 | - | - | - | passed 27 |
| 10000864 · Public API lists filter by Bill To and refuse a malformed id @c10000864 | skipped 0 | passed 0 | passed 25 | passed 23 | passed 21 | - | passed 24 | - | - | - | - | - | passed 21 |
| 10000866 · The Public API per-customer invoice list stays by the customer the work was for @c10000866 | skipped 0 | passed 0 | passed 22 | passed 21 | passed 21 | - | passed 21 | - | - | - | - | - | passed 20 |
| 10000868 · The Public API changelog announces the Bill To addition @c10000868 | skipped 0 | passed 0 | passed 0 | passed 0 | passed 0 | - | passed 0 | - | - | - | - | - | passed 0 |
| 10000871 · Public API cannot set a work order Bill To or read a customer saved default @c10000871 | skipped 0 | passed 0 | passed 5 | passed 4 | passed 4 | - | passed 5 | - | - | - | - | - | passed 5 |
| 10000873 · The payer balance matches on its Invoices tab, A/R Aging and statement @c10000873 | passed 66 | passed 0 | passed 90 | failed 16 | passed 87 | - | - | - | - | - | - | - | passed 87 |
| 10000874 · A payer part payment lowers its balance on every screen, not the customer @c10000874 | passed 92 | passed 0 | passed 114 | passed 125 | passed 102 | - | - | - | - | - | - | - | passed 101 |
| 10000875 · A deposit taken under the payer lowers what the payer owes on every screen @c10000875 | passed 93 | passed 0 | passed 195 | passed 215 | passed 200 | - | - | - | - | - | - | - | passed 199 |
| 10000876 · Sales by Customer counts a payer-billed invoice as the work customer sale @c10000876 | passed 49 | passed 0 | passed 55 | passed 51 | passed 48 | - | - | - | - | - | - | - | passed 50 |
| 10000881 · A self-billed customer on Credit Hold is refused an invoice with its own message @c10000881 | passed 0 | passed 0 | passed 0 | passed 55 | passed 53 | - | - | - | - | - | - | - | passed 55 |
| 10000882 · The truck and its history stay with the customer when someone else pays @c10000882 | passed 42 | passed 0 | passed 70 | passed 63 | passed 66 | - | - | - | - | - | - | - | passed 64 |
| 10000883 · Tax follows the customer: a tax-exempt Bill To is still charged tax @c10000883 | passed 62 | - | passed 79 | passed 77 | passed 83 | - | - | - | - | - | - | - | passed 76 |
| 10000884 · Estimate emails still go to the customer contacts when someone else pays @c10000884 | passed 52 | - | passed 65 | passed 68 | passed 61 | - | - | - | - | - | - | - | passed 65 |
| 10000885 · A credit with no invoice stays on the one customer it is added to @c10000885 | passed 39 | - | passed 72 | passed 71 | passed 75 | - | - | - | - | - | - | - | passed 73 |
| 10000886 · The Work Orders list, Board View and Tech View show no Bill To @c10000886 | passed 39 | - | passed 38 | passed 39 | passed 37 | - | - | - | - | - | - | - | passed 38 |
| 10000888 · New Work Order and New Part Sale add no Bill To field, a default still applies @c10000888 | passed 138 | - | passed 151 | passed 157 | passed 148 | - | - | - | - | - | - | - | passed 150 |
| 10000889 · A self-billed work order invoices with one Bill To block and the same totals @c10000889 | passed 53 | - | passed 73 | passed 66 | passed 61 | - | - | - | - | - | - | - | passed 72 |
| 10000904 · At phone width the customer page shows Bill Invoices To, Change and Pays for @c10000904 | passed 0 | passed 0 | passed 0 | passed 71 | passed 70 | - | - | - | - | - | - | passed 71 | passed 73 |
| 10000922 · New Work Order credit prompt (payer-over) @c10000922 | passed 0 | passed 0 | passed 0 | passed 32 | passed 33 | - | - | - | - | - | - | - | passed 31 |
| 10000926 · Modern prints no Remit Payment To box when the location's Remit To is "To this address" (text) @c10000926 | - | - | passed 157 | passed 181 | passed 158 | passed 123 | - | - | - | - | - | - | passed 166 |
| 10000926 · Modern prints the location's own details in Remit Payment To when its Remit To is "To this address" (text) @c10000926 | failed 0 | - | - | - | - | - | - | - | - | - | - | - | - |
| 10001726 · Long and unusual names stay inside the customer card and its two windows @c10001726 | passed 0 | passed 0 | passed 0 | failed 114 | passed 155 | - | - | - | - | - | - | passed 155 | passed 162 |
| 10001729 · New Customer: fields stay put when Address 2 or the list opens @c10001729 | passed 0 | passed 0 | passed 0 | passed 36 | passed 21 | - | - | - | - | - | - | passed 23 | passed 34 |
| 10001733 · Long and unusual names stay inside the Authorizer list and the deposit toast @c10001733 | passed 0 | passed 0 | passed 0 | passed 33 | passed 31 | - | - | - | - | - | - | passed 34 | passed 33 |
| 10001735 · The Credit Hold banner keeps long or unusual payer names inside it @c10001735 | passed 0 | passed 0 | passed 0 | passed 88 | passed 88 | - | - | - | - | - | - | - | passed 88 |
| 10001737 · Design: Long names stay inside the Invoices tab cells and the payment toast @c10001737 | passed 128 | passed 0 | passed 211 | passed 181 | passed 171 | - | - | - | - | - | - | - | passed 177 |
| 10001738 · Design: Long and special-character contact names stay in their send window rows @c10001738 | passed 0 | passed 0 | passed 0 | passed 34 | passed 37 | - | - | - | - | - | - | - | passed 36 |
| 10001739 · Design: Long and special-character names stay inside the Delete Customer windows @c10001739 | passed 29 | passed 0 | passed 127 | passed 125 | passed 131 | - | - | - | - | - | - | - | passed 127 |
| 10001741 · Long and unusual customer names stay inside the Work Order Log Details cell @c10001741 | passed 32 | passed 0 | passed 73 | timedOut 240 | passed 50 | - | - | - | - | - | - | - | passed 50 |
| 10001742 · Design: Long names stay in their asset tab cells and nothing moves sideways @c10001742 | passed 36 | passed 0 | passed 50 | passed 40 | passed 41 | - | - | - | - | - | - | - | passed 40 |
| 10001756 · Invoice CSV export keeps long and unusual customer names whole in their cells @c10001756 | passed 33 | passed 0 | passed 34 | passed 35 | passed 32 | - | - | - | - | - | - | - | passed 33 |
| 10001759 · An invoice keeps its saved customer name and address after a rename (text) @c10001759 | passed 0 | - | passed 150 | passed 156 | passed 140 | - | - | - | - | - | - | - | passed 141 |
| 10001762 · Design: Long and special-character names stay inside their address blocks (text) @c10001762 | failed 0 | - | passed 106 | passed 119 | passed 106 | passed 94 | - | - | - | - | - | - | passed 106 |
| 10005171 · On a part sale, Authorizer lists the customer then the payer contacts @c10005171 | passed 0 | passed 0 | passed 0 | passed 37 | passed 16 | - | - | - | - | - | - | passed 17 | passed 15 |
| 10005172 · A Bill To contact saved as Authorizer prints as the authorizer on the invoice @c10005172 | passed 0 | passed 0 | passed 0 | passed 66 | passed 57 | - | - | - | - | - | - | passed 55 | passed 48 |
| 10005173 · With a deposit held, a contact-only Change Customer goes through @c10005173 | passed 0 | passed 0 | passed 0 | passed 42 | passed 35 | - | - | - | - | - | - | passed 28 | passed 37 |
| 10005174 · Change Customer on a part sale moves a default Bill To to the new default @c10005174 | passed 0 | passed 0 | passed 0 | passed 37 | passed 28 | - | - | - | - | - | - | passed 27 | passed 28 |
| 10005175 · A self-billed invoice keeps one Bill To block after Reverse and Change Customer (text) @c10005175 | passed 0 | - | passed 120 | passed 151 | failed 94 | - | - | - | - | - | - | - | passed 122 |
| 10005177 · The send window and a Billing contact without an email @c10005177 | passed 0 | passed 0 | passed 0 | passed 51 | passed 74 | - | - | - | - | - | - | - | passed 51 |
| 10005178 · A part sale invoice send window ticks the Bill To first contact A to Z @c10005178 | passed 0 | passed 0 | passed 0 | passed 30 | passed 32 | - | - | - | - | - | - | - | passed 29 |
| 10005179 · The send window never shows the customer contacts while it loads @c10005179 | passed 0 | passed 0 | passed 0 | passed 32 | passed 38 | - | - | - | - | - | - | - | passed 34 |
| 10005181 · As a user without the right (noapar) the Reverse warning offers only Close @c10005181 | passed 27 | passed 0 | passed 27 | passed 27 | passed 29 | - | - | - | - | - | - | - | passed 26 |
| 10005182 · As a user without the right (nocustview) the Reverse warning offers only Close @c10005182 | passed 27 | passed 0 | passed 26 | passed 27 | passed 26 | - | - | - | - | - | - | - | passed 27 |
| 10005183 · Sales by Rep credits a payer-billed invoice to the work customer @c10005183 | passed 31 | passed 0 | passed 33 | passed 29 | passed 30 | - | - | - | - | - | - | - | passed 31 |
| 10005184 · Reversing and invoicing a new payer moves the balance off the old payer @c10005184 | passed 165 | failed 0 | passed 230 | passed 220 | passed 223 | - | - | - | - | failed 212 | passed 313 | - | passed 234 |
| 10005185 · A payer with a contact gets the contact refusal before Delete Customer @c10005185 | passed 39 | passed 0 | passed 102 | passed 84 | passed 85 | - | - | - | - | - | - | - | passed 76 |
| 10005186 · Change Customer to a customer with a default adds a Bill To changed entry @c10005186 | passed 32 | passed 0 | passed 68 | timedOut 240 | passed 52 | - | - | - | - | - | - | - | passed 44 |
| 10005187 · Bill Invoices To in Edit Customer never offers an internal customer @c10005187 | passed 18 | - | passed 51 | passed 51 | passed 49 | - | - | - | - | - | - | - | passed 52 |
| 10005195 · Sales reports still name the customer the work was for when someone else pays @c10005195 | passed 96 | - | passed 137 | passed 126 | passed 117 | - | - | - | - | - | - | - | passed 126 |
| 10005311 · Counter Sale is never offered in the Bill Invoices To window @c10005311 | passed 0 | passed 0 | passed 0 | failed 46 | passed 40 | - | - | - | - | - | - | passed 42 | passed 43 |
| 10005312 · Counter Sale Edit Customer window has no Bill Invoices To field @c10005312 | passed 0 | passed 0 | passed 0 | failed 45 | passed 11 | - | - | - | - | - | - | passed 10 | passed 12 |
| 10005313 · The current Bill To keeps its A to Z place in the Bill To list @c10005313 | passed 0 | passed 0 | passed 0 | passed 20 | passed 21 | - | - | - | - | - | - | passed 22 | passed 22 |
| 10005315 · As a user without the right (nosfd) the Invoiced toast shows only Close @c10005315 | passed 0 | passed 0 | passed 0 | passed 17 | passed 15 | - | - | - | - | - | - | passed 15 | passed 16 |
| 10005316 · As a user without the right (noaparcust) the deposit toast shows only Close @c10005316 | passed 0 | passed 0 | passed 0 | passed 13 | passed 12 | - | - | - | - | - | - | passed 13 | passed 13 |
| 10005317 · An invoiced self-billed work order has no Change Customer; after Reverse it moves and bills the new customer @c10005317 | passed 0 | passed 0 | passed 0 | passed 128 | passed 139 | - | - | - | - | - | - | passed 124 | passed 127 |
| 10005318 · Change Customer: self-billed → new customer with no default ⇒ This customer @c10005318 | passed 0 | passed 0 | passed 0 | passed 119 | passed 41 | - | - | - | - | - | - | passed 33 | passed 35 |
| 10005319 · Change Customer: old default → new customer with no default ⇒ This customer @c10005319 | passed 0 | passed 0 | passed 0 | passed 53 | passed 33 | - | - | - | - | - | - | passed 34 | passed 32 |
| 10005320 · Change Customer: changing to the customer that was the picked Bill To ⇒ This customer @c10005320 | passed 0 | passed 0 | passed 0 | passed 48 | passed 37 | - | - | - | - | - | - | passed 33 | passed 36 |
| 10005321 · With a deposit held, Change Customer is refused when the Bill To would change @c10005321 | passed 0 | passed 0 | passed 0 | passed 51 | passed 50 | - | - | - | - | - | - | passed 46 | passed 40 |
| 10005322 · Invoiced work order: reverse, Change Customer, invoice again (S6-14) @c10005322 | passed 0 | passed 0 | passed 0 | passed 173 | passed 117 | - | - | - | - | - | - | passed 110 | passed 115 |
| 10005323 · Change Customer on a part sale keeps a Bill To picked on purpose @c10005323 | passed 0 | passed 0 | passed 0 | passed 38 | passed 29 | - | - | - | - | - | - | passed 25 | passed 25 |
| 10005324 · On the legacy design the invoice Bill To block prints no phone @c10005324 | passed 0 | passed 0 | passed 0 | passed 93 | passed 64 | - | - | - | - | - | - | - | passed 53 |
| 10005325 · Invoiced and billed to a payer: no banner for the customer own Credit Hold @c10005325 | passed 0 | passed 0 | passed 0 | passed 54 | passed 56 | - | - | - | - | - | - | - | passed 55 |
| 10005328 · New Part Sale shows no prompt when the default Bill To is on Credit Hold @c10005328 | passed 0 | passed 0 | passed 0 | passed 104 | passed 99 | - | - | - | - | - | - | - | passed 102 |
| 10005329 · Create Invoice on an old page bills the Bill To picked in another tab @c10005329 | passed 0 | passed 0 | passed 0 | passed 113 | passed 113 | - | - | - | - | - | - | - | passed 107 |
| 10005330 · Create Invoice on an old page invoices the work order current customer @c10005330 | passed 0 | passed 0 | passed 0 | passed 92 | passed 106 | - | - | - | - | - | - | - | passed 100 |
| 10005331 · Invoiced work order: the Over Limit badge describes its payer; after Reverse and Change Customer it describes the new payer @c10005331 | passed 0 | passed 0 | passed 0 | passed 120 | passed 126 | - | - | - | - | - | - | - | passed 114 |
| 10005332 · The asset Invoices tab names the customer the work was for, not the payer @c10005332 | passed 30 | passed 0 | passed 30 | passed 28 | passed 29 | - | - | - | - | - | - | - | passed 30 |
| 10005333 · Legacy invoice billed to someone else prints Customer, Bill To, Remit (text) @c10005333 | passed 0 | - | passed 36 | passed 39 | passed 35 | - | - | - | - | - | - | - | passed 34 |
| 10005334 · Legacy estimate billed to someone else prints Customer, Bill To, Remit (text) @c10005334 | passed 0 | - | passed 26 | passed 33 | passed 27 | - | - | - | - | - | - | - | passed 27 |
| 10005335 · An estimate Customer block shows the customer current address (text) @c10005335 | passed 0 | - | passed 59 | passed 92 | passed 66 | - | - | - | - | - | - | - | passed 69 |
| 10005336 · Legacy part sale invoice with a vehicle prints the three address blocks (text) @c10005336 | passed 0 | - | passed 30 | passed 37 | passed 31 | - | - | - | - | - | - | - | passed 29 |
| 10005337 · Legacy part sale invoice without a vehicle prints the three address blocks (text) @c10005337 | passed 0 | - | passed 29 | passed 32 | passed 35 | - | - | - | - | - | - | - | passed 30 |
| 10005338 · On legacy a Customer block moves no existing block and Remit stays in place (text) @c10005338 | passed 0 | - | passed 67 | passed 75 | passed 64 | - | - | - | - | - | - | - | passed 63 |
| 10005340 · Reverse removes an invoice whose credit was never used, and voids the credit @c10005340 | passed 84 | passed 0 | passed 171 | passed 160 | passed 173 | - | - | - | - | - | - | - | passed 165 |
| 10005341 · Self-billed invoiced work order: after Reverse and Change Customer, a payment lands on the new customer @c10005341 | passed 150 | failed 0 | passed 252 | passed 235 | passed 250 | - | - | - | - | failed 173 | passed 319 | - | passed 227 |
| 10005342 · Picking the current Bill To again adds no Bill To changed entry @c10005342 | passed 39 | passed 0 | passed 67 | timedOut 240 | failed 1 | - | - | - | - | - | - | - | passed 50 |
| 10005343 · Invoiced bill-to work order: after Reverse, Change Customer logs its Bill To change @c10005343 | passed 127 | passed 0 | passed 213 | timedOut 240 | passed 197 | - | - | - | - | - | - | - | passed 179 |
| 10005344 · The Customer filter is not remembered when you come back to the same asset @c10005344 | passed 38 | passed 0 | passed 44 | passed 55 | passed 48 | - | - | - | - | - | - | - | passed 46 |
| 10005349 · A work order created through the Public API starts billed to the saved default @c10005349 | skipped 0 | passed 0 | passed 12 | passed 13 | passed 11 | - | failed 65 | failed 65 | passed 13 | - | - | - | passed 13 |
| 10005350 · The Public API accepts a Bill To contact as authorizer and refuses others @c10005350 | skipped 0 | passed 0 | passed 5 | passed 5 | passed 5 | - | passed 21 | - | - | - | - | - | passed 5 |
| 10005352 · The Customers list, asset Invoices tab and a contact page load with Bill To data @c10005352 | passed 41 | - | passed 44 | passed 46 | passed 49 | - | - | - | - | - | - | - | failed 30 |
| 10005353 · Sales by Representative names the customer the work was for when another pays @c10005353 | passed 55 | - | passed 96 | passed 83 | passed 67 | - | - | - | - | - | - | - | passed 103 |
| 10005472 · A current Bill To outside the first 50 matches is listed second @c10005472 | passed 0 | passed 0 | passed 0 | passed 73 | passed 69 | - | - | - | - | - | - | passed 60 | passed 59 |
| 10005473 · A long Bill To name ends in "..." (steps 1–2; the hover step is manual) @c10005473 | passed 0 | passed 0 | passed 0 | passed 11 | passed 11 | - | - | - | - | - | - | passed 12 | passed 12 |
| 10005474 · On a phone, tapping a long Bill To name shows the full name @c10005474 | passed 0 | passed 0 | passed 0 | passed 15 | passed 15 | - | - | - | - | - | - | failed 34 | passed 14 |
| 10005475 · A part sale Credit Hold badge describes its payer @c10005475 | passed 0 | passed 0 | passed 0 | passed 36 | passed 38 | - | - | - | - | - | - | - | passed 31 |
| 10005476 · A part sale Over Limit badge measures its payer @c10005476 | passed 0 | passed 0 | passed 0 | passed 40 | passed 35 | - | - | - | - | - | - | - | passed 37 |
| 10005480 · As a user without the right (noapar) the Reverse warning offers only Close @c10005480 | passed 29 | passed 0 | passed 28 | passed 28 | passed 31 | - | - | - | - | - | - | - | passed 28 |
| 10005481 · Reverse with a deposit and a payment applied shows the paid warning and opens the payer Payments @c10005481 | passed 36 | passed 0 | passed 75 | passed 45 | passed 46 | - | - | - | - | - | - | - | passed 55 |
| 10005909 · Deleting the payment that applied a deposit keeps the deposit on the payer @c10005909 | passed 151 | passed 0 | passed 201 | passed 224 | passed 202 | - | - | - | - | - | - | - | passed 197 |
| 10005910 · Delete Customer names the first three dependents A to Z and how many more @c10005910 | passed 25 | passed 0 | passed 91 | passed 91 | passed 93 | - | - | - | - | - | - | - | passed 92 |
| 10005911 · Making a payer internal is refused while it is another customer's default @c10005911 | passed 26 | - | passed 91 | passed 90 | passed 89 | - | - | - | - | - | - | - | passed 90 |
| 10005912 · Making a payer internal is refused while it bills an open work order @c10005912 | passed 28 | - | passed 58 | passed 59 | passed 59 | - | - | - | - | - | - | - | passed 58 |
| 10005913 · Putting a payer on Credit Hold in Edit Customer shows no warning @c10005913 | passed 0 | passed 0 | passed 0 | passed 61 | passed 65 | - | - | - | - | - | - | - | passed 62 |
| 10005914 · Moving a payer to Credit Hold with Move Customers shows no warning @c10005914 | passed 0 | passed 0 | passed 0 | passed 51 | passed 53 | - | - | - | - | - | - | - | passed 49 |
| 10005922 · Delete Customer names all three dependents A to Z @c10005922 | passed 20 | passed 0 | passed 86 | passed 87 | passed 87 | - | - | - | - | - | - | - | passed 85 |
| 10005923 · Making a payer internal is refused while it bills an open part sale @c10005923 | passed 25 | - | passed 56 | passed 58 | passed 56 | - | - | - | - | - | - | - | passed 59 |
| 10005924 · A payer billed only on an invoiced work order can be made internal @c10005924 | passed 33 | - | passed 64 | passed 73 | passed 66 | - | - | - | - | - | - | - | passed 65 |
| 10005939 · New Work Order credit prompt (self-hold) @c10005939 | passed 0 | passed 0 | passed 0 | passed 24 | passed 27 | - | - | - | - | - | - | - | passed 24 |
| 10005940 · New Work Order credit prompt (self-hold-default-ok) @c10005940 | passed 0 | passed 0 | passed 0 | failed 41 | passed 21 | - | - | - | - | - | - | - | passed 20 |
| 10005941 · New Work Order credit prompt (self-over) @c10005941 | passed 0 | passed 0 | passed 0 | passed 46 | passed 31 | - | - | - | - | - | - | - | passed 31 |
| 10005942 · New Work Order credit prompt (self-over-default-ok) @c10005942 | passed 0 | passed 0 | passed 0 | passed 28 | passed 27 | - | - | - | - | - | - | - | passed 28 |
| 10005943 · Invoiced bill-to work order: after Reverse and Change Customer, a payment lands on the new payer @c10005943 | passed 153 | passed 0 | passed 318 | passed 299 | passed 316 | - | - | - | - | - | - | - | passed 291 |
| 10005955 · With a deposit held, Change Customer to an internal customer is refused @c10005955 | passed 0 | passed 0 | passed 0 | passed 57 | passed 47 | - | - | - | - | - | - | passed 40 | passed 47 |
| 10006523 · The work order is priced on the customer's tier, never the Bill To's @c10006523 | passed 0 | passed 0 | passed 0 | passed 213 | passed 203 | - | - | passed 125 | - | - | - | - | passed 183 |
