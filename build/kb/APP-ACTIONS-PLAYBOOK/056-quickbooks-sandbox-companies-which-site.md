## QUICKBOOKS — the QA lead's sandbox companies and which ShopView site each one serves (proven 2026-12-09)

**The QA lead's Intuit login holds SIX QuickBooks sandbox companies.** A cookie export from him opens whichever one he last used, which is often NOT the one the site under test syncs to. Always match by data before testing (L0768, L0746).

| QuickBooks company | Company id | Serves (proven) |
|---|---|---|
| **QA 1 CA** | 9341457601009222 | **QA site qb1.qa.shopview.com — Fort Worth Fleet Center** (8 of 8 customer names match, 9 Dec 2026; Bill To) |
| QA 1 US | 9341457601040853 | not matched yet |
| QA 2 CA | 9341457601005884 | not matched yet (6 of 8 qb1 names — shared seed data, not the link) |
| QA 2 US | 9341457600987037 | not matched yet |
| Sandbox Company US f5a8 | 9341457694439760 | his developer sandbox (L0746) — NOT qb1 |
| STAGING Canada | 9341456794918254 | Staging Canada candidate — confirm by the same name match before use |

Earlier note (L0746) gave "CAN Staging" = 9341453626401695; that id now answers "Your company isn't showing up" for this login, so trust the table above and re-match when in doubt.

**How to find which company a site syncs to (no password ever typed):**
1. On the ShopView site: `GET https://<api-host>/api/bookkeeping/integration` with header `x-location-id: <location id>`. `authUrl` null ⇒ that location is connected; `data.customers` lists QuickBooks customer names (no realm id is returned).
2. `build/bill-to/b05_qb_pick.mjs` with `PICK="<company name>"`, `WHICH=<session file suffix>`, optional `NAMES='["…"]'` — opens `sandbox.qbo.intuit.com/login?deeplinkcompanyid=1` (an invalid id shows the **"Choose your company"** list), clicks the company, searches its Customers list, saves the session to `/tmp/intuit/qb-billto-<name>.json`.
3. The company holding all the names is the one. Copy its session to the file the tests use (Bill To: `/tmp/intuit/qb-billto.json`).

**Traps:**
- A session file that has since been used elsewhere lands on "Let's get you in to QuickBooks" — start from the **newest** saved `/tmp/intuit/qb-billto-*.json`, never the original export.
- `/app/switchCompany` answers "not authorized" — use the chooser route above.
- On Customers, the list's own search box is `input[placeholder="Search"]` (last visible); the top-bar search does not filter the list.
- Screenshots and page text of QuickBooks show his name ("Welcome, …") and email — never commit them (public repo).
