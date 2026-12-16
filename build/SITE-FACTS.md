# SITE FACTS — what is switched on, connected and different on each test site (Rule 156)

Short, current, one block per site. The session-start hook prints this file, so every session sees it before it touches a site.
**Read the block for a site before any probe, verdict, "new behaviour" or Blocked on it. Anything new learned about a site goes here in the same pass.**
Each line: the fact · since when · where it is written up. Keep a line short; the detail lives in the learning it points to.

## qb1 — https://qb1.qa.shopview.com (API sv12289api) · Bill To QA site · TMS run 62
- Organization: **Iron Ridge Truck & Trailer Repair**; test location **Fort Worth Fleet Center** (pages/records outside it do not open — btui ensureLoc). Same backend and org as sv12289.
- **Accounting Hub is LIVE** for Iron Ridge (Go live 10 Dec 2026, L0807; Dipesh confirmed in the Bill To Slack thread). New invoices and payments go to Accounting Hub on their own; sync can lag minutes after a big import. Pages: https://qb1.qa.shopview.com/accounting
- **15 Dec 2026 ~18:00–19:16 UTC: the Accounting Hub service was DOWN on the QA sites** — `GET /api/accounting/invoices` → HTTP 502 "The accounting service is currently unavailable." (twice, 3 s apart; `/api/customers` 200 and `/api/accounting-onboarding/status` 200 "completed" on the same session; `run62/ah_probe.mjs`, ev/ah-probe-1215.txt). New invoices 20922–20924 never reached it. Re-probe before any Accounting Hub verdict.
- ⇒ **Reverse is blocked on any PAID invoice** ("This action is blocked because this transaction is linked to other accounting activity.") — `GET /api/accounting-restrictions/invoice/<id>` → reverse blocked, kind "dependency". Unpaid invoices can still be reversed. Seen from build v26.50.1-3fedf87 (14 Dec 2026, L0842). To see screens as a company WITHOUT Accounting Hub (e.g. the reverse Warning window "Open Payments" / "Close"), hide "Accounting" in the test browser only: `NOACCT=1` in sdF.mjs (filters localStorage organization_features and every later write of it) — nothing changes for the company (L0844). Do NOT switch the org feature off: it would stop Accounting Hub syncing for everyone on the site.
- **QuickBooks** connected: companies **QA 1 CA / QA 1 US** (L0767, L0768, L0803, L0804). First QuickBooks send for a new customer fails once (SV-14103). QuickBooks sign-in is ours to ask for only if a test truly needs QuickBooks itself.
- Sign-in: dev quick-login with the one `sv_sso_session` cookie (/tmp/qa-cookies/qb1-sso.txt, btapi.mjs); lasts ~9 h. Admin key `admin`; only ONE organization reachable (playbook §X — a second org cannot be signed into).
- Build changes without notice: read `meta[name=app-version]` before posting results (L0812). 14 Dec 2026: v26.50.1-3fedf87; 15 Dec 2026: v26.50.1-6506083 (morning), v26.50.1-896bd82 (~08:37 UTC), v26.50.2-ab9ad31 (between 15:10 and 15:22 UTC). From 6506083 a LOCKED Bill To is a read-only block `[data-test-id=button_bill_to_locked]` (L0857).
- **Tiered Pricing is live** (14 Dec 2026, L0848): Settings → Pricing (/administration/pricing) → Tiers. Tier 2 "BT-S7-3 Tier ZZAUTOTEST" (General Matrix 10% markup) exists; only "BT-S7-3 Payer 4661" is on it. Every other customer is on "1 · Default".
- Records: seed*.json in build/bill-to/run62 (BT-<section>-<n> names, ZZAUTOTEST). Data drifts between runs — re-seed before blaming the build (L0836).

## sv12289 — https://sv12289.qa.shopview.com · same org and backend as qb1, the shop site the Customer Portal accepts
- Everything in qb1 above applies (Accounting Hub live, QuickBooks, Iron Ridge).
- **Customer Portal** works from here (portal deposit links, sign-ups via plus-addresses + Gmail, L0805, L0811). **15 Dec 2026: the portal (portal-1 = shopview-portal-feature-branch-xn74b9.laravel.cloud) runs the Bill To branch SV-12318-bill-to-customer-portal (6b96c21) — SV-14101/14102 fixes verified, QA Complete; SV-14105 deposit refusal + automatic reader refund verified (L0859).** Portal Settings: Payments → Payment Notifications switched ON 15 Dec with one test recipient (a plus-address of the QA lead mailbox, tag bt1327shop) so refund/payment emails can be checked.

- **Card reader (14 Dec 2026, L0849):** the portal has a Stripe test-mode simulated reader "ZZ BT simulated reader" for Fort Worth Fleet Center (portal → Settings: Point of Sale). Deposit window → "Charge on terminal" → "Send to Terminal" charges at once with a simulator card (no Interac card offered). Coming back to the tab clears the picked card/reader.
- **Card reader, 16 Dec 2026 (L0879):** an Interac card CAN be simulated (Stripe Terminal SDK simulator setting paymentMethodType interac_present, set from the test browser) and "do not tap yet" can be held in the browser. The refund button on portal Payments greys out for EVERY payment while the test account's "Available balance for refunds" is at or below zero (−$2.36 on 16 Dec; topped up to $21.31 with a $25.00 deposit on simulator card 4000 0000 0000 0077).
- **"Collect In Portal" needs an active location IN THE BROWSER** (localStorage `location`, written by the normal sign-in / the profile menu's location picker). A cookie-only quick sign-in leaves it empty → the button is greyed out with "No active location…" (L0859; e2e boot.ts writes it).
- **Portal admin = the shop's admin side** (Profile → Customer Portal: Deposits, Contacts, Settings, Payments); customer contacts have no admin role.

## Staging — https://app.staging.shopview.com
- **No Bill To yet** (checked 15 Dec 2026, v26.50.1-cfa5025, `bash build/bill-to/stg/billto_on_staging.sh` — no sign-in needed, qb1 as control; 11 Dec: v26.50.1-8b2eb72). 15 Bill To release-day tests wait as "Staging - …"; their before-values are in build/bill-to/stg/BEFORE-VALUES-STAGING.md.
- **Tiered Pricing is on Staging** (customer page shows "Work Order Tier 1 · Default", 15 Dec 2026). Before-data for the Bill To release: build/bill-to/stg/BEFORE-VALUES-STAGING.md §10–§11 (Rule 160); re-read with `node build/bill-to/stg/s03_recheck.mjs`.
- Sign-in: borrowed session cookies from the QA lead (stg_session.mjs, L0809); feature-gated pages need localStorage organization_features (L0748).

## Production — https://app.shopview.com
- Dummy data, CRUD allowed, no cleanup (Rule 107). No Bill To. Used for "same on production?" checks (Rules 121, 143, 146).
