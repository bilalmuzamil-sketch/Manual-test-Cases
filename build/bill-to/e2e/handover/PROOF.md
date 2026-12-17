# Hand-over proof — Bill To suite on Staging (111 tests)

Updated 2026-12-17 22:56 UTC from passes: fix1, fix2, fix3, fix4, fix5, fix6, h1b. Each pass = the whole hand-over set (`playwright.handover.config.ts`), one worker, no retries; `headed` runs with the browser on screen (Xvfb).

- **fix1**: 12 passed
- **fix2**: 5 failed, 8 passed
- **fix3**: 1 failed, 10 passed
- **fix4**: 5 passed
- **fix5**: 3 failed, 2 passed, 1 timedOut
- **fix6**: 6 passed
- **h1b**: 6 failed, 83 passed, 7 skipped

## Failed in at least one pass (11)

| Test | File | fix1 | fix2 | fix3 | fix4 | fix5 | fix6 | h1b | First error |
|---|---|---|---|---|---|---|---|---|---|
| 10000728 · Invoiced work order: reverse, Change Customer, invoice again (S6-6) @c10000728 | 06-change-customer.spec.ts | - | - | - | - | timedOut | passed | - | Test timeout of 240000ms exceeded. |
| 10000732 · Changing the Bill To does not change the work order total @c10000732 | 07-invoicing-to-the-bill-to.spec.ts | - | - | - | - | failed | passed | - | Error: expect(received).toContain(expected) // indexOf |
| 10000786 · Reverse removes the invoice and reopens the work order to Complete @c10000786 | 11-reverse-and-invoice-again.spec.ts | - | passed | passed | - | - | - | failed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000813 · The asset Work Orders tab lists every owner work orders at this location @c10000813 | 14-asset-work-orders-tab.spec.ts | - | passed | passed | passed | passed | passed | failed | Error: expect(received).toContain(expected) // indexOf |
| 10000826 · An internal work order shows no Bill To field, while a billable work order does @c10000826 | 23-internal-and-no-charge.spec.ts | - | failed | passed | passed | - | - | failed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000827 · No Charge hides the Bill To, and converting back drops the picked payer @c10000827 | 23-internal-and-no-charge.spec.ts | - | failed | passed | - | - | - | failed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000828 · Converting a No Charge work order back to billable starts from the default @c10000828 | 23-internal-and-no-charge.spec.ts | - | failed | passed | - | - | - | failed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10000829 · Changing to an internal customer removes the Bill To, even one picked by hand @c10000829 | 23-internal-and-no-charge.spec.ts | - | failed | passed | passed | - | - | failed | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |
| 10005184 · Reversing and invoicing a new payer moves the balance off the old payer @c10005184 | 20-totals-and-balances.spec.ts | - | - | - | - | failed | passed | passed | Error: expect(locator).toContainText(expected) failed |
| 10005341 · Self-billed invoiced work order: after Reverse and Change Customer, a payment lands on the new customer @c10005341 | 10-receivables.spec.ts | - | - | - | - | failed | passed | passed | TimeoutError: locator.click: Timeout 60000ms exceeded. |
| 10005349 · A work order created through the Public API starts billed to the saved default @c10005349 | 19-public-api.spec.ts | - | failed | failed | passed | - | - | skipped | TimeoutError: locator.waitFor: Timeout 30000ms exceeded. |

## Every test

