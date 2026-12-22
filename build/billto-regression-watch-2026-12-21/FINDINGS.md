# Bill To regression watch list — checked 21 Dec 2026: any genuine Staging-only story defect?

Source list: QA lead's artifact "Bill To: what to check before release" (12 items). Spec: Bill To PRD **Confluence v38**
(20 Dec 2026, Chris Ward, "S11-R5b: AccountingHub message on live organizations") — current, matches the list's own source.
Builds read live: Production **v26.50.3-108db2b**, Staging **v26.50.3-f7114a1** (same as the list).
Bill To defects already filed (SV-12289 stories): SV-14072/77/80/81/92/93/101/102/105 Merged to Staging; SV-14073/79 OBSOLETE;
SV-14445, SV-14207 Ready for Production.

QA-lead rule for this pass (21 Dec): raise a Story Defect ONLY for something reproduced that happens on Staging and NOT on
Production, 100% sure, under the right Bill To story, tag Chris Ward, simple steps, prod + staging annotated pictures.

## Result: NO story defect raised — nothing met "happens on Staging, not on Production, and is a defect against the PRD".

| # | Item | What I did | Verdict |
|---|---|---|---|
| 1 | Portal deposit check on every deposit | Staging: made S2-48426 (customer Test-SV-12289 BT-REL-3 Fleet, pays for itself), portal Deposits > Collect Deposit > $25 > Continue online > Card > Continue to checkout. The check ran (`POST /work-orders/{id}/deposits/checkout-session`) and opened Stripe Sandbox checkout "Deposit - Work Order #S2-48426 CA$25.00" — **no refusal message**. Our headless browser could not submit Stripe's Pay button (form filled, nothing happened), so the charge itself was not completed; the list's author saw DEP-4947 go through on 17 Dec. Production cannot take online deposits (Payments by ShopView not set up on the test shop). The two refusal messages (G4 / "out of date") cannot be produced from a screen. | **Works on Staging for a self-paying customer. Not a defect.** Product question 1. |
| 2 | Portal "payment received" email later | Not observable (no shop inbox, payment not completed). PRD silent on timing. | Not provable. Product Q7. |
| 3 | Older deposits on another customer's account | No screen builds such a job (needs pre-release history). | Not provable from the UI. Product Q2. |
| 4 | Invoice keeps old Parts/Total after a part credit | Built the same case on Production: **S1-2070** (Truck Hill 1, @QA11885): parts 0022 $180 + 546 $25.74, invoiced on screen, Issue Credit on 0022 (store credit $189.00). Staging: **S2-43575** (credit CM-4817 $42). **Both** show only the remaining part in the invoice's PARTS list while Line total / Parts / Total keep the invoiced figures (prod Parts $205.74 Total $407.77; staging Parts $300 Total $315), on the Finance tab, the PDF and (prod) the portal invoice. Exhibit `ev/item4-credited-part-prod-vs-staging.png`. | **Same on Production → NOT a Bill To / release regression.** No existing ticket found in one search. It is a pre-existing behaviour — raising it separately is the QA lead's call. |
| 5 | ACH verification link fewer contacts | Needs a bank payment awaiting micro-deposit verification + two contacts; not producible here. | Not provable. Product Q7. |
| 6 | Partly refunded deposit before recording | Needs a refund within seconds of payment. | Not provable. Product Q4. |
| 7 | Portal Customer PO > 255 | Typed 258 characters and Saved. **Production:** saved silently cut to 255 (read back after reload). **Staging:** refused with "The purchase order field must not be greater than 255 characters.", nothing saved. | Staging-only, but it is a clearer behaviour, not a fault. Not a defect. Product Q7. |
| 8 | Legacy "Remit Payment To" now filled | Staging prints the shop's details — what PRD **S8-R6** requires ("Remit Payment To always prints, filled with the shop's own details when no Remit To is set, as today"). The ", ," seen on Production came from invoices not made with Create Invoice (our SV-14079 closing comment, 10 Dec). Not re-rendered in legacy design by me this pass. | Staging matches the PRD. Not a defect. |
| 9 | New help sentence in portal batch help | Staging (shop admin) hover: "...An invoice showing "Billed to" is paid by another customer: filter by that customer to pay it together with their other invoices." Production shows no help icon there (Payments by ShopView not set up). PRD does not name this text. | Wording addition, not a fault. Product Q7. |
| 10 | Pay on behalf refused if contact moved | Race (move contact while portal page open + payment). Payment step not completable in our browser. | Not provable. Product Q7. |
| 11 | Other small portal changes | Code-review only per the list. | Not provable. Product Q7. |
| 12 | Older Complete job that already has an invoice | Needs pre-release data shape. | Not provable. Product Q5. |

Product's open-questions page (questions 1–7) was not located in Confluence; question numbers are as the list states.

## Test data left (no cleanup needed per ruling)
Production: S1-2070 (ZZAUTOTEST line, parts 0022 + 546, invoiced, credit $189 store credit, portal Customer PO = 255-char ZZPO…).
Staging: S2-48426 (estimate, Stripe checkout session opened, not paid).

