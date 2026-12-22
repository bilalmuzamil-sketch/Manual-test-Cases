# SV-14207 Customer Portal: terminal invoice payment returns 500 "Unable to create terminal payment" for a refused invoice | Bug | Ready for Production | parent SV-12289 | created 2026-12-15T01:27:51.482-0500 | updated 2026-12-17T03:59:14.871-0500
## Context

`POST /terminal/payments` (`TerminalPaymentController::create`) has no specific catch for:

* `InvoiceNotPayableException` (invoice not found, not payable, or not the payer);
* `CrossLocationBatchException`;
* the "different payers" `InvalidArgumentException`.

These fall into the general `\Exception` catch. That returns **500** "Unable to create terminal payment. Please try again." and logs an error with a stack trace. Staff get a "try again" message that will never work, and normal refusals show up as server errors.

The terminal preview (`TerminalPreviewController:79-84`) and Pay several (`BatchCheckoutController:52-58`, `:100-106`) already map the same exceptions to 400 and 422. This existed before SV-12318. Found during SV-12318 (PR #538).

## Steps to reproduce (Stripe test mode)

**Setup:**

* A shop with Shop Pay connected and Point of Sale on.
* A card reader added. Stripe's simulated reader, registration code `simulated-wpe`, works.
* A shop admin with Point of Sale access.
* An unpaid invoice that a portal contact can pay online.

1. As the shop admin, open the unpaid invoice and choose to pay it on the terminal. Go as far as the reader step, but **don't** click **Send to Terminal** yet.
2. In another browser, as the portal contact, pay the same invoice in full with **Pay Now**.
3. Back as the shop admin, click **Send to Terminal**.

    * **Actual:** "Unable to create terminal payment. Please try again." The response is **500**, and the log shows an ERROR `Failed to create terminal payment intent` with a stack trace.
    * **Expected:** a 4xx response with the real reason (for example 400 "Invoice not found."), the same as the terminal preview returns. No PaymentIntent is created, which is already the case.
    
4. Other ways to reproduce:

    * Send `POST /terminal/payments` with an `invoice_ids` entry from another shop.
    * Send invoices with different payers (Bill To) in one terminal payment.
    * Both also return 500 instead of 400 or 422.
    

## Scope

### Backend

* \[ \] `app/Http/Controllers/Terminal/TerminalPaymentController.php:68-90`, `create()`: add catches matching `TerminalPreviewController.php:79-84`:

    * `InvoiceNotPayableException` → 400;
    * `PaymentAlreadyPendingException` → 409, if it can come out of this path;
    * `CrossLocationBatchException|\InvalidArgumentException` → 422.
    

    Put them before the general `\Exception` catch.


* \[ \] Optional: `app/Services/Stripe/InvoicePaymentService.php:44,48,55,103,127`. "Already paid", "not available" and "fully paid" throw a plain `\Exception`, so they also come back as 500 and are logged as `terminal_failed`. Throwing typed exceptions (for example the existing `PaymentAlreadyCompletedException`) would let them return 409 or 422 and be logged as `terminal_refused`.

### Tests

* \[ \] Update the existing "another shop's invoice" HTTP test in `tests/Feature/BillTo/BillToInvoicePortalTest.php` to expect 400 and keep the `terminal_refused` assertion.
* \[ \] Different payers → 422; cross-location → 422; already paid → 4xx.
* \[ \] A real Stripe failure still returns 500.

## Acceptance Criteria

1. Refusals of terminal invoice payments return 4xx with a message staff can act on, never 500.
2. Only real failures (Stripe or core errors) return 500 and log at error level.
3. The activity-log entries `terminal_refused` and `terminal_failed` stay correct.


--- comment 2026-12-17T01:12:50.775-0500 Bilal Muzamil
**→ QA Status: Passed** (checks 1, 2 and 3)

Tested on Staging [https://app.staging.shopview.com](https://app.staging.shopview.com) (build v26.50.2-a88001a, location Staging Lethbridge - 4310) and its customer portal [https://staging.portal.shopview.com](https://staging.portal.shopview.com), Stripe test mode with the simulated reader (registration code simulated-wpe), 17 Dec 2026, 05:59–06:01 UTC, following the steps in the ticket.

1. The ticket's main case. As the shop admin, unpaid invoice S3-44431 (CAD $30.00, customer ZZ BT-STG Portal A) was opened for a terminal payment up to the reader step, without pressing Send to Terminal (picture 1). In another browser the portal contact paid the same invoice in full with Pay Now (pictures 2 and 3: the portal's Payments list shows S3-44431 Succeeded, $31.29 = $30.00 + card fee; ShopView shows it Paid, balance 0). Back as the shop admin, Send to Terminal was pressed. **Actual:** the window shows "Payment failed — Invoice is not payable." and the answer is 400 with the message "Invoice is not payable." — a refusal with the real reason, no longer the 500 "Unable to create terminal payment. Please try again." (picture 4). No terminal payment was taken: the portal's Payments list shows only the contact's card payment for S3-44431 (picture 3). **(PASSED)**

**Picture 1 · Staff stop at the reader step, Send to Terminal not pressed yet**

![](blob:https://media.staging.atl-paas.net/?type=file&localId=feb5d5eda869&id=8fd8cc75-b25c-4bb6-a3c0-ceddcd12174f&&collection=&height=1084&occurrenceKey=null&width=1962&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)
**Picture 2 · The portal contact opens the same unpaid invoice and pays it with Pay Now**…
--- comment 2026-12-17T01:22:04.292-0500 Bilal Muzamil
**→ QA Status: Blocked** (checks 4 and 5)

Checks 1, 2 and 3 have passed QA and are recorded in the comment below. Checks 4 and 5 are acceptance criteria 2 and 3 of this ticket. They happen only inside the server (its error log and its activity log), and no screen in ShopView or the customer portal shows them, so QA cannot see them. The ticket stays Blocked until the information below is given.

Tested on Staging [https://app.staging.shopview.com](https://app.staging.shopview.com) (build v26.50.2-a88001a, location Staging Lethbridge - 4310) and its customer portal [https://staging.portal.shopview.com](https://staging.portal.shopview.com), Stripe test mode with the simulated reader (registration code simulated-wpe), 17 Dec 2026, 05:59–06:01 UTC, following the steps in the ticket.

4. Acceptance criterion 2: "Only real failures (Stripe or core errors) return 500 and log at error level." A real Stripe failure cannot be caused from the screen in test mode. **(BLOCKED, needs developer confirmation)**
5. Acceptance criterion 3: "The activity-log entries terminal_refused and terminal_failed stay correct." The activity log is not shown on any screen. For check 1 (17 Dec 2026, 06:00:49 UTC, invoice S3-44431, the refusal in the picture below) the entry should read terminal_refused. **(BLOCKED, needs developer confirmation)**

**Picture · the refusal of 06:00:49 UTC (invoice S3-44431) whose activity-log entry check 5 asks about**

![](blob:https://media.staging.atl-paas.net/?type=file&localId=1d91aa0b76f3&id=eb786c80-bea3-44f3-8b9a-cd5db3b8c982&&collection=&height=1084&occurrenceKey=null&width=1962&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)
**Information needed:**

* <custom data-type="mention" data-id="id-0">@Dipesh Changawala</custom>, check 4: please confirm that the automated test from this ticket's Tests list ("A real Stripe failure still returns 500") is in the build on Staging an…
--- comment 2026-12-17T02:29:18.842-0500 Dipesh Changawala
<custom data-type="mention" data-id="id-0">@Bilal Muzamil</custom> thanks, here's the confirmation for checks 4 and 5.

**Check 5 – activity log for the refusal (S3-44431, 06:00:49 UTC).** "Invoice is not payable." means the portal refused the invoice before any payment started: ShopView already showed it as paid. That refusal is logged as `terminal_refused` with reason `invoice_not_payable`, on the invoice activity log, with the shop admin as the person who did it. It answers 400 and logs nothing at error level. The automated test for this path passes on the build: `BillToInvoicePortalTest` → "refuses another shop's invoice without reaching Stripe, and logs it (W-1)" (it checks the 400, terminal_refused and invoice_not_payable). ShopView's Staging logs in Datadog agree: the only payment attempt around that time is the contact's Pay Now (started 06:00:12, completed 06:00:40); nothing started at 06:00:49.

**Check 4 – a real Stripe failure still returns 500 and logs at error level.** This can't be triggered from the screen, so it's covered by an automated test, added in a small test-only PR: `TerminalInvoiceAttemptTest` → "still answers a real Stripe failure with the generic 500 and logs it at error level (SV-14207)". It checks that both a Stripe 400 and a Stripe 500 give the 500 "Unable to create terminal payment. Please try again." and exactly one ERROR log "Failed to create terminal payment intent". The existing SV-14207 test for unpayable invoices (fully paid, paid, not payable) now also checks that those refusals log nothing at error level. PR: [https://github.com/ShopView/shopview-portal/pull/552](https://github.com/ShopView/shopview-portal/pull/552) (self-review approved). No app code changes, so nothing to retest on Staging.

One note so the log isn't a surprise: if Stripe fails after the payment has started, the activity log names it `terminal_refused` with reason `Exception`, not `terminal_failed`. terminal_failed is only used when something fails before th…
--- comment 2026-12-17T03:38:17.993-0500 Bilal Muzamil
**→ QA Status: Passed** (checks 4 and 5)

Checks 1, 2 and 3 passed earlier and are recorded in the comments below. This comment closes checks 4 and 5 with the developer's confirmation in the comment above (Dipesh, 17 Dec 2026). They happen only inside the server and no screen shows them, so they are accepted on the developer's automated tests and the Staging logs, as agreed for a server-only check on SV-14105 (15 Dec 2026). Nothing on this ticket remains blocked.

Tested on Staging [https://app.staging.shopview.com](https://app.staging.shopview.com) (build v26.50.2-a88001a, location Staging Lethbridge - 4310) and its customer portal [https://staging.portal.shopview.com](https://staging.portal.shopview.com), 17 Dec 2026.

4. Acceptance criterion 2, a real Stripe failure still answers 500 and logs at error level: covered by the automated test "still answers a real Stripe failure with the generic 500 and logs it at error level (SV-14207)" in TerminalInvoiceAttemptTest (test-only PR 552, no app change); the unpayable-invoice refusals are checked to log nothing at error level. **(PASSED — on the developer's automated test; not visible on any screen)**
5. Acceptance criterion 3, the activity-log entries stay correct: the refusal of invoice S3-44431 at 06:00:49 UTC (picture below) is logged as terminal_refused with reason invoice_not_payable, answers 400, logs nothing at error level; covered by the passing test "refuses another shop's invoice without reaching Stripe, and logs it (W-1)" in BillToInvoicePortalTest, and the Staging logs show no payment started at 06:00:49. A Stripe failure after a payment has started is still logged as terminal_refused with reason Exception, as before this ticket. **(PASSED — on the developer's confirmation and the Staging logs; not visible on any screen)**

**Picture · the refusal of 06:00:49 UTC (invoice S3-44431) whose activity-log entry check 5 is about:**…

# SV-14313 Assets | Set who an asset’s invoices go to | Task | Board Backlog | parent None | created 2026-12-16T15:37:45.482-0500 | updated 2026-12-16T15:37:47.037-0500
### Problem

A fleet can own some trucks and lease others. A customer can have only one default Bill To, so staff have to change the Bill To by hand on each job that would otherwise bill the wrong customer. Ship To can already be set on an asset. Bill To can’t.

### What should happen

* New Asset and Edit Asset have a "Bill Invoices To" field, right above Ship To and under the same divider line.
* In Edit Asset, the help line reads "New work orders and part sales with this asset bill to this customer. Existing ones don’t change."
* New Asset shows no help line under Bill Invoices To or Ship To, the same as New Customer. The Ship To line that shows there today is removed.
* Splitting a work order or part sale, or reopening a paid work order onto a new one, copies the original Bill To. All other new billable work orders, estimates and part sales with an asset use the asset’s Bill To if set, then the customer’s default if set, then the customer.
* After that, the Bill To on a work order or part sale works as it does in the Bill To project, including who can change it and when.
* The credit messages in New Work Order check the company the new work order will bill, including one that comes from the asset.
* Until someone picks a Bill To, the asset follows the customer’s default, even when that default is added or changed later. A pick stays until someone changes it.
* When the customer has a default, the list starts with "\[company\] (customer default)", then "\[customer\] (this customer)". The default company isn’t listed a second time, unless the asset already has it picked.
* When the customer has no default, the list starts with "\[customer\] (this customer)". An asset with nothing picked reads "This Customer" and follows a default added later.
* When the customer has a default, picking "(this customer)" always bills the customer for this asset. Picking "(customer default)" goes back to following the default.
* The rest of the list and its search work the same as in Edit Customer. Counter Sale and internal customers are never listed.
* An asset can belong to more than one customer. Each customer has its own Bill To for that asset, the same as Ship To.
* The asset page shows "Bill Invoices To: \[company\]" after Drivetrain and above Ship To, only when the asset has its own Bill To.

### When things change

* Changing an asset’s Bill To never changes existing work orders or part sales.
* An asset moved to another customer loses its Bill To and follows the new customer.
* When two assets of one customer are merged, the kept asset keeps its Bill To. It takes the other one’s only if it has none. This covers all three ways to merge: from the asset page, by editing an asset’s VIN, and by changing the VIN on a work order.
* Changing a VIN without a merge keeps the asset’s Bill To.
* When Change Customer moves a work order or part sale to a different customer, a Bill To that came from the asset is treated like a default. It changes to the new customer’s default, or to the new customer if there is none. A Bill To someone picked on the work order or part sale stays. Changing only the contact keeps the Bill To. The rules for deposits and internal customers still apply.
* A company picked as an asset’s own Bill To can’t be deleted. Today’s delete messages come first, then this one, then the window for customers that use it as their default. The message reads "This customer is the Bill To on \[number\] assets. Change the Bill To on those assets first." With one asset it reads "This customer is the Bill To on 1 asset. Change the Bill To on that asset first."
* A company picked as an asset’s own Bill To can’t be made internal. If Bill To’s own message for this applies, it comes first. Otherwise the message reads "This customer is the Bill To on \[number\] assets. Change the Bill To on those assets before making it internal." With one asset it reads "This customer is the Bill To on 1 asset. Change the Bill To on that asset before making it internal."

### Who can set it

* The same access as the customer’s default: Customers Create & Edit, and View and Manage AP/AR Data. Without both, the field is hidden and saving the asset keeps its Bill To.
* The field is hidden on assets that belong to Counter Sale or an internal customer.

### How to check

1. Set a customer’s default to Company A. Create a work order for an asset with nothing picked. It bills Company A.
2. Pick Company B on the asset. A new work order and a new part sale both bill Company B. The first work order still bills Company A.
3. Pick "(this customer)" on the asset. A new work order bills the customer, not Company A.
4. Pick "(customer default)", then change the customer’s default to Company C. A new work order bills Company C.
5. Open New Asset. Neither field has a help line. Open Edit Asset. Both do.
6. Move the asset to another customer. Its Bill To is gone.
7. Create a work order that takes its Bill To from the asset, then use Change Customer. The Bill To follows the new customer. Repeat with a Bill To picked by hand. It stays.
8. Try to delete a company picked on an asset, then try to make it internal. Both are refused, and the messages show.
9. Sign in without View and Manage AP/AR Data. The field is hidden, and saving the asset keeps its Bill To.

### Out of scope

* Any change to the Bill To or Ship To projects. This starts after both are released. The only Ship To change here is the help line on New Asset.
* Setting an asset’s Bill To through the Public API or an import.
* Setting it on many assets at once.
* The "Pays for" count on the customer page. It still counts customers only.

### Design

[Bill To on an asset: every screen](https://claude.ai/artifact/1qBd4cCp278XMhsZreZDDc)

### Rules

[Bill To PRD](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1003585538) and [Ship To PRD](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1044676610)

# SV-14445 Bill To – Invoice creation silently fails when the discount warning is confirmed while Bill To is saving | Bug | Ready for Production | parent SV-12289 | created 2026-12-17T23:25:33.466-0500 | updated 2026-12-18T10:43:03.747-0500
Reported by Goku (Damjan Veljkovic) on 17 December 2026 ahead of the Bill To release.

## Steps to reproduce

1. Open a completed work order with a discount large enough to trigger the discount warning.
2. Click **Create Invoice**.
3. While the discount warning is opening, change **Bill To**.
4. Click **Continue** before the Bill To change finishes saving.

## Actual result

The warning closes. No invoice is created and no message appears. Retrying works.

## Expected result

Wait for the Bill To change to finish saving, then create the invoice using the saved Bill To. If the change cannot be saved or the invoice cannot be created, explain why so the user can take action.

---

Test case: [C10006545 Changing the Bill To as the discount warning opens still creates the invoice](https://tms.shopview.com/cases/10006545)

Test run: [Bill To - Execution (run 62)](https://tms.shopview.com/runs/62)
--- comment 2026-12-18T02:57:56.978-0500 Bilal Muzamil
**Reproduction on Staging: reproduced, but only when the Bill To save is slower than the discount warning. Not reachable at normal speed, not reachable through the API, and not on Production yet.**

Tested on Staging (build v26.50.3-d33536d), US Location, 18 Dec 2026. Two screen recordings and an annotated picture are below.

### Where this came from

The same issue is listed in the automated code review on Goku's PR #4999 (finding SR-55, 16 Dec 2026, marked "pre-existing"):

> The discount warning can release the Bill To lock before confirmation (`app/src/components/ts/billing/Invoice.vue:720`)

[PR #4999, review comment with SR-55](https://github.com/ShopView/shopview/pull/4999#issuecomment-7765856271). I could not confirm whether Goku's report came from this review or from seeing it on screen; Goku can confirm.

### What I tried

| Attempt (Staging) | Result |
| --- | --- |
| Ticket steps at normal speed: Create Invoice, then change Bill To while the warning opens | Not possible. While Create Invoice runs, the Bill To picker is locked (greyed out). |
| Change Bill To once the warning is open | Not possible. The warning's grey background covers the page, including an open Bill To list. |
| Reach Bill To with the keyboard while the warning is open | Not possible. Tab only moves between Continue and Cancel. |
| Change Bill To first, then click Create Invoice | Not possible. Create Invoice is greyed out until the Bill To save finishes (about 0.3 s). |
| Chrome network throttling "Slow 3G", human-paced clicks | Not reproduced. Bill To can be changed in a short gap before the warning appears, but the save finished 0.17 s after the warning showed, so Continue still created the invoice. |
| Chrome custom throttling, 4 s delay on every request | Not reproduced. The page was too slow to respond and the warning covered the list first. |
| Only the Bill To save held back | Not reproduced. The warning appeared before the Bill To list filled. |
| Bill To save held back AND the…
--- comment 2026-12-18T07:22:46.643-0500 Bilal Muzamil
**OVERALL QA STATUS: PASSED**

Tested on the QA branch [https://sv14445.qa.shopview.com](https://sv14445.qa.shopview.com) (deployed 18 Dec 2026, 10:36 UTC, location South Dallas Service Center) on 18 Dec 2026, with Staging (build v26.50.3-4c1633a, US Location) as the before, because Bill To is not on Production yet. 8 of 8 checks passed.

When the Bill To is changed while the discount warning is still opening and Continue is pressed before the change has saved, the warning now waits, and one invoice is created after the save, billed to the new payer. When the change cannot be saved or the connection drops, no invoice is created and the user is told why. On Staging the same steps close the warning with no invoice and no message.

**Comparison only:** the slow save, the failed save and the lost connection were made in our test browser (the Bill To save was held back or answered with an error, or the browser was switched offline) to imitate a slow or failing connection, the same method as the developer's test plan. This is not a ShopView feature and users cannot do it.

![](blob:https://media.staging.atl-paas.net/?type=file&localId=null&id=d3168df6-f51a-4bee-a66e-e312bea54778&&collection=&height=null&occurrenceKey=null&width=null&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)Before, Staging S4-46045: right after Continue the warning has gone, Bill To still shows This Customer while it saves, and no invoice is made. After the save Bill To is 10 Trucking, and Create Invoice is still offered: the user has to start again.
![](blob:https://media.staging.atl-paas.net/?type=file&localId=null&id=8d8f0f54-0c6f-4420-b4da-905f1dc41dbf&&collection=&height=null&occurrenceKey=null&width=null&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)After, QA branch S14445-19860: the warning stays open with a spinner on Co…
--- comment 2026-12-18T10:42:41.727-0500 Bilal Muzamil
**OVERALL QA STATUS: PASSED (Staging)**

Retested on Staging (build v26.50.3-f5bc1a7, the merge of PR #5071) on 18 Dec 2026, location **US Location**. All 8 checks pass on Staging, the same as on the QA branch.

The PR got one more change after my QA-branch test ("Restore cancelled invoice drafts and guard delayed work-order refreshes"), so I ran every check again rather than a spot check. The failure cases were repeated 4 times each, and I added one check for that change: after Cancel, Create Invoice still works.

**Comparison only:** as before, the slow save, the failed save and the lost connection were made in our test browser (the Bill To save was held back or answered with an error, or the browser was switched offline). This is not a ShopView feature and users cannot do it.

![](blob:https://media.staging.atl-paas.net/?type=file&localId=null&id=d3168df6-f51a-4bee-a66e-e312bea54778&&collection=&height=null&occurrenceKey=null&width=null&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)Before, Staging build v26.50.3-4c1633a (this morning, S4-46045): the warning closes at once and no invoice is made.
![](blob:https://media.staging.atl-paas.net/?type=file&localId=null&id=eacb537c-526c-4b00-8f91-339b7e4ad111&&collection=&height=null&occurrenceKey=null&width=null&__contextId=null&__displayType=null&__external=false&__fileMimeType=null&__fileName=null&__fileSize=null&__mediaTraceId=null&url=null)After, Staging build v26.50.3-f5bc1a7: the warning waits with a spinner on Continue while the Bill To change saves, then one invoice is created. The printed invoice INV-S4-46252 shows CUSTOMER BT-S10-10 Original 73506 and BILL TO 10 Trucking.
### What was checked on Staging

| # | Check | Status |
| --- | --- | --- |
| 1 | Bill To changed in the short gap after Create Invoice, Continue pressed while the change is still saving (S4-46251, S4-46252): the warning stays open with a spinner, the invo…

# SV-14683 E2E: Bill To Playwright automation (handover from Bilal) | Task | Board Backlog | parent SV-12289 | created 2026-12-21T04:17:32.341-0500 | updated 2026-12-21T04:17:32.537-0500
## What

Move the Bill To end-to-end tests from Bilal's handover (TMS run 62, 239 cases) into the main Playwright suite in `e2e/`, rewritten to our conventions.

## Why

Bilal's suite was a standalone project, with its own login, fixed waits and text locators. To run in the nightly and pass review, the tests have to live in the main suite and follow its rules.

## Scope

* The work is done in small batches of about 10 cases per PR, highest priority first.
* Priorities were set in TMS on 21 Dec 2026: 10 cases are Critical (P4) and 25 are High (P3). The other 204 cases stay Medium.
* Batch 1 is the 10 Critical cases: C10000657, C10000729, C10000737, C10000695, C10000700, C10000774, C10000777, C10000787, C10000873 and C10000883.
* The work is E2E only. API code is not changed. The only app changes allowed are added test ids.

## How to verify

* Each batch passes on staging, both headless and headed, and the PR includes a video of every case.
* The self-review is approved and CI is green.
* The specs are in a scheduled Playwright project, so the nightly runs them.
* After merge, the cases are marked Automated and E2E in TMS.



# SV-14691 Ship To - Build the Ship To feature (one PR) | Story | Code Review | parent SV-13430 | created 2026-12-21T09:42:13.686-0500 | updated 2026-12-21T09:43:47.179-0500
**What:** the work ticket for the Ship To feature's single PR, on branch `SV-13430-ship-to-feature`. It delivers the stories of epic SV-13430 (SV-13627 to SV-13641) as described in the Ship To PRD (Confluence page 1044676610, version 32).

**Why:** SV-13430 is the epic, and an epic is not the work ticket. The PR and its status moves belong to this ticket.

**Scope:**

* Saved Ship To addresses on the customer, with a default, in New Customer, Edit Customer and the customer page.
* The Ship To on work orders, part sales, estimates and invoices, its tax, and which Ship To a new document starts with.
* The Ship To on the asset, and editing or deleting a saved address that documents use.
* Printed documents, the Work Order Log, the Sales Tax report, QuickBooks, AccountingHub, the customer portal and the Public API.
* Create Invoice and Print Work Order wait for a Ship To save (PRD v32).

**How to verify:** the per-phase verification tickets under the epic (SV-13851 to SV-13858), then QA's test plan for the epic. E2E coverage is owned by QA (Bilal).

