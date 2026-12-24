# Ship To on Staging — ready list (24 Dec 2026)
The QA lead says when Ship To is about to be deployed to Staging. Before that word, nothing here starts.

**Is it there yet?** `cd /tmp/claude-0/shipto/stg-now && python3 build/ship-to/tools/chunks.py app.staging.shopview.com` → "files with Ship To: 0" = not there. 24 Dec 14:42 UTC, v26.52.3-236367c: **0 of 1,117 files, not there**.

## BEFORE the deploy (cannot be done afterwards)
1. **The setting to switch off.** The QA lead (24 Dec 14:19 UTC): "we were also supposed to make some setting off on staging before it was deployed". No record names it (searched: this copy, Slack, both other sessions' branches, the PRD: "Ship To has no feature flag"). ASK HIM. 24 Dec 15:15 UTC: "Require Review Before Completion", "Require mileage" and "Require vendor invoice number" are ALREADY OFF on Staging (they are on at the test site), so it may be done. Other candidates: document design modern/legacy (put back to modern on 22 Dec), the four Las Goku QuickBooks matches (must be SET for the US tests).
2. **DONE 24 Dec 15:03-15:13 UTC:** every "before" record of the 16 tests re-read, all there, same numbers, states and totals (Staging v26.52.3-236367c): ShopView 16 customers, 14 work orders, 1 part sale · AccountingHub S-48476 $116.03 Posted · QuickBooks STAGING Canada and QA 2 US: 8 invoices, 4 credit memos, cheque and check. Repeat right before the deploy if days pass: specs 63 and 64, `testing-tools/qbo/names.mjs`.
3. QuickBooks sign-in (STAGING Canada, and the US company for 10007842, 10007844-10007846); Las Goku needs four matches (Labor, Shop Supplies, Part, Tax GST) before the US tests, emptied after.

## The 19 tests that only run on Staging
- 3 address suggestions while typing a street: 10005589, 10005590, 10005591.
- 7 release day: 10005785, 10005786, 10005787, 10005788, 10005789, 10005790, 10005797.
- 1 AccountingHub: 10005776.
- 8 QuickBooks: 10005772, 10007840, 10007841, 10007842, 10007843, 10007844, 10007845, 10007846.

## AFTER the deploy, in this order
1. `run.sh staging signin tests/00-signin.spec.ts`; read the build from the log; ship the version into every result.
2. The 7 release-day tests first (nobody has touched the old records yet), then AccountingHub, QuickBooks, address suggestions.
3. If he wants the whole run on Staging too (as with Bill To): `lanes_new_tester.sh` with the Staging sign-in; seeds must be made there first (taxes, customers); `ST_WORKPLACE="Staging Heavy Duty"`.
4. Dark spots on Staging: address suggestions work there (test site's address key is revoked); QuickBooks sits only at Heavy Duty, QB Location, Las Goku.
