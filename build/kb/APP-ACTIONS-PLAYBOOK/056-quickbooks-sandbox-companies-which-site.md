## QUICKBOOKS — the QA lead's sandbox companies and which ShopView site each one serves (proven 2026-12-09)

**The QA lead's Intuit login holds SIX QuickBooks sandbox companies.** A cookie export from him opens whichever one he last used, which is often NOT the one the site under test syncs to. Always match by data before testing (L0768, L0746).

| QuickBooks company | Company id | Serves (proven) |
|---|---|---|
| **QA 1 CA** | 9341457601009222 | **QA site qb1.qa.shopview.com — Fort Worth Fleet Center** (country CA, New Brunswick — the Texas-sounding name misleads). Documented by the QA lead's rule (qb1 + CA ⇒ QA 1 CA) and supported by data: its invoices S11401-17580…17583 (26 Oct 2026) are for A & J Truck & Trailer Repair / Aberdeen Diesel Services LLC, names that are on qb1 Fort Worth's QuickBooks list and are NOT Intuit sample names. No invoice from qb1's CURRENT data (S3-…, P3-…, S12289-…) is in it yet, so not proved by an exported record (9 Dec 2026) |
| QA 1 US | 9341457601040853 | not matched yet |
| QA 2 CA | 9341457601005884 | not matched yet (6 of 8 qb1 names — shared seed data, not the link) |
| QA 2 US | 9341457600987037 | not matched yet |
| Sandbox Company US f5a8 | 9341457694439760 | his developer sandbox (L0746) — NOT qb1 |
| STAGING Canada | 9341456794918254 | **Staging Heavy Duty - 9919** (QA lead, verified setup) — its invoice list holds S2-42835…S2-43020 (S2 = that location's prefix, L0746), seen 9 Dec 2026 on the **sandbox** host |

Earlier note (L0746) gave "CAN Staging" = 9341453626401695; that id now answers "Your company isn't showing up" for this login, so trust the table above and re-match when in doubt.

**🟥 QA LEAD'S MAPPING RULE (9 Dec 2026, his words summarised) — apply FIRST, then verify:**
- QA sites (sandbox host `sandbox.qbo.intuit.com`): `qb.qa.shopview.com` → QA US / QA CA · `qb1.qa.shopview.com` → QA 1 US / QA 1 CA · `qb2.qa.shopview.com` → QA 2 US / QA 2 CA. **US company for a U.S. location, CA company for a Canadian one — read the location's real country** (`GET /api/workplaces` → `country_code`, `state_or_province`); the location NAME can mislead (qb1 "Fort Worth Fleet Center" and "South Dallas Service Center" are both CA).
- Never assume a ticket-specific QA branch has QuickBooks — use the QB-enabled hostname from the handoff.
- Staging: Staging Heavy Duty - 9919 → STAGING Canada (verified); any other Staging location → confirm STAGING Canada vs STAGING US first, never assume. (His note says Staging uses the regular `qbo.intuit.com` sign-in; on 9 Dec 2026 STAGING Canada with Staging's S2- invoices was reached on the SANDBOX host through his login — raised with him, L0769.)
- Wrong company opened ⇒ switch (his route: Settings → Switch Company; the chooser route below also works). Company not listed ⇒ report the access gap, never substitute another company.
- "Connected" in Settings → Integrations → QuickBooks proves a connection exists, not which company.
- Uncertain ⇒ match an ALREADY-exported record (document number + date + amount) in QuickBooks. **Never disconnect, reconnect or export a new record just to identify the company.** Customer names alone are weak (Intuit sample names repeat across companies, L0746).
- **Before running any case, report: ShopView hostname · selected location · QuickBooks company · documented or independently verified.**

**How to find which company a site syncs to (no password ever typed):**
1. On the ShopView site: `GET https://<api-host>/api/bookkeeping/integration` with header `x-location-id: <location id>`. `authUrl` null ⇒ that location is connected; `data.customers` lists QuickBooks customer names (no realm id is returned).
2. `build/bill-to/b05_qb_pick.mjs` with `PICK="<company name>"`, `WHICH=<session file suffix>`, optional `NAMES='["…"]'` — opens `sandbox.qbo.intuit.com/login?deeplinkcompanyid=1` (an invalid id shows the **"Choose your company"** list), clicks the company, searches its Customers list, saves the session to `/tmp/intuit/qb-billto-<name>.json`.
3. The company holding all the names is the one. Copy its session to the file the tests use (Bill To: `/tmp/intuit/qb-billto.json`).

**Traps:**
- A session file that has since been used elsewhere lands on "Let's get you in to QuickBooks" — start from the **newest** saved `/tmp/intuit/qb-billto-*.json`, never the original export.
- `/app/switchCompany` answers "not authorized" — use the chooser route above.
- On Customers, the list's own search box is `input[placeholder="Search"]` (last visible); the top-bar search does not filter the list.
- Screenshots and page text of QuickBooks show his name ("Welcome, …") and email — never commit them (public repo).
