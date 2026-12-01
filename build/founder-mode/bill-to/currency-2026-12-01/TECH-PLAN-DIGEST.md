# Bill To: engineering tech plan digest, compared with PRD v21 (1 Dec 2026)

Read-only source review. Nothing was written to TestRail, Jira, Slack, Confluence or any other outside system. Nothing was committed.
The PRD is the source of expected behaviour. The tech plan informs but never overrules it: Milan Zivanovic (engineering lead) said on
16 Nov 2026 that the PRD has priority, and Chris Ward (PO) said on 30 Nov 2026: "If anything in the build and the PRD disagree, the PRD wins".
Where the code or plan and the document disagree, that is a PO decision item, never a silent pick.

## 1. Reading coverage (Rule 119)

| File | Size | Line ranges read | Coverage |
|---|---|---|---|
| `build/founder-mode/bill-to/sources/TECH-PLAN-Bill-To-2026-12-01.md` | 159,630 bytes, 1,163 lines | 1-220, 221-400, 401-520, 521-630, 631-720, 721-800, 801-900, 901-990, 991-1163 | **100% read** |
| `build/founder-mode/bill-to/sources/CONFLUENCE-1003585538-read-2026-12-01.md` (PRD v21, Confluence 1003585538) | 61,808 bytes, 810 lines | 1-280, 281-550, 551-810 | **100% read** |
| `sources/JIRA-SV-12289-tickets-2026-12-01.md` | n/a | grep only, for D20/D21/D22/D23/Q11/SV-13498 (lines 39, 312, 901, 932, 961, 983, 1064-1078 read) | partial, context only (not a source under review here) |
| `sources/PRD-DIFF-2026-11-14-to-2026-12-01.txt` | n/a | grep only, for "Title Case" | context only |
| `currency-2026-12-01/FULL-PASS-BRIEF.md`, `IMPACT.md`, `PO-QUESTIONS-DRAFT-2026-12-01.md` | 83 + 42 + 28 lines | read in full | context (so this digest lines up with questions 16, 18 and 19) |

Mechanical check: a script compared the plan's §1 requirement texts, which the plan says are verbatim from PRD v18, with every requirement
in PRD v21. The plan has 191 requirement IDs. PRD v21 has 193. **5 texts differ (S5-R6, S6-R1, S7-R1, S7-R5a, S17-R4a) and 2 are new in
the PRD (S5-R1a, S17-R4b).** All the other texts match word for word. The PRD's §8 messages N1, N2 and Q2, the two added release-day items
and the widened Story 16 dependency are also newer than the plan. Each of these is covered in §3 or §4 below.

## 2. Plan status, version, author and decisions

- **Title:** "Bill To — Technical Implementation Plan". **Header date:** 2026-11-24. **Current revision:** rev 4, the sign-off review of
  2026-11-27 (L24, L56). Copy saved 2026-12-01.
- **Status (L4, L24):** "⛔ **NOT READY FOR IMPLEMENTATION.** … found 2 open item(s) (Product 1 · You 1)" and "Planned — rev 4 … **Not ready** until
  Q11 (Product) and the D22 prep-PR decision close". Current phase: none. Branch: none. Nothing is built yet.
- **Sign-off state:** not signed off. The two open items are:
  - **Q11 (Product).** Now **settled by the PRD:** S17-R4b, added 27 Nov and refined 30 Nov (v21). See §4.
  - **D22 (engineering, "You").** No recorded decision in the plan. Jira **SV-13498** "Bill To verification — Phase 0: rollback prep,
    released before Bill To" exists (updated 2026-11-27), so the prep PR looks adopted. The plan's readiness block has not been re-stamped.
- **Author:** the file names no author. Decisions are tagged "(user)", "(agent)" or "(Product)". The PRD change log credits the sign-off
  review to Milan ("Milan's tech plan sign-off follow-up 9", "… follow-up 10", 27 Nov).
- **PRD version it was written against:** **v18** (Confluence page version 18, published 2026-11-25). It was audited against v18 on
  2026-11-27 (L42, L44). Earlier baselines: v15, v17. **The current PRD is v21 (30 Nov 2026), three versions newer.** Per the plan's own
  rule (L47), the plan has not been re-diffed.
- **Other facts:** epic SV-12289. Stories SV-12303 to SV-12321 (Story n = SV-(12302+n)). Verification tickets SV-13228 to SV-13236, plus SV-13498.
  Stack: Symfony / PHP / Doctrine, and Vue 3.5 with Quasar. About 250 files. One release, no feature flag. The portal app (`shopview-portal`)
  ships its part as a release dependency.

### Decisions (D-numbers), one line each
| D | Line | Decision |
|---|---|---|
| D1 | L402 | Built from scratch on develop. The `SV-12289-bill-to` branch is a demo build and is not used. |
| D2 | L403 | `work_order.bill_to_company_id` is nullable. NULL means the customer pays. No backfill. Saving the customer itself as Bill To stores NULL. "Self-billed documents stay self-billed across Change Customer for free (S6-N1)". |
| D3 | L404 | The invoice's existing `customer_company_*` snapshot holds the **Bill To**, and `invoice.company_id` stays the service customer. A new service-customer snapshot is saved only when someone else pays. Sales by Customer, Sales by Rep and the asset Invoices tab are switched so they keep naming the service customer. |
| D4 | L405 | `company.default_bill_to_company_id` plus an index. |
| D5 | L406 | AccountingHub needs no change, because the hub finds or creates the customer by ShopView id. `invoice_created` stays v3. The contracts package gets a PATCH bump. |
| D6 | L407 | New server-side permission check for the default Bill To: Customers Create & Edit **and** View and Manage AP/AR. Today AP/AR gating is front-end only. |
| D7 | L408 | New reads use the writer database. Existing readers stay on the reader. |
| D8 | L409 | A credit issued from an invoice must sit on that invoice's receivable account. Its revenue goes to the invoice's service customer (S10-R8). |
| D9 | L410 | Asset tab: the shared work-order listing gets a customer-or-Bill-To filter. `has_bill_to_rows` is computed over the whole list. The Customer chip is local state, so it resets per asset. |
| D10 | L411-425 | Portal: core adds Bill To to its resources and the webhook. The portal app has to change its own invoice queries (it reads `invoice.company_id` directly), ship the read-only view, the email, pay-several, the deposit-link memory and the pre-charge check. |
| D11 | L426 | One branch, one PR, ships whole in one release, no feature flag. |
| D12 | L427 | Coded errors use the `CodedError` envelope: `billToLockedInvoiced`, `billToLockedDeposits`, `billToCreditHold`, `customerIsDefaultBillTo`. |
| D13 | L428 | The msg D8 409 carries only the message. The screen loads the dependent-customer links from `GET customers/{id}/pays-for`. |
| D14 | L429 | New endpoint responses are camelCase. Fields added to existing snake_case payloads stay snake_case. |
| D15 | L430 | Old-style (legacy `customer_deposit`) deposits that are not reversed lock the Bill To and count in M1, with amount and payer. |
| D16 | L431 | The customer-or-Bill-To filter on the shared listing is refused (400) without `vehicle_id`. |
| D17 | L432-438 | (Product, Q2) The QuickBooks msg Q1 refusal applies only to invoices billed to someone else. Every other document keeps today's post-with-EQB094-warning path. The payment-sync note (Q11) is below. |
| D18 | L439 | Once a document is invoiced, every receivable read uses the **invoice's** receivable, not the work order's current Bill To: details, balance, credit limit, over limit, IBS, deposit create and check, payment account, QuickBooks and AccountingHub. |
| D19 | L440 | Portal pre-charge check `POST …/deposits/check` returns 200, or 422 msg G3 when the work order's current receivable differs. Deposit create repeats the check as a backstop. The PRD accepts the remaining window as S16-E1. |
| D20 | L441-446 | No new "Bill To changed, reload" refusal at invoice creation. Under the work-order lock the guard re-runs on the **current** Bill To and the invoice goes to it. Rev 4: if the receivable moved, the current receivable's account is locked before use. |
| D21 | L447-451 | Deposit auto-apply at invoicing uses only deposits on the invoice's own account. Deposits held by another payer stay HELD. |
| D22 | L452-459 | Phase 0 prep PR, released one release before Bill To. Three whole-row readers (Customers list, asset Invoices tab, contact view) strip the new BINARY(16) columns, so the previous release does not return 500 after a rollback. Needs engineering's OK. |
| D23 | L460 | While a work order or part sale is Invoiced, the details' `bill_to_company_id`/`bill_to_company_name` describe the **active invoice's** Bill To ("NULL = self"). After Reverse they describe the work order's Bill To again. The audit log and Change Customer keep using the work order's own value. |