## Gate / learning
- Learning (playbook): Stripe hosted checkout fields are in `js.stripe.com/v3/elements-inner-*` frames (`input[autocomplete=cc-number]`, `cc-exp`, `name=cvc`, `cc-name`, `name=postalCode`); in our headless browser the Pay button did not submit. Portal Collect Deposit = 2 steps (Continue online → Choose a payment method → Continue to checkout).
- `make-request` on production rejects `core_charge:0` ("This value should be greater than 0.") — omit it.
- Issue Credit dialog: focus+Space selected the FIRST row (0022) instead of the intended 546 — recorded honestly; the shape (two parts, credit one) is unchanged.

## 22 Dec 2026 ~13:00 UTC — "Bill To PRD Review" page for Chris (artifact 3jHq4V2ehRsfQ9enFaorU5, 7 cards, 0 answers)
Builds: Staging **v26.50.4-9ad9e84** (redeployed 11:01 UTC today), Production **v26.50.4-12df16c** (deployed 11:22 UTC today; still NO Tiered Pricing — tiers 404 — and NO Bill To fields, so still the "before"). PRD Bill To = Confluence v38 (20 Dec), unchanged.
| Card | What | Re-checked on the new builds | Defect? |
|---|---|---|---|
| 1 | Portal deposit checks with ShopView first | Staging: $25 portal deposit for S2-48426 (customer pays its own bill) reaches Stripe checkout, no refusal. Production can't take online deposits (setup incomplete). The two refusal messages can't be produced from a screen. | No — main path works; product decision |
| 2 | Older job's deposit on another customer's account | Needs pre-Bill-To data | Can't check |
| 3 | Payer locked once a job has a deposit | PRD states both: S5-R4 (held deposit locks) and S5-R8/S11-R2 (reversing the invoice unlocks). A PRD decision for Chris, not a build bug. Not re-observed | No (PRD question) |
| 4 | Partly refunded unrecorded payment blocks the next | Needs a refund to land before ShopView records the payment | Can't check |
| 5 | Older Complete-but-invoiced jobs | Needs pre-Bill-To data | Can't check |
| 6 | AccountingHub revenue under payer | AccountingHub — not tested (standing instruction: no Accounting testing for now) | Not tested |
| 7 | Small portal changes | Customer PO 258 chars: Production saves cut to 255 (S1-2070, read back 255); Staging refuses "The purchase order field must not be greater than 255 characters." nothing saved (S2-48482). Staging help adds the "Billed to" sentence. Items 1–3 code-only. | No — Staging is clearer, not a fault |
Verdict: **no story defect** — nothing reproduced on Staging is a bug; the changes are product decisions already on Chris's page.
Also on the new Staging build: **SV-14727 no longer reproduces** (S2-48445 portal Price Summary tax $3.77 / Total $104.83 = app) and **SV-14728 no longer reproduces** (New Part Request cost 1.005: dialog $4.04, saved cost 1.01 / sell $4.04, ZZ3E692267). Both tickets are TESTING STAGE (Stefan Vukovic, PR #5191 for 14728).

### 22 Dec ~15:00 UTC — card 6 (AccountingHub revenue) judged from the PRD + code, per QA lead "Yes if you believe it can reveal a story defect"
- PRD v38 Key Decision (line 117): *"AccountingHub receives the invoice under the Bill To, as QuickBooks does. … **Rejected:** sending both customers so AccountingHub splits the receivable from revenue … ShopView's own reports still credit the work to the customer."* + S18-R1/R2. So AccountingHub showing Bill To work under the payer is what the PRD decided; card 6's line "The PRD says revenue stays with the customer the work was for" leaves out this decision.
- Code (ShopView/shopview develop 350caf3f0c): `InvoiceCreatedPayloadBuilder::resolveCompany()` uses `Invoice::getReceivableCompanyId()` = `billToCompanyId ?? workOrder->getCompanyId()`; `billToCompanyId` is null when the customer pays for itself (`isBilledToSomeoneElse()`), so a self-paying invoice still goes to AccountingHub under the work order's customer exactly as before (S18-N1). https://github.com/ShopView/shopview/blob/350caf3f0c/api/src/Accounting/Outbox/Application/Service/PayloadBuilder/InvoiceCreatedPayloadBuilder.php#L740-L767 · https://github.com/ShopView/shopview/blob/350caf3f0c/api/src/Invoicing/Invoice/Domain/Invoice.php#L1228-L1241
- Verdict: a live AccountingHub test cannot reveal a regression (self-pay path unchanged by construction) and the Bill To path matches the PRD's decision → **no story defect; not tested live** (would only confirm the PRD). Card 6 is answered by the PRD itself.
- Also per QA lead (22 Dec): SV-14727 / SV-14728 — do NOT post QA results.
- 22 Dec, QA lead on withdrawing card 6: "Forget this" → card 6 left on Chris's page as it is. 2-item list (older job's deposit on another customer's account; older Complete-but-invoiced job): closed as "couldn't check", nothing to raise.
