# The Bill To customer-portal stories (PRD S16-R1…R7) are not in the customer portal's code — 10 Dec 2026 ~16:10 UTC

**Why this file exists:** before filing any Customer Portal defect (QA lead 10 Dec: file portal/AccountingHub defects without waiting, but only
real ones), `genuine_gate.py` check C11 asks for proof that the build tested contains the feature. It does not — so NO portal defect is filed and
the portal tests stay Blocked.

- **Main app (qb1 build eb2962681, /home/user/sv-qb1):** does its half. `api/src/External/CustomerPortal/CustomerPortalInvoiceCreatedNotifier.php`
  sends the portal `invoice.created` webhook with `billToCompanyId` — commented "SV-12289 (Bill To, S16-R3, D10): the customer the invoice bills,
  whose portal contacts get the email". The deposit check `POST /api/external/customer-portal/deposits/check` (S16-R7) exists
  (`CheckDepositController.php`).
- **Customer portal (repo ShopView/shopview-portal, read-only, read 10 Dec):** every branch changed since 25 Nov — `develop` 48699f3 (9 Dec),
  `main` caddb13 (10 Dec), `adyen-feature-branch` a7431d5 (10 Dec), `SV-13103-payment-links-portal` f458384 (9 Dec) — and `feature_branch`
  ac2a9c9 (May): **zero** uses of `billToCompanyId` / `billTo` / `bill_to_company`; **zero** calls to the main app's `deposits/check` (the only near hits are the portal's own `deposits/checkout-session`, DepositController.php:192 / CollectDepositModal.vue:451). No branch is named for
  SV-12289. `app/Jobs/Webhook/HandleInvoiceCreated.php` reads only `companyId` (the customer the work is for) and emails that customer's
  `portalContacts()`.
- **Observed (296803, 10 Dec 15:38 UTC):** invoice S12289-20295 (work for "BT-S16-3 Fleet", Bill To "BT-S16-3 Payer") → the "New Invoice Ready"
  email went to the Fleet contact's address ("Hi BT-S16-3 Fleet"); none to the Payer contact — exactly what that handler does.
- **Developer (Dipesh, Slack, 10 Dec):** "the portal build on sv12289 doesn't have the Bill To portal changes (S16-R1 to S16-R6) yet … I'd hold
  off on raising defects" — now proved from the code, not taken on trust.

Verdict: portal tests 296798–296805 + 370913 are **Blocked — the portal's Bill To work is not built yet**; re-test when a portal build that uses
`billToCompanyId` exists. Re-check command: `git ls-remote` + shallow fetch of recent branches, `git grep -i billToCompanyId`.
