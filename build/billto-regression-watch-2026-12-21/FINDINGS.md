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