Clarification questions in the plan (L338-367): Q1 (from scratch), Q2 to Q10 (answered 24 Nov, all written into PRD v16/v17), Q11 (open in
the plan, settled by PRD v19/v21), Q12 (carried as D23, settled by PRD v19 S5-R1a), FYIs (confirmed 24 Nov), and prd-review Accepted 1 to 12.

## 3. Tester-observable statements: tech plan vs PRD v21

Verdicts: **CONFIRM** means the PRD says the same. **ADD** means testable behaviour the PRD does not state but does not contradict.
**DIVERGE** means the plan differs from PRD v21: the case follows the PRD, and the item is a PO question, or is already closed by a later PO
ruling, as noted. "Manual" means a manual tester can set it up and judge it through the product UI only. "API" means it belongs in the API
section.

| # | Plan § · line | Plan statement (verbatim) | PRD v21 | Verdict | Case need · who can test |
|---|---|---|---|---|---|
| 1 | §3 D23 · L460 | "while a work order or part sale is Invoiced, the details' `bill_to_company_id` / `bill_to_company_name` describe the **active invoice's** Bill To … Once the invoice is reversed, the field shows the work order's Bill To again (S6-N1)." | S5-R1a | CONFIRM | Same rule as S5-R1a (§4). Manual. Edge case in row 2. |
| 2 | §3 D23 · L460 | "describe the **active invoice's** Bill To, like the receivable fields in D18 (NULL = self)." | S5-R1a, S3-R2 | **DIVERGE** (edge) | A self-billed invoice for customer X, followed by Change Customer to Y. The invoice's Bill To is X (`invoice.company_id` stays X, D3; S8-R10). The plan reads the invoice's NULL Bill To as "self", which would make the field read "This customer", and that now means Y. PRD S5-R1a: "While Invoiced, the field shows the invoice's Bill To". S3-R2: "The field reads "This customer" when the customer pays for itself, otherwise the Bill To's name." So the PRD expects X's name. The case follows the PRD (field shows X, locked, M4). Manual: a self-billed work order, Create Invoice, then Change Customer, which is allowed on an invoiced service work order. PO confirmation question recommended (low risk). |
| 3 | §1 Q11 · L353; §3 D17 · L434-438; Phase 6 · L796 | "(b) also hold the payment on the Unexported report while its invoice is held for msg Q1, and send it once the invoice goes. Engineering leans (b)" / "Phase 6 implements whatever Product answers in Q11." | S17-R4a, S17-R4b, Q2 | CONFIRM | PRD v21 chose (b) and added detail (§4). The plan's §1 copy of S17-R4a ("payments … syncs exactly as today") and its readiness block are stale. Needs a QuickBooks sandbox, so not manual otherwise. |
| 4 | §1 S5-R6 · L144; §5 · L520 | "\"Open Deposits\" opens the Deposits tab of the customer holding the largest share of the deposits." / `largest_holder_company_id` | S5-R6 | CONFIRM | The plan has no tie rule. PRD v19 adds "On a tie, it opens the first of those customers A to Z." The case follows the PRD. FYI to engineering, no PO question. Manual: two deposits of equal amount from two payers. |
| 5 | §3 D2 · L403; Phase 1 tests · L615 | "Self-billed documents stay self-billed across Change Customer for free (S6-N1)." / "`moveToCustomer` matrix (… invoiced — same rules in every status, Q9)" | S6-R1, S6-N1 | **DIVERGE** (closed by ruling) | Read literally, D2 keeps a self-billed **Open** document self-billed even when the new customer has a saved default, while L615 applies S6-R1 to **Invoiced** documents too. PRD v21 S6-R1: "If the Bill To was the old customer or the old customer's saved default, it follows to the new customer's saved default, else the new customer. On an Invoiced document, a self-billed Bill To stays self-billed instead (S6-N1)." Closed by Chris Ward's ruling of 27 Nov (v19 change log), so no new question. FYI to engineering. Manual cases: Open self-billed, new customer has a default → Bill To becomes the default. Invoiced self-billed, new customer has a default → stays self-billed, and after Reverse it bills the new customer. |
| 6 | §1 S7-R1 · L163; Phase 4 · L720 | "legacy add-only" | S7-R1, S8-N3 | CONFIRM | v19 adds "The legacy design's Bill To block prints the same lines as today, with no phone." The plan is silent but consistent ("add-only"). Manual. |
| 7 | Phase 4 · L731 | "prompt copy in `CustomerWarningDialog.vue` unchanged" | S7-R5a, N1, N2 | **DIVERGE** (closed by ruling) | PRD v21 S7-R5a: "When they check the saved default Bill To, they name it (N1, N2); otherwise they read as today." N1: "Are you sure you want to open a new work order? The Bill To customer, [Bill To], is on Credit Hold and the work order will not be able to be invoiced." N2: "… The Bill To customer, [Bill To], is over their credit limit." Closed by Chris Ward's ruling of 30 Nov (v21). Cases follow N1 and N2 word for word. FYI to engineering: the plan still says the copy is unchanged. Manual. |
| 8 | Phase 4 · L731 | "the Credit Hold prompt (`isCreditHold`) and the over-limit prompt (`isCustomerOverCreditLimit`) in create mode check the selected customer's saved default Bill To when one is set … else the customer." | S7-R5a | CONFIRM | Manual: New Work Order for a customer whose default Bill To is on Credit Hold or over its limit. Also: the customer itself on hold but its default payer fine → no prompt. |
| 9 | Phase 4 · L731 | "In edit mode the Credit Hold prompt (it has no `!isEditMode` check today) uses the work order's receivable … the over-limit prompt stays create-only as today" | (silent) S7-R5a covers New Work Order only | ADD | Case: saving Edit Work Order when the **Bill To** is on Credit Hold shows today's Credit Hold prompt. When only the customer is on hold and someone else pays, no prompt. Manual. The plan does not say which wording that prompt shows. A PO question is worth considering (does Edit Work Order name the Bill To like N1?). Low priority. |
| 10 | Phase 4 · L731 | "The part sale create dialog has no such prompts (checked) — no change" | S7-R5a (New Work Order only) | ADD | Unchanged behaviour (invariant): New Part Sale for a customer whose default is on Credit Hold shows no prompt, as today. Manual. |
| 11 | §7 · L887; Phase 4 · L744; §7 · L891 | "every document, total, balance and report unchanged except the six PRD release-day items" / "self-billed invoice pixel-unchanged" / "self-billed pixel-identical" | Release day (8 items), S8-R7, S7-R1a, S8-N1 | **DIVERGE** (closed by ruling) | PRD v21 lists **eight** release-day items (v19 added the "Remit Payment To" heading and "Open Payments"). The legacy heading also changes on self-billed documents ("whether or not a Bill To is used", S8-R7). S8-N1 "unchanged" covers the address row only. Closed by the v19 ruling (27 Nov). Cases follow the PRD. Manual. |
| 12 | §3 D10 · L411-423 | "The portal app therefore ships: Bill To visibility … Read-only view … The `invoice.created` email … Pay-several … The deposit-link memory … The pre-charge check call" | Story 16 release dependency, S16-R1..R7 | CONFIRM | PRD v19 adopted it: "the customer portal app ships S16-R1 to S16-R6". Manual only once the portal-app release is on the test environment, with a portal login. |
| 13 | Phase 2 · L651 | "\"Bill Invoices To\" line after the address `v-if` block (only when a default is set); \"Change\" when `canEdit('customers') && seeApArData() && !is_system_default`; \"Pays for\" counter (Button + tooltip) when count > 0" | S1-R1, R2, R7, R8, N1-N4 | CONFIRM | Manual. |
| 14 | Phase 2 · L652; §1 Accepted 9 · L364 | "save failure keeps dialog open; list failure closes" | Story 1 error handling | CONFIRM | A tester cannot force a server failure, so this is not a manual case (QA lead, 10 Nov). |
| 15 | §5 · L509; Phase 1 · L576 | "400 msg D3 / \"Counter Sale always bills itself.\"" | Story 1 error handling, §8 D3 | CONFIRM | UI paths are hidden (S1-N3, S1-N5, S2-N3), so these messages are reachable only by API. API section. |
| 16 | Phase 2 · L653 | "`BillToSelect` after Credit Limit (Edit) / after Country (New — no Credit Terms there today), before Sales Rep" | S2-R2 | CONFIRM + ADD | CONFIRM for Edit Customer. **ADD:** in New Customer the field sits right after Country, because Credit Terms and Credit Limit are absent there (the PO confirmed the FYI on 24 Nov, L355). Manual. |
| 17 | Phase 2 · L653 | "help line Edit only; payload key only when shown; Address 2 on demand (+ / x, show when filled or autofilled)" | S2-R3, S2-N2, S2-R6..R8 | CONFIRM + ADD | **ADD:** Address 2 also shows when the address lookup autofills it. Manual, if the window has address autocomplete. |
| 18 | Phase 2 · L653; §5 · L523 | "gated edit + AP/AR + not Counter Sale" / "optional `default_bill_to_company_id` … Same transaction as the customer save (S2-R5)" | S2-N1, S2-N3, S2-R5 | CONFIRM | Manual, for the visibility part. The "nothing saved if any part fails" part cannot be forced by a tester. |
| 19 | Phase 2 · L655 | "on `customerIsDefaultBillTo` load links from pays-for (D13); success reopens `DeleteDialog` (S12-R6)" | S12-R2, S12-R6 | ADD | PRD: "The user then deletes the customer again." Plan: after a successful Remove, the Delete confirmation opens again by itself, and the user still has to confirm. Case: after Remove, the delete confirmation reappears. Manual. |
| 20 | Phase 2 · L642-643; §5 · L524 | "after the WO check: Bill To on any WO → \"Company with a work order cannot be deleted.\"" / "last check: `listPaysFor` non-empty → … 409 `customerIsDefaultBillTo` (msg D8 text, names comma-separated, \"that customer / those customers\")" | S12-R1, R2, R7, R8, §8 D8 | CONFIRM | Manual. |
| 21 | Phase 2 · L644 | "one org-scoped UPDATE, returns `{clearedCount}`; open WOs untouched (S12-R5)" | S12-R5 | CONFIRM | Manual (open work orders keep their Bill To). `{clearedCount}` → API. |
| 22 | Phase 2 · L650 | "\"(this customer)\" sentinel first → emits null; first 50 A–Z; current pick highlighted or pinned second; keeps last list on search error" | S3-R3, S3-R4, S3-R5, Story 3 error handling | CONFIRM + ADD | **ADD:** the current Bill To shows highlighted or pinned second when the list opens. The plan says "or", so the case must accept either. Manual. Search-error part: not forcible. |
| 23 | §5 · L512 | "`GET /api/customers/bill-to-options?search=&exclude_company_id=` … org, `is_system_default = 0`, `LIMIT 50`, `ORDER BY name`" | S3-R3, S1-N5 | CONFIRM + ADD | CONFIRM: no Counter Sale, 50 maximum, A to Z. **ADD (low confidence):** the customer itself appears once only, as "(this customer)", not again in the A-Z list. The plan does not say the screen passes the customer as `exclude_company_id`. Manual. |
| 24 | Phase 3 · L678 | "`startBilledTo(port->findDefault(companyId))` (S3-R6; covers Maintenance, inspection and Public API WO create)" | S3-R6 | ADD | Cases: a work order created from Maintenance (scheduled service) and one from an inspection, for a customer with a saved default, both start billed to the default. Manual, if those flows can be started on the test environment. A Public API created work order → API (`bill_to_company_id` = the default). |
| 25 | Phase 3 · L679 | "`copyBillToFrom` (S3-R7)" (split WO, split part sale, paid WO reopened) | S3-R7 | CONFIRM | Manual. |
| 26 | Phase 3 · L692 | "Bill To block after Authorizer phone, before IBS#" | S3-R1 | CONFIRM + ADD | **ADD:** the field sits between the Authorizer phone and "IBS#". Manual (look case). |
| 27 | Phase 3 · L692 | "locked (`role=\"button\"`, tooltip M4 or M1, click/tap toast with \"Go To Invoice\" / \"Open Deposits\" gated per S5-N1/N2/N3); … 409 → refetch → lock toast; history mode read-only, no toast" | S5-R1..R5, S5-N1..N3, S5-E1, S5-E2, S3-N2 | CONFIRM | Manual. S5-E1/E2 use two browser tabs. |
| 28 | Phase 3 · L690 | "`showBillToActionToast` (`showErrorNotification`, timeout 10000)" | §8 "Error toasts with a button fade after 10 seconds." | CONFIRM | Manual (judged with a stopwatch). |
| 29 | Phase 1 · L599, L602 | "if ($this->status?->isInvoicedOrPaid()) { throw new BillToLockedError(); }       // M4 first (S5-E3)" | S5-E3, §5 Terminology ("Invoiced means Invoiced or Paid") | CONFIRM | Manual: a Paid document is locked with M4. Invoiced and holding deposits → M4. |
| 30 | Phase 1 · L601 | "if (self::sameNullableUuid($new, $this->getBillToCompanyId())) { return null; }   // no-op" | S13-R1 | ADD | Case: re-picking the current Bill To changes nothing and adds no "Bill To changed" log entry. Manual. |
| 31 | Phase 1 · L606-607 | "`$this->authorizerContactId = null;                                             // S4-R4, silent`" | S4-R4, S4-N2 | CONFIRM | Manual. |
| 32 | §5 · L514; Phase 3 · L692 | "`[{id,firstName,lastName,companyId,companyName}]` customer's then Bill To's" / "Authorizer options from new endpoint when someone else pays, caption = company name" | S4-R1, S4-R2, S4-N1 | CONFIRM | Manual. |
| 33 | Phase 3 · L681 | "`assertUsableAuthorizer` accepts the Bill To's contacts (shared with Public API PATCH)" | S4-R3, S4-N3 | ADD | API case: a Public API work-order update setting the authorizer to a contact of the Bill To is accepted. A contact of any other customer is refused. API. |
| 34 | Phase 3 · L692; §5 · L528; §1 FYI · L355 | "remove `:disable=\"hasDeposits\"` on Change Customer and its tooltip (`CustomerCard.vue:519-523`) (S6-R3)" / "Change Customer: deposit block only when the effective Bill To changes (today's message)" / "Change Customer contact-only change becomes allowed" | S6-R3 | CONFIRM + ADD | **ADD:** with a deposit held, the Change Customer action is now enabled (today it is disabled with a tooltip). A change that keeps the Bill To (contact only, or a picked Bill To that stays) saves. One that would move the Bill To is refused with today's deposit message. This is visible to every shop but is not in the PRD's release-day list; the PO confirmed the FYI on 24 Nov ("FYIs all fine as stated."). The message text is "today's", so the case compares with production under the same conditions (Rule 141). Manual. |
| 35 | Phase 3 · L683-684; L693 | "non-follow → log (S13-R3)" / "`BILL_TO_CHANGED = 'work_order.bill_to.changed'` (\"Bill To changed\")" / "\"Bill To\" change detail with old/new links when `canView('customers')` (S13-N2)" | S13-R1..R3, S13-N1, S13-N2 | CONFIRM | Manual. |
| 36 | §3 D23 · L460 | "The audit log and Change Customer keep using the work order's own value." | S13-R3, S5-R1a | ADD | Case: on an Invoiced bill-to work order, a Change Customer that moves the work order's Bill To logs "Bill To changed" with the work order's old and new Bill To. Meanwhile the locked field still shows the invoice's Bill To. Manual. |
| 37 | §3 D18 · L439; §5 · L520 | "**`customer_account_id`, `balance`, `credit_limit`, `credit_term`, `customer_require_po`, `company_ibs`, `is_over_limit` now describe the Bill To** — the invoice's receivable once an active invoice exists (D18)" | S7-R11, S7-N4, S5-R1a | ADD | Case: after Change Customer on an Invoiced bill-to work order, the Over Limit and Credit Hold badges and the balance still describe the **invoice's** Bill To. Consistent with S5-R1a. Manual. |
| 38 | §3 D18 · L439 | "Side effect: the same path today sends a self-billed invoice's payment to the *new* customer's account after Change Customer; this fixes that too (no new behavior beyond paying the account the invoice sits on)." | Release day ("These are the only changes a shop can see on release day"), S10-R4, S10-R5 | **DIVERGE** (open) | The plan names a change any shop can see (no Bill To needed): Create Invoice on a self-billed work order, Change Customer, then record a payment from the invoice → after release the payment lands on the **original** customer's account. Today it goes to the new customer's account, and §8 L905 suggests such a mismatch is refused today. It is not one of the PRD's eight release-day items, although S10-R4/R5 point the same way. PO question: add it to the release-day list, or confirm it. Meanwhile the case follows S10-R4 (the payment settles only invoices owed by the paying customer). Manual. Compare with production per Rule 141. |
| 39 | §3 D18 · L439; D19 · L440; Phase 5 · L755; Phase 6 · L793-794 | "deposit create and the deposit check (gateway deposits are accepted on `INVOICED` work orders …)" use the invoice's receivable / "compares `bill_to_company_id` with the work order's current receivable; 200 or 422 msg G3" | S16-R6, S16-R7, S10-R2 | **DIVERGE** (open, ambiguity) | Scenario: staff create a deposit link while the work order is billed to A. Create Invoice (billed to A). Change Customer moves the work order's Bill To to B. The link is then paid on the portal. PRD S16-R7: "If the work order's Bill To has changed since, paying the link is refused with G3". The work order's Bill To did change (A → B). Under D18/D19 the "current receivable" of an invoiced work order is the invoice's (A), so the link is **accepted** and the deposit lands on A. PO question: on an Invoiced work order, does "the work order's Bill To" in S16-R7 and S10-R2 mean the invoice's Bill To (what the locked field shows, S5-R1a) or the work order's own? Recommendation: the invoice's, to match S5-R1a. Needs the portal app release and a test card gateway, so manual only if both exist. Otherwise API (deposits/check). |
| 40 | §3 D20 · L441-446; Phase 4 · L715, L527 | "No new \"Bill To changed, reload\" refusal at invoice creation … A stale page simply invoices the current Bill To, which the refreshed page then shows." | S7-R9, S7-R10, S11-R3 (PRD silent on the stale page) | ADD | See §4. Manual, two browser tabs. |
| 41 | §3 D20 · L446 | "The customer-changed refusal stays as today." | (silent) "Changing how Reverse works: unchanged"; invariant | ADD | Case: tab 1 opens the work order, tab 2 changes its customer, tab 1 clicks Create Invoice → refused as today, no invoice. The text is today's (not in any source), so compare with production per Rule 141. Manual. |
| 42 | §3 D21 · L447-451; §7 · L899 | "Deposit auto-apply draws only deposits on the invoice's own account … Deposits on any other account stay HELD, and the msg M1 lock already shows them" | Key decision "A deposit belongs to the Bill To it was taken under and never moves between customers."; S10-R9; S5-R4 | ADD | See §4. Setup needs a gateway (portal) deposit on an Invoiced work order, so manual only with the portal and a test gateway. Otherwise developer or API. |
| 43 | Phase 4 · L712; §5 · L527 | "check 4 on `getReceivableCompanyId()`; Bill To variant → M2 coded `billToCreditHold`; self-billed keeps today's text (S7-N2); check 9 uses the Bill To's `require_po`" | S7-R4, S7-R10, S7-N1, S7-N2 | CONFIRM | Manual (Credit Hold spelled in different capitals → S7-R10). |
| 44 | Phase 4 · L716 | "`createInvoiceCustomer()` name/address/credit term from the Bill To, shop supplies from the customer (S7-R3); `getDueDate($billTo)` (S7-R2)" | S7-R1, S7-R2, S7-R3 | CONFIRM | Manual. |
| 45 | Phase 4 · L726-727 | "`WorkOrderNavBar.vue` (:415), `BulkActionBar.vue` (:360), `InvoiceActionBar.vue` (:601, :764) … tooltip via the helper" | S7-R8 | CONFIRM + ADD | **ADD:** M2 also shows on Create Invoice in the **bulk action bar** (selected work orders) and the invoice action bar, not only the work-order header. Manual. |
| 46 | Phase 4 · L728 | "M2 when Bill To on hold and not invoiced, else today's text; \"Change Bill To\" button (permission + injected focus channel); `isHistoryMode` prop" | S7-R6, S7-N3, S7-N4, S3-N2 | CONFIRM + ADD | **ADD (low confidence):** in history mode the banner shows no "Change Bill To". The plan adds the prop but does not say what it does. Manual. |
| 47 | Phase 4 · L729 | "M2 toast with \"Change Bill To\". The create request … sets `handlesBadRequestLocally`, so the global 400 toast does not fire as well." | S7-R9 | CONFIRM + ADD | **ADD:** a server refusal shows exactly one toast (M2 with "Change Bill To"), never a second standard toast. Manual, two tabs. |
| 48 | Phase 4 · L732 | "work order on a phone → expand Details …, `nextTick`, `focusBillTo()` … Desktop, and every part sale → scroll + `focusBillTo()`" | S7-R7 | CONFIRM | Manual (390 px phone width). |
| 49 | Phase 4 · L735 | "Badges … need no change: `credit_term`/`is_over_limit` now describe the Bill To (S7-R11)." | S7-R5, S7-R11 | CONFIRM | Manual. |
| 50 | Phase 4 · L719 | "IBS saved else live Bill To; phone saved ?? live receivable" | S7-R1a, S19-N4, S19-R1a | CONFIRM | Manual for the phone. Invoices created before release need data that existed before deployment. |
| 51 | Phase 4 · L720 | "Customer block (name + address line by line, no phone/unit) only when `serviceCustomer`; modern = separate boxes, unchanged joined box when self (S8-N1); legacy add-only, heading \"Remit Payment To\" (S8-R7); batch Remit only when set (S8-R8); … middle block's text is centered" | S8-R1..R8, S8-N1..N3 | CONFIRM | Manual. On the S8-R3 punctuation the plan is silent (§4). |
| 52 | §1 Accepted 4 · L359 | "Customer block shows whenever Bill To is a different customer, even same name … Accepted (by id, not name)" | S8-R2 | ADD | Case: two customers with exactly the same name, one billed to the other → the Customer block still prints. Product accepted this in the PRD review. Manual. |
| 53 | §3 D3 · L404; Phase 4 · L721 | "Sales by Customer / Sales by Representative read `customer_company_name` as the customer's label and switch to `COALESCE(service_customer_company_name, customer_company_name)`" / "revenue, tax, technician and service-advisor reports key on `i.company_id`" | Out of Scope: "Until then, sales reports name the customer the work was for." | CONFIRM | Manual (Sales by Customer and Sales by Representative name the service customer on a bill-to invoice). |
| 54 | §3 D3 · L404; Phase 4 · L733 | "The asset Invoices tab \"Customer\" column … reads `service_customer_company_name` first (Phase 4), so the column keeps naming the customer the work was for." | (silent) Goals: history stays with the customer | ADD | Case: the asset's Invoices tab, "Customer" column, names the customer the work was for on a bill-to invoice. Manual. |
| 55 | §3 D8 · L409; Phase 5 · L758-759 | "A credit memo issued from an invoice must sit on the account of that invoice's receivable customer … revenue of such credits on post-release invoices goes to the origin invoice's service customer" | S10-R3, S10-R8 | CONFIRM | Manual (credit from a bill-to invoice → Bill To's account; the sales report reduces the service customer). |
| 56 | §5 · L529; Phase 5 · L756 | "M3 / M5 messages (400) replacing the generic texts when the cause is another customer's document" | S10-R5, S10-R9, Story 10 error handling | CONFIRM + ADD | **ADD:** other refusal causes keep today's texts. Manual only where the screen lets a tester reach another customer's document. Otherwise API. |
| 57 | Phase 5 · L756 | "S10-R9 for hub payments still holds, because `HubPaymentApplier` pre-checks by account" | S10-R9 | CONFIRM | AccountingHub side, not manual (needs a payment recorded in AccountingHub). |
| 58 | §5 · L526; Phase 5 · L760 | "`has_service_customer_rows` (ignores search, follows Open only)" | S10-N1, S10-R6, S10-R7 | CONFIRM + ADD | CONFIRM "before any search". **ADD:** the column also follows the tab's Open-only setting. If the only billed-for-others invoice is paid and Open only is on, the column hides. This answers the wording point in our open question 16. Manual. |
| 59 | Phase 5 · L767 | "\"Customer\" column after No. when `scenario === 'customer' && has_service_customer_rows`; recompute `amountIndex` … / colspan" | S10-R6 | ADD | Cases: the column sits right after "No.". It never shows on a vendor's tab. Totals stay aligned. Manual. |
| 60 | Phase 5 · L766 | "load the Bill To company (enabled while open), pass as `:company`, loading state, default contact via pure `pickBillToEmailContact` (Department Billing with email → first A–Z with email → none; Q4)" | S9-R1, S9-R2, S9-R5, S9-N2 | CONFIRM | Manual. |
| 61 | Phase 5 · L770 | "`SendEmailDialog.vue` is not changed (shared with POs, statements, reminders)." | (silent) | ADD | Invariant: the send windows for purchase orders, statements and reminders are unchanged. Manual. Compare with production per Rule 141. |
| 62 | Phase 5 · L768; §1 Accepted 12 · L367 | "`openInvoiceCreatedPaid(target?)`: M6 when billed to someone else, else today's text; \"Open Payments\" (uppercase) when `seeApArData() && canView('customers')` → `CustomerPaymentsTab` of the Bill To (self → customer)" / "Accepted 12 — … Reverse Warning capitals" | S11-R5, S11-R6, S11-R7 | CONFIRM | Capitals: see §4. Manual. |
| 63 | §7 · L893 | "reverse + change Bill To + re-invoice → same number" | S11-R2, S11-R3, S11-R4 | CONFIRM | Manual. |
| 64 | §1 FYI · L355 | "Reverse auto-voids open credits" | S11-R1 ("as today") | CONFIRM | Today's behaviour, kept. Manual (regression). |
| 65 | §3 D9 · L410; Phase 7 · L836 | "the Customer chip is local state (not saved to the account) so it resets per asset" / "kept out of `useReportFilters`' account persistence" | S14-R7 | CONFIRM + ADD | **ADD:** the Customer filter is never remembered. It resets even when you leave and come back to the **same** asset, while the Status filter is remembered as today. Manual. |
| 66 | Phase 7 · L836 | "drop `company_id` for non-imported lists (imported keep it)" | S14-R1, S14-N1 | ADD | Case: with Imported in the Status filter, only the current owner's imported work orders list, as today. Manual only where imported work orders exist; a tester cannot create imports. |
| 67 | Phase 7 · L836 | "chip def copied from `WorkInProgressReport.vue:851-863` (searchable > 8, \"Search customers\", \"All customers\"), disabled + cleared with Imported (S14-N1); options query (error → \"All customers\" only); \"Bill To\" column after Customer when `has_bill_to_rows`" | S14-R2, S14-R5, S14-R6, S14-N1, Story 14 error handling | CONFIRM + ADD | **ADD:** the "Bill To" column sits right after "Customer". Manual. |
| 68 | §5 · L521; Phase 7 · L825-827 | "`(wo.company_id IN (:ids) OR NULLIF(wo.bill_to_company_id, wo.company_id) IN (:ids))`" / "`hasBillToRows(criteria)`" / options "UNION customer / Bill To" | S14-R1, S14-R3, S14-R4, S14-R6 | CONFIRM | Manual. |
| 69 | Phase 7 · L828 | "\"Customer\" = the Bill To's current name … Last column \"Service Customer\" (saved name, Q6), blank when self" | S19-R5, S19-R6, S19-N1, S19-N2 | CONFIRM | Manual (export the CSV and read it). |
| 70 | Phase 6 · L801-802 | "receivable company (estimates too — current Bill To, Q6)" / "IBS number = `CASE WHEN i.bill_to_ibs IS NULL THEN co.ibs ELSE NULLIF(i.bill_to_ibs,'') END`" | S19-R1, S19-R1a, S19-R2..R4, S19-N4 | CONFIRM | Manual where the location uses IBS (remit-to and "(IBS#: …)" on the document). The batch part needs the IBS batch screen. |
| 71 | Phase 6 · L795-797; §3 D17 · L432 | "customer = `Invoice::getReceivableCompanyId()` (S17-R1 …)" / "refusal + Unexported report with msg Q1 text and a new `ErrorCode`" / "`UnexportedItemCustomerNameFetcher` … join on `COALESCE(i.bill_to_company_id, i.company_id)`" / "Every other caller … keeps today's post-with-EQB094-warning path unchanged" | S17-R1, S17-R4, S17-R4a | CONFIRM + ADD | **ADD:** the Unexported report names the Bill To as the customer for a held invoice. Needs a QuickBooks sandbox. Manual only if one is connected. |
| 72 | Phase 6 · L798; L813 | "`Invoice::getReceivableCompanyId()` instead of `$invoice->getWorkOrder()->getCompanyId()` (S18-R1/R2, D18)" / "create a bill-to invoice, confirm the hub shows it under the Bill To, then a payment" | S18-R1, S18-R2, S18-R5 | CONFIRM | Needs AccountingHub's own screen. Manual only with AccountingHub access, otherwise API or developer. |
| 73 | §3 D10 · L414-421; Phase 6 · L790-792 | "`invoice.company_id IN (:ids) OR invoice.bill_to_company_id IN (:ids)`" / "Portal payments already post by the invoice's `customerAccountId`" | S16-R1..R5, S16-N1 | CONFIRM | Manual with a portal login and the portal-app release. |
| 74 | §3 D19 · L440; §5 · L516, L530 | "`POST /api/external/customer-portal/deposits/check {work_order_id, bill_to_company_id}` → 200, or 422 msg G3 … Both endpoints answer every refusal, including an unknown or foreign work order, with 422" | S16-R7, §8 G3 | CONFIRM + ADD | Portal message: CONFIRM. **ADD (API):** 200 on a match, 422 G3 on a mismatch, 422 for an unknown or foreign work order, nothing recorded. |
| 75 | §1 Q10 · L352 | "OK, window accepted; written into the PRD as S16-E1 (v17)" | S16-E1 | CONFIRM | A timing race a tester cannot cause. Proposed NOT_TESTABLE (already in the brief). |
| 76 | §1 FYI · L355; Phase 4 · L718 | "Public API invoice create is disabled today" / "echo the guard message (S19-R10; route still disabled)" | S19-R10 | CONFIRM | Caveat for the API section: while the route is disabled, any create is refused, so a refusal proves nothing about Credit Hold. Hold the S19-R10 API case ("route disabled") or note it. The PO accepted the FYI on 24 Nov. |
| 77 | §5 · L531; Phase 7 · L829-831 | "`bill_to_company_id` (effective, never null); work-order and invoice lists accept `bill_to_company_id` filter (malformed → 400); changelog entry; `bill_to` block now names the Bill To" / "`(t.bill_to_company_id = :bt OR (t.bill_to_company_id IS NULL AND t.company_id = :bt))`" | S19-R7, S19-R8, S19-R9, S19-N3 | CONFIRM + ADD | **ADD (API):** on a self-billed record, `bill_to_company_id` equals the customer's id (never null). Filtering by customer X returns X's self-billed records **and** the ones billed to X. A malformed id → 400. |
| 78 | §5 · L509, L523; §3 D6 · L407 | "`POST /api/customers/{id}/default-bill-to` … 200 `{data:[]}` … 404 foreign id; 400 msg D3" / "missing key = unchanged; `null` = clear; present without `MANAGE_DEFAULT_BILL_TO` → 403" | Key decision Permissions, S2-N1, Story 1 error handling | ADD (API) | API: 403 without AP/AR. A missing key leaves the default; null clears it. A foreign id → 404. Counter Sale → 400 with the D3 texts. |
| 79 | §5 · L513; NFR-005 · L333 | "`POST /api/work-orders/change-bill-to` … 409 `billToLockedInvoiced` (M4) / `billToLockedDeposits` (M1); 400 msg D3; 404 foreign id" / "WO Bill To change needs WO Create & Edit (WO) or Part sales / WO Create & Edit (part sale)" | S5-E1, S5-E2, Story 3 error handling, Permissions | ADD (API) | API: codes and texts per case. Permission is by document type. Counter Sale → 400 D3. |
| 80 | §5 · L524; §3 D13 · L428 | "Customer delete: … 409 `customerIsDefaultBillTo` (msg D8 text)" / "The msg D8 409 carries the message only" | S12-R1, S12-R8, §8 D8 | ADD (API) | API: 409 with the D8 text and no list; the list comes from `pays-for`. |
| 81 | §3 D12 · L427; NFR-006 · L334 | "`{\"errors\":[{\"<code>\":\"<message>\"}]}`" / "Every user-facing refusal is HTTP 400 or 409 … **Exception:** msg G3 on the portal deposit endpoints is 422" | §8 messages | ADD (API) | API: the error envelope, the codes and the status per refusal. |
| 82 | §5 · L510-511, L515, L520-522, L525 | `pays-for` `{collection:[{id,name}]}` A–Z; `remove-as-default-bill-to` → `{clearedCount}`; vehicle customer options `[{value,label}]` A–Z; WO view `bill_to_deposit_lock {…}`; customer view `pays_for_count`, `is_system_default`; invoice `receivable_company_id` "never null" | S1-R9, S12-R5, S14-R3, S5-R7 | ADD (API) | API: response fields and their order. |
| 83 | §3 D16 · L431; §5 · L521 | "The OR filter on the shared listing is refused (400) without `vehicle_id`" | (silent) | ADD (API) | API: the filter without `vehicle_id` → 400. A malformed id → 400. |
| 84 | NFR-001 · L329; §9 · L937 | "a foreign id is a 404, never a cross-tenant read" / "Delete-payer checks are organization-scoped" | (silent) | ADD (API) | API: ids from another organization → 404. A payer in another organization never blocks a delete. Needs two test organizations. |
| 85 | §5 · L532; Phase 8 · L857; §7 · L898; D22 · L452-459 | "Their response shape is unchanged." / "rows with `default_bill_to_company_id` / `bill_to_company_id` set: 200, no new key in the response (D22)" / "Pages with Bill To data load: Customers list, asset Invoices tab …, contact view" | (silent) | ADD | **Manual:** the Customers list, the asset Invoices tab and a contact's page load normally when Bill To data exists. **API:** 200, with no new key. The rollback half is not testable (§5). |
| 86 | §1 Accepted 7 · L362; §3 D15 · L430 | "reversed old-style deposits never lock or count in M1 … non-reversed legacy deposits DO count" | S5-R4, S5-R7 | ADD | Old-style deposits cannot be created any more. Manual only where such data already exists on the test environment. Otherwise developer. |
| 87 | Phase 3 · L690; NFR-005 · L333 | "`canChangeBillTo(cardType)` (same rule as `canEditAuthorizer`, a local computed in `CustomerCard.vue:416-423`: copy the rule, it isn't exported)" | Permissions ("Changing a work order's Bill To needs 'Work orders → Create & Edit'; a part sale's needs 'Part sales → Create & Edit' or 'Work orders → Create & Edit'"), S3-N1 | CONFIRM | Watch item: the screen borrows the Authorizer rule. The permission-matrix cases follow the PRD's permissions exactly, so a mismatch would show as a failure. Manual. |

**Counts (script-checked):** 87 rows. **CONFIRM 56** (40 plain, plus 16 "CONFIRM + ADD", where the extra detail is listed in the case
column). **ADD 25** (18 plain, 7 API-only). **DIVERGE 6** (3 already closed by a later PO ruling in PRD v19/v21, 3 open: rows 2, 38, 39).
- Plain ADD rows: 9, 10, 19, 24, 30, 36, 37, 40, 41, 52, 54, 59, 61 and 85 are manual and settable. Row 42 needs the portal and a test
  gateway. Row 66 needs existing imported work orders. Row 86 needs existing old-style deposits. Row 33 is API.
- ADD rows for the API section: 33, 74, 77, 78, 79, 80, 81, 82, 83, 84, and the API half of 85.
- Manual-settable ADD detail inside "CONFIRM + ADD" rows: 16, 17, 22, 23, 26, 34, 45, 46, 47, 56, 58, 65, 67. Row 71 needs a QuickBooks
  sandbox.

### DIVERGE items, with both sides quoted
| # | Plan says | PRD v21 says | State | Case meanwhile |
|---|---|---|---|---|
| 2 | D23 L460: "describe the **active invoice's** Bill To, like the receivable fields in D18 (NULL = self)." | S5-R1a: "While Invoiced, the field shows the invoice's Bill To, even if Change Customer has since moved the work order's Bill To (S6-N1)." S3-R2: "The field reads "This customer" when the customer pays for itself, otherwise the Bill To's name." | Open. PO confirmation recommended. Recommendation: option (a), the field names the original customer. | Self-billed invoice, then Change Customer → the locked field shows the **original customer's name**, not "This customer". |
| 5 | D2 L403: "Self-billed documents stay self-billed across Change Customer for free (S6-N1)."; L615 "invoiced — same rules in every status, Q9" | S6-R1: "… it follows to the new customer's saved default, else the new customer. On an Invoiced document, a self-billed Bill To stays self-billed instead (S6-N1)." | Closed by ruling: Chris Ward, 27 Nov (v19). FYI to engineering. | Open → follows the new default. Invoiced → stays self-billed. |
| 7 | L731: "prompt copy in `CustomerWarningDialog.vue` unchanged" | S7-R5a: "When they check the saved default Bill To, they name it (N1, N2); otherwise they read as today." | Closed by ruling: Chris Ward, 30 Nov (v21). FYI to engineering. | N1 and N2 word for word. |
| 11 | L887: "except the six PRD release-day items"; L744/L891 "self-billed invoice pixel-unchanged" | Release day lists 8 items. S8-R7: "… reads "Remit Payment To", whether or not a Bill To is used." | Closed by ruling: v19 (27 Nov). | The 8 items. The legacy heading changes on self-billed documents too. |
| 38 | D18 L439: "the same path today sends a self-billed invoice's payment to the *new* customer's account after Change Customer; this fixes that too" | Release day: "These are the only changes a shop can see on release day" (8 items, this is not one). S10-R4: "A payment settles only invoices owed by the paying customer". | **Open: PO question.** Recommendation: accept it and add it to the release-day list, because it is S10-R4 applied to self-billed invoices. | Follows S10-R4: the payment lands on the account that owes the invoice. |
| 39 | D18/D19 L439-440: the deposit check "compares `bill_to_company_id` with the work order's current receivable", which is the invoice's once Invoiced | S16-R7: "If the work order's Bill To has changed since, paying the link is refused with G3 before any card is charged; no deposit is recorded." S10-R2: "A deposit is taken on the account of whoever is the Bill To when it is recorded." | **Open: PO question.** Recommendation: on an Invoiced work order, "Bill To" means the invoice's Bill To, consistent with S5-R1a. | Held until answered. Not manual unless the portal and a test gateway exist. |

## 4. Specific items settled

### D20: re-lock while Create Invoice runs → **ADD** (no conflict with the PRD)
- Plan, L441: "No new "Bill To changed, reload" refusal at invoice creation. The PRD has no copy for it, and none is needed: under the
  work-order row lock the guard re-runs on the **current** Bill To (Credit Hold → msg M2, PO rule), and the invoice is built for that Bill To.
  A stale page simply invoices the current Bill To, which the refreshed page then shows."
- Plan, L443-446 (rev 4): "After `refresh()` under the work-order lock, the handler re-reads the receivable." / "If the receivable moved, it
  locks the **current** receivable's account before reading or writing it. The lock order stays work order → account (NFR-004)." / "The
  customer-changed refusal stays as today."
- Jira SV-13231 (L932 of the ticket file): "A Bill To change while Create Invoice runs: the invoice and its balance land on the current Bill
  To's account (tests cover the re-lock, tech plan D20)."
- PRD: S7-R9 "If Create Invoice is reached anyway or the server refuses it, M2 shows as an error toast with a "Change Bill To" button, and no
  invoice is created." S7-R10 "The server refuses an invoice for a Bill To on Credit Hold with M2, however the Credit Hold term is
  capitalized." S7-R4 (PO rule). S11-R3 "Invoicing again bills the current Bill To with its current terms and PO rules." The PRD says nothing
  about a page that is out of date.
- Verdict: **ADD**. The PRD is silent, and the plan's behaviour does not contradict it. The locking itself cannot be seen. What a tester can
  see, in manual cases with two browser tabs on the same work order:
  1. Tab 2 changes the Bill To from A to B. Tab 1, not refreshed, clicks Create Invoice → the invoice bills **B**: B's name and address in
     the Bill To block, and the invoice on B's Invoices tab, not on A's. No "reload" message appears.
  2. Same, but B is on Credit Hold → M2 error toast with "Change Bill To", no invoice (this is also S7-R9 and S7-R10, so CONFIRM).
  3. Same, but B requires a PO and Customer PO is empty → "Customer PO is required." (S7-R4).
  4. Tab 2 changes the **customer** → tab 1's Create Invoice is refused as today (row 41; compare the text with production).
- No PO question needed. Optional FYI: invoicing a Bill To other than the one on screen without telling the user is a design choice the PO
  may want to know about.

### D21: deposit taken under the old payer after Reverse and re-invoice → **ADD** (consistent with the PRD)
- Plan, L447-451: "Deposit auto-apply draws only deposits on the invoice's own account." / "**Today:** `AutoApplyDepositsService` (~:125)
  takes every active deposit on the work order." / "**Risk:** a deposit held by one payer could settle another payer's invoice. That happens
  after a rollback, and in this release via Invoiced → Change Customer (Q9) → gateway deposit on the invoice's receivable (D18) → Reverse →
  invoice again to the new Bill To." / "**Fix:** filter by the invoice's `customer_account_id`. Deposits on any other account stay HELD, and
  the msg M1 lock already shows them (S5-R4, S10-R9)." / "**Effect today:** none for a work order whose deposits all sit on one account."
  Checklist L899: "Re-invoice after Reverse when the work order holds a deposit taken by another payer: the deposit stays HELD and is not
  applied (D21)."
- PRD: Key decision "A deposit belongs to the Bill To it was taken under and never moves between customers." S10-R9 "A payment can use only
  deposits and credits held by the paying customer". S5-R4 "While deposits are held on an Open document, the field is read-only with M1 as
  its tooltip." S11-E1 "A deposit taken under the wrong Bill To must be reversed and taken again under the new Bill To (M1 says so)."
- Verdict: **ADD**. The PRD never mentions auto-apply at invoicing, but the plan carries out its key decision. Case: after Reverse and
  invoicing again to B, the deposit held by A is **not** applied: the new invoice's balance is the full total, and the deposit stays on A's
  Deposits tab, not applied.
- Can a manual tester set it up? **Only with the customer portal and a test card gateway.** The plan's only in-release path needs a gateway
  (portal) deposit recorded on an Invoiced work order after Change Customer. Staff cannot take a deposit there (the PRD state table says "As
  today"). On an Open work order, M1 and S6-R3 block every path that would leave a deposit with another payer. The path also runs into the
  open DIVERGE 39: whether the portal accepts that deposit at all. Hold until DIVERGE 39 is answered. Otherwise mark it as a
  developer-only check.

### D22: Phase 0 rollback prep → **not a manual test** (one forward-looking ADD)
- Plan, L452-459: "the new BINARY(16) columns break the three handlers that `SELECT t.*` on their tables …" / "A raw 16-byte value makes
  `JsonResponse::setData()` throw (500), only on rows where the value is set. … The feature release can strip them itself, but **the previous
  release cannot**: after a rollback, any customers page, asset invoice list or contact invoice list holding a Bill To row returns 500
  (NFR-003)." / "Fix (Phase 0): a separate small PR, released **one release before** Bill To … The alternative is to fold it into the feature
  PR and accept the rollback gap in §8. The rollback rule makes the prep release the default." L914: "Without it, they return 500 on those
  rows until roll-forward."
- Status: the plan still lists it as open ("[You] D22 — approve the Phase 0 prep PR … or accept the rollback gap in §8", L6). Jira
  SV-13498 (updated 27 Nov) is the Phase 0 verification task, so it has very likely been taken up.
- PRD: nothing. This is release engineering. The PRD only says the feature ships with no flag.
- Verdict: the rollback part needs the previous release deployed onto data the new release wrote, so a manual tester cannot test it. It is
  the developers' and release owner's check (SV-13498). It is **not** a PO item; the decision belongs to engineering. A QA case can check
  the forward half (row 85): the Customers list, the asset Invoices tab and the contact page load normally with Bill To data. Worth telling
  the QA lead as a release-risk FYI: if Phase 0 did not ship one release earlier, a rollback breaks three pages.

### D23: the locked field shows the invoice's Bill To (PRD S5-R1a) → **CONFIRM** (one edge DIVERGE, row 2)
- Plan, L460: "while a work order or part sale is Invoiced, the details' `bill_to_company_id` / `bill_to_company_name` describe the
  **active invoice's** Bill To, like the receivable fields in D18 (NULL = self). The locked field then names who the invoice bills, which is
  what msg M4 says. Once the invoice is reversed, the field shows the work order's Bill To again (S6-N1). The audit log and Change Customer
  keep using the work order's own value."
- PRD v21 S5-R1a (new 27 Nov, "Milan's tech plan sign-off follow-up 10. Chris ruling."): "While Invoiced, the field shows the invoice's Bill
  To, even if Change Customer has since moved the work order's Bill To (S6-N1). After Reverse, it shows the work order's Bill To."
- Verdict: **CONFIRM**. The plan's Q12 FYI became PRD text. Q12 is closed.
- Edge (row 2, DIVERGE): "(NULL = self)" on a **self-billed** invoice after Change Customer would make the field read "This customer", but
  the invoice's Bill To is the original customer, so under S5-R1a and S3-R2 the field should name it.
- Related ADDs: row 36 (the log uses the work order's value) and row 37 (badges and balance follow the invoice's Bill To).

### Q11: payment on a held QuickBooks invoice (PRD S17-R4b) → **settled by the PRD; the plan's leaning (b) CONFIRMED**
- Plan, L353: "Payment sync finds the QuickBooks customer by name … and skips invoices missing from QuickBooks. So the payment posts
  **unapplied to the same-name QuickBooks customer that is linked to another ShopView customer** … **Open.** Options: (a) accept, as S17-R4a
  reads ("payments … sync exactly as today"), and document it beside msg Q1; (b) also hold the payment on the Unexported report while its
  invoice is held for msg Q1, and send it once the invoice goes. Engineering leans (b)". L438: "Phase 6 implements whatever Product answers
  in Q11." L796: "option (b) holds the payment on the Unexported report until its invoice is sent".
- PRD v21 S17-R4a: "Every other document sent to QuickBooks for that customer (an invoice billed to its own customer, payments other than
  S17-R4b, deposits, credits, refunds) syncs exactly as today." S17-R4b: "A payment on an invoice held by S17-R4 is not sent either. It waits
  on the Unexported report with that invoice, its reason reading Q2, and is sent once the invoice is. A payment that also pays other invoices
  waits as a whole. If the invoice is marked as exported instead of being sent, the payment is not sent on its own; it stays on the
  Unexported report for staff to export or mark as exported." §8 Q2: "Waiting for invoice [number] to be sent to QuickBooks. It is sent once
  that invoice is."
- Change log: 27 Nov "New S17-R4b … Milan's tech plan sign-off follow-up 9. Chris ruling."; 30 Nov "S17-R4b: the waiting payment's
  Unexported reason is new message Q2; a held invoice marked as exported leaves its payment for staff to handle. … v21."
- Verdict: the Product answer is option **(b)**, plus three details the plan does not have: the Q2 reason text, "waits as a whole", and
  the marked-as-exported rule. The plan's "posts unapplied" text describes the code **before** the decision. Its readiness block and its §1
  copy of S17-R4a (v18) are stale. Cases follow S17-R4b with Q2 word for word. They need a connected QuickBooks (Intuit) sandbox; without
  one they cannot be tested by hand.

### Button capitals in the Reverse "Warning" window (PRD S11-R6) → **plan CONFIRMS the PRD**; the design question stays
- Plan, L768: "\"Open Payments\" (uppercase) when `seeApArData() && canView('customers')`". L367: "Accepted 12 — "Remove As Default Bill To"
  label; Reverse Warning capitals | Accepted".
- PRD S11-R6: "The window has an "Open Payments" button beside "Close". … The window shows its buttons in capitals, as it does today."
- Verdict: **CONFIRM**. The plan builds it in capitals, and Product accepted "Reverse Warning capitals" in the PRD review.
- The design still shows title case on every page 5 picture, so the design-vs-PRD question **q18** (draft question 18) stays open. The tech
  plan does not settle it, but it backs answer (a).
- Extra point for q18: PRD §8 opens with "Buttons and column headers are listed as they render (Title Case)." This sentence was already in
  the 14 Nov copy. It is how the PRD writes button names, not a rule about display, but a reader could take it the other way. Worth one line
  in the question.

### Legacy Customer block address format (PRD S8-R3) → **plan is silent; nothing settled**
- Plan, L186 (its copy of S8-R3, the same text in v18 and v21): "The Customer block prints the address line by line in the same format as
  the Bill To block: street, Address 2 when filled, then city, province or state and the postal or ZIP code. Missing parts drop out. With no
  address on file, it prints the name alone." L720: "Customer block (name + address line by line, no phone/unit) only when
  `serviceCustomer`; … legacy add-only". L744: "legacy: the middle Bill To block's text centered".
- Verdict: **CONFIRM** at the level of the requirement. The plan says nothing about the city, province and postal-code punctuation, or
  about copying the legacy Bill To block's comma format. Question **q19** (draft question 19, design pictures vs S8-R3) stays open. Cases
  follow S8-R3. The held design-version case stays.

## 5. Not testable by a manual tester (listed so nothing is dropped)

| Plan item (lines) | Why not manual |
|---|---|
| §4 schema: three migrations, new columns, indexes, `ALGORITHM=INSTANT`, no foreign keys, Doctrine mappings, value objects (L463-501, Phase 1 L556-579) | Database and code structure. No UI effect apart from the behaviour already covered above. |
| NFR-002 bounded reads and indexes; §9 hot read paths, index merge, `LIMIT 1` probes (L330, L922-931) | Performance internals. A person cannot notice them at test-data volumes. The one visible limit (50 options) is row 23. |
| Bill To search debounced 300 ms (L934) | Too short for a person to measure reliably. |
| D7 reader vs writer database, replica choices (L408, L932) | Infrastructure. Replica lag cannot be produced on demand. |
| NFR-004 lock order (work order → account), row locks, `FOR UPDATE` (L332, L443-446, L755) | Concurrency internals. Only their effects are testable (rows 27, 40, 41). |
| NFR-007 `bill_to == company` read as self (L335, L591-594, L915) | Arises only after a rollback to the previous release. |
| D22 / Phase 0 rollback prep; §8 rollback plan and runbooks (payments taken on the payer's page, reversing and retaking deposits, not re-syncing held QuickBooks items, empty log label, Sales report names) (L452-459, L540-552, L901-918) | Needs the previous release deployed onto new-release data. This is a release and operations check (SV-13498), not QA. The forward half is row 85. |
| NFR-008 / D5 AccountingHub contract: v3 schema validation, README prose, PATCH bump 1.24.0 → 1.24.1, `tools/accounting-contracts.sh` (L336, L406, L800, L809) | Contracts package and CI gate. AccountingHub's own screen is row 72. |
| Webhook payload `billToCompanyId`; portal resources' `billTo {id,name}`; `HistoricalReplayEvidenceFetcher`, `IbsCatchUpSourceFetcher` (L530, L790-792, L799) | Internal payloads between core and the portal or hub. An API tester can check them only with access to the webhook receiver. The UI effect is rows 73-74. |
| D15 `DoomedTableWriteSurfaceTest::ALLOWLIST` entry (L430, L677) | Architecture test. The behaviour is row 86. |
| D1, D11, the `/loop /implement` routing, the design-access note, the "do not read the demo branch" note (L58-69, L402, L426) | Process. |
| Remove-as-default skips the audit stamp listener (L934) | The plan says no screen or Public API shows that field. Nothing to see. |
| The portal's BINARY(16) exposure (the portal owner confirms nothing serializes whole rows) (L425) | A portal-owner code check. |
| SV-12051 follow-up refactor tickets; Phase 8 hardening (`MapIdScopedResolutionBaseline`, malformed-input tests, `vue-tsc`) (L680, L760, L848-863) | Code quality and developer tests. |
| Every unit, integration and Vitest list; static, smoke, migration and compile gates; developer browser walks (each phase, §7 L878-885) | Developer verification. The browser walks overlap the manual cases above and were used as evidence for rows 13-87. |
| §10 traceability and §11 verification tickets (L942-1162) | Planning metadata. Note that it claims "191 PRD requirement IDs … PRD v18". PRD v21 has 193 (S5-R1a and S17-R4b are not traced). |
| Error states that need a forced server failure (save, list or search failure, options failure) (L652, L650, L836) | A tester cannot force a server failure (QA lead, 10 Nov 2026). |
| S16-E1 race (L285, L352) | A timing window of a few seconds. Already proposed as NOT_TESTABLE. |