| Test | fix1 (s) | fix2 (s) | fix3 (s) | fix4 (s) | fix5 (s) | fix6 (s) | h1b (s) |
|---|---|---|---|---|---|---|---|
| 10000682 · In history mode the Bill To is read-only with no lock message @c10000682 | passed 100 | - | - | - | - | - | - |
| 10000689 · A new Bill To clears a payer contact as Authorizer but keeps the customer contact @c10000689 | passed 55 | - | passed 70 | - | - | - | - |
| 10000727 · Invoiced work order: reverse, Change Customer, invoice again (S6-16) @c10000727 | passed 85 | - | - | - | - | - | - |
| 10000728 · Invoiced work order: reverse, Change Customer, invoice again (S6-6) @c10000728 | - | - | - | - | timedOut 240 | passed 217 | - |
| 10000732 · Changing the Bill To does not change the work order total @c10000732 | - | - | - | - | failed 64 | passed 62 | - |
| 10000753 · An invoice billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000753 | passed 35 | - | - | - | - | - | - |
| 10000755 · An estimate billed to someone else prints Customer, Bill To and Remit boxes (text) @c10000755 | passed 25 | - | - | - | - | - | - |
| 10000762 · A part sale invoice with a vehicle prints Customer, Bill To and Remit boxes (text) @c10000762 | passed 30 | - | - | - | - | - | - |
| 10000763 · A part sale invoice without a vehicle prints Customer, Bill To and Remit boxes (text) @c10000763 | passed 29 | - | - | - | - | - | - |
| 10000764 · A batch invoice gives only the invoice billed to someone else a Customer block (text) @c10000764 | passed 79 | - | - | - | - | - | - |
| 10000766 · A self-billed invoice keeps one joined Bill To and Remit box (text) @c10000766 | passed 63 | - | - | - | - | - | - |
| 10000770 · Extra recipients and For Customer attachments are sent only when chosen (window and send) @c10000770 | passed 38 | - | - | - | - | - | - |
| 10000774 · An invoice billed to the payer sits on the payer tab, A/R Aging and statement @c10000774 | - | - | - | - | - | - | passed 63 |
| 10000777 · A deposit lands on the account of the Bill To at the time it is taken @c10000777 | - | - | - | - | - | - | passed 49 |
| 10000778 · A credit for a returned part on a part sale goes to the Bill To @c10000778 | - | - | - | - | - | - | passed 99 |
| 10000779 · One payment from the payer settles its invoices for two different customers @c10000779 | - | - | - | - | - | - | passed 44 |
| 10000780 · Paying an invoice that moved to another payer is refused with an error toast @c10000780 | - | - | - | - | - | - | passed 92 |
| 10000781 · The payer Invoices tab Customer column keeps the name saved on the invoice @c10000781 | - | - | - | - | - | - | passed 51 |
| 10000782 · No Customer column on an Invoices tab with no invoice billed for someone else @c10000782 | - | - | - | - | - | - | passed 37 |
| 10000784 · A credit on an invoice billed to the payer leaves Sales By Customer as today and never counts against the payer @c10000784 | - | - | - | - | - | - | passed 94 |
| 10000786 · Reverse removes the invoice and reopens the work order to Complete @c10000786 | - | passed 105 | passed 89 | - | - | - | failed 82 |
| 10000787 · After Reverse the Bill To unlocks and invoicing again bills the new payer @c10000787 | - | - | - | - | - | - | passed 128 |
| 10000789 · Reverse on a paid self-billed invoice shows the paid warning and Open Payments @c10000789 | - | - | - | - | - | - | passed 34 |
| 10000790 · Reverse on a partly paid bill-to invoice names the payer with Open Payments @c10000790 | - | - | - | - | - | - | passed 142 |
| 10000791 · A deposit under the wrong payer is reversed and taken again under the new one @c10000791 | - | - | - | - | - | - | passed 113 |
| 10000792 · Reverse with only a deposit applied warns and opens the payer Payments @c10000792 | - | - | - | - | - | - | passed 41 |
| 10000793 · Reverse is refused once a credit issued from the invoice has been used @c10000793 | - | - | - | - | passed 221 | passed 276 | passed 139 |
| 10000794 · Deleting a customer that is a default opens Delete Customer, and Cancel keeps it @c10000794 | - | - | - | - | - | - | passed 28 |
| 10000795 · Remove As Default Bill To clears both defaults and returns to the Confirmation @c10000795 | - | - | - | - | - | - | passed 38 |
| 10000800 · After Remove As Default Bill To, deleting again removes the payer @c10000800 | - | - | - | - | - | - | passed 34 |
| 10000802 · A customer that is the Bill To on a work order cannot be deleted @c10000802 | - | - | - | - | - | - | passed 24 |
| 10000803 · A customer that is the Bill To on a part sale cannot be deleted @c10000803 | - | - | - | - | - | - | passed 23 |
| 10000804 · A payer on a work order gets the work order refusal before Delete Customer @c10000804 | - | - | - | - | - | - | passed 47 |
| 10000805 · Without AP/AR Data, Delete Customer has no Remove As Default Bill To @c10000805 | - | - | - | - | - | - | passed 24 |
| 10000807 · Changing a work order Bill To adds a Bill To changed entry with both links @c10000807 | - | - | passed 35 | - | - | - | passed 35 |
| 10000809 · Changing a part sale Bill To adds a Bill To changed entry with both links @c10000809 | - | - | passed 22 | - | - | - | passed 21 |
| 10000810 · Change Customer that moves the Bill To to the new default adds a log entry @c10000810 | - | - | - | - | - | - | passed 36 |
| 10000811 · Plain Change Customer on a self-billed work order logs only the customer change @c10000811 | - | - | - | - | - | - | passed 31 |
| 10000812 · Without Customers View the Bill To changed entry shows the names without links @c10000812 | - | - | - | - | - | - | passed 15 |
| 10000813 · The asset Work Orders tab lists every owner work orders at this location @c10000813 | - | passed 42 | passed 42 | passed 57 | passed 56 | passed 90 | failed 42 |
| 10000816 · The Customer chip lists customers and Bill Tos A to Z and filters by either @c10000816 | - | - | - | - | - | - | passed 48 |
| 10000819 · The Customer chip offers search only once it has more than 8 options @c10000819 | - | - | - | - | - | - | passed 66 |
| 10000823 · The Customer filter resets when another asset is opened @c10000823 | - | - | - | - | - | - | passed 48 |
| 10000824 · Adding Imported to the Status filter disables and clears the Customer filter @c10000824 | - | - | - | - | - | - | passed 37 |
| 10000825 · The Bill To column shows even before the rows that bill someone else load @c10000825 | - | - | - | - | - | - | passed 120 |
| 10000826 · An internal work order shows no Bill To field, while a billable work order does @c10000826 | - | failed 77 | passed 32 | passed 33 | - | - | failed 48 |
| 10000827 · No Charge hides the Bill To, and converting back drops the picked payer @c10000827 | - | failed 87 | passed 58 | - | - | - | failed 54 |
| 10000828 · Converting a No Charge work order back to billable starts from the default @c10000828 | - | failed 88 | passed 59 | - | - | - | failed 57 |
| 10000829 · Changing to an internal customer removes the Bill To, even one picked by hand @c10000829 | - | failed 91 | passed 47 | passed 48 | - | - | failed 61 |
| 10000830 · An internal customer is never offered in the Bill To list @c10000830 | - | - | - | - | - | - | passed 18 |
| 10000831 · Billing a payer does not make a billable work order internal @c10000831 | - | - | - | - | - | - | passed 27 |
| 10000848 · A bill-to invoice reaches AccountingHub and its AR aging under the payer @c10000848 | - | - | - | - | - | - | passed 97 |
| 10000850 · Reverse keeps the AccountingHub reversal and the new invoice arrives as new @c10000850 | - | - | - | - | - | - | passed 168 |
| 10000851 · A deposit, invoice and payment reach AccountingHub under the payer's account @c10000851 | - | - | - | - | - | - | passed 117 |
| 10000852 · A self-billed invoice reaches AccountingHub on its own customer @c10000852 | - | - | - | - | - | - | passed 90 |
| 10000853 · An estimate and invoice billed to a payer use the payer's IBS account and batch @c10000853 | - | - | - | - | - | - | passed 94 |
| 10000855 · An invoice to a payer without IBS skips IBS, even if the customer has IBS @c10000855 | - | - | - | - | - | - | passed 155 |
| 10000856 · The payer's new IBS number reaches the estimate but not the existing invoice @c10000856 | - | - | - | - | - | - | passed 65 |
| 10000858 · The invoice CSV shows the payer's current name and the saved term and customer @c10000858 | - | - | - | - | - | - | passed 62 |
| 10000861 · Public API work orders and invoices add the Bill To and keep the customer fields @c10000861 | - | passed 11 | - | passed 11 | - | - | skipped 0 |
| 10000864 · Public API lists filter by Bill To and refuse a malformed id @c10000864 | - | passed 24 | - | - | - | - | skipped 0 |
| 10000866 · The Public API per-customer invoice list stays by the customer the work was for @c10000866 | - | passed 21 | - | - | - | - | skipped 0 |
| 10000868 · The Public API changelog announces the Bill To addition @c10000868 | - | passed 0 | - | - | - | - | skipped 0 |
| 10000871 · Public API cannot set a work order Bill To or read a customer saved default @c10000871 | - | passed 5 | - | - | - | - | skipped 0 |
| 10000873 · The payer balance matches on its Invoices tab, A/R Aging and statement @c10000873 | - | - | - | - | - | - | passed 66 |
| 10000874 · A payer part payment lowers its balance on every screen, not the customer @c10000874 | - | - | - | - | - | - | passed 92 |
| 10000875 · A deposit taken under the payer lowers what the payer owes on every screen @c10000875 | - | - | - | - | - | - | passed 93 |
| 10000876 · Sales by Customer counts a payer-billed invoice as the work customer sale @c10000876 | - | - | - | - | - | - | passed 49 |
| 10000882 · The truck and its history stay with the customer when someone else pays @c10000882 | - | - | - | - | - | - | passed 42 |
| 10000883 · Tax follows the customer: a tax-exempt Bill To is still charged tax @c10000883 | - | - | - | - | - | - | passed 62 |
| 10000884 · Estimate emails still go to the customer contacts when someone else pays @c10000884 | - | - | - | - | - | - | passed 52 |
| 10000885 · A credit with no invoice stays on the one customer it is added to @c10000885 | - | - | - | - | - | - | passed 39 |
| 10000886 · The Work Orders list, Board View and Tech View show no Bill To @c10000886 | - | - | - | - | - | - | passed 39 |
| 10000888 · New Work Order and New Part Sale add no Bill To field, a default still applies @c10000888 | - | - | - | - | - | - | passed 138 |
| 10000889 · A self-billed work order invoices with one Bill To block and the same totals @c10000889 | - | - | - | - | - | - | passed 53 |
| 10000926 · Modern prints no Remit Payment To box when the location's Remit To is "To this address" (text) @c10000926 | passed 123 | - | - | - | - | - | - |
| 10001737 · Design: Long names stay inside the Invoices tab cells and the payment toast @c10001737 | - | - | - | - | - | - | passed 128 |
| 10001739 · Design: Long and special-character names stay inside the Delete Customer windows @c10001739 | - | - | - | - | - | - | passed 29 |
| 10001741 · Long and unusual customer names stay inside the Work Order Log Details cell @c10001741 | - | - | - | - | - | - | passed 32 |
| 10001742 · Design: Long names stay in their asset tab cells and nothing moves sideways @c10001742 | - | - | - | - | - | - | passed 36 |
| 10001756 · Invoice CSV export keeps long and unusual customer names whole in their cells @c10001756 | - | - | - | - | - | - | passed 33 |
| 10001762 · Design: Long and special-character names stay inside their address blocks (text) @c10001762 | passed 94 | - | - | - | - | - | - |
| 10005181 · As a user without the right (noapar) the Reverse warning offers only Close @c10005181 | - | - | - | - | - | - | passed 27 |
| 10005182 · As a user without the right (nocustview) the Reverse warning offers only Close @c10005182 | - | - | - | - | - | - | passed 27 |
| 10005183 · Sales by Rep credits a payer-billed invoice to the work customer @c10005183 | - | - | - | - | - | - | passed 31 |
| 10005184 · Reversing and invoicing a new payer moves the balance off the old payer @c10005184 | - | - | - | - | failed 212 | passed 313 | passed 165 |
| 10005185 · A payer with a contact gets the contact refusal before Delete Customer @c10005185 | - | - | - | - | - | - | passed 39 |
| 10005186 · Change Customer to a customer with a default adds a Bill To changed entry @c10005186 | - | - | - | - | - | - | passed 32 |
| 10005187 · Bill Invoices To in Edit Customer never offers an internal customer @c10005187 | - | - | - | - | - | - | passed 18 |
| 10005195 · Sales reports still name the customer the work was for when someone else pays @c10005195 | - | - | - | - | - | - | passed 96 |
| 10005332 · The asset Invoices tab names the customer the work was for, not the payer @c10005332 | - | - | - | - | - | - | passed 30 |
| 10005340 · Reverse removes an invoice whose credit was never used, and voids the credit @c10005340 | - | - | - | - | - | - | passed 84 |
| 10005341 · Self-billed invoiced work order: after Reverse and Change Customer, a payment lands on the new customer @c10005341 | - | - | - | - | failed 173 | passed 319 | passed 150 |
| 10005342 · Picking the current Bill To again adds no Bill To changed entry @c10005342 | - | - | - | - | - | - | passed 39 |
| 10005343 · Invoiced bill-to work order: after Reverse, Change Customer logs its Bill To change @c10005343 | - | - | - | - | - | - | passed 127 |
| 10005344 · The Customer filter is not remembered when you come back to the same asset @c10005344 | - | - | - | - | - | - | passed 38 |
| 10005349 · A work order created through the Public API starts billed to the saved default @c10005349 | - | failed 65 | failed 65 | passed 13 | - | - | skipped 0 |
| 10005350 · The Public API accepts a Bill To contact as authorizer and refuses others @c10005350 | - | passed 21 | - | - | - | - | skipped 0 |
| 10005352 · The Customers list, asset Invoices tab and a contact page load with Bill To data @c10005352 | - | - | - | - | - | - | passed 41 |
| 10005353 · Sales by Representative names the customer the work was for when another pays @c10005353 | - | - | - | - | - | - | passed 55 |
| 10005480 · As a user without the right (noapar) the Reverse warning offers only Close @c10005480 | - | - | - | - | - | - | passed 29 |
| 10005481 · Reverse with a deposit and a payment applied shows the paid warning and opens the payer Payments @c10005481 | - | - | - | - | - | - | passed 36 |
| 10005909 · Deleting the payment that applied a deposit keeps the deposit on the payer @c10005909 | - | - | - | - | - | - | passed 151 |
| 10005910 · Delete Customer names the first three dependents A to Z and how many more @c10005910 | - | - | - | - | - | - | passed 25 |
| 10005911 · Making a payer internal is refused while it is another customer's default @c10005911 | - | - | - | - | - | - | passed 26 |
| 10005912 · Making a payer internal is refused while it bills an open work order @c10005912 | - | - | - | - | - | - | passed 28 |
| 10005922 · Delete Customer names all three dependents A to Z @c10005922 | - | - | - | - | - | - | passed 20 |
| 10005923 · Making a payer internal is refused while it bills an open part sale @c10005923 | - | - | - | - | - | - | passed 25 |
| 10005924 · A payer billed only on an invoiced work order can be made internal @c10005924 | - | - | - | - | - | - | passed 33 |
| 10005943 · Invoiced bill-to work order: after Reverse and Change Customer, a payment lands on the new payer @c10005943 | - | - | - | - | - | - | passed 153 |
| 10006523 · The work order is priced on the customer's tier, never the Bill To's @c10006523 | - | - | passed 125 | - | - | - | - |
