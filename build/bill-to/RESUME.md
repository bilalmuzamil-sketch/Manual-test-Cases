# Bill To — RESUME (Rule 150: overwritten at every step; read this first after any pause, restart or new session)

**Updated:** 10 Dec 2026 ~05:00 UTC · run 62 https://tms.shopview.com/runs/62 · QA site qb1.qa.shopview.com · build v26.48.3-eb29626 · folder `build/bill-to/run62/`

## In flight now
- Invoiced (10 Dec ~05:45 UTC): S11-10c S12289-20070 $100 ($80 labour + $20 part, BT-S11-10 Payer) · S11-6-1b S12289-20072 $100 (BT-S11-6 Payer) · S10-8b S12289-20071 $300 parts (BT-S10-8 Payer; status read 'Complete' right after Create Invoice — re-read) · S11-6-2 S12289-20068 $50 (BT-S11-6 Payer). Part sale P12289-469 (S10-3) being authorized/picked/invoiced by crui.mjs.
- **Credit-test records** (296752 part sale credit, 296757 Sales By Customer after credit, 296767 Reverse refused after used credit, 296770 Reverse voids unused credit).
  - Records with PART lines built by `STEP=api node seedcr.mjs` → `seedcr.json` (customers BT-S10-3/S10-8/S11-6/S11-10 Branch+Payer; S10-3 = part sale P12289-469 $80 part; S10-8 = S12289-20066 parts $260+$40; S11-6-1 = S12289-20067 $80 labour + $20 part; S11-6-2 = S12289-20068 $50 for BT-S11-6 Payer; S11-10b = S12289-20069 $80 + $20 part). Probe work order S12289-20065 is abandoned (stray part).
  - Invoicing ON SCREEN: `ONLY=S10-8,S10-3,S11-6-1,S11-6-2,S11-10b node crui.mjs` (log `/tmp/claude-0/r-crui.log`, pictures `ev/zz-crui/`). Idempotent: skips keys whose `inv.balance` is set. Check `seedcr.json` `<key>.inv` / `.rounds`.
  - Next after invoicing: 296767/296770 preconditions need a $20 returned-part credit issued from the invoice (Finance tab → invoice ⋮ → Issue Credit → Parts to return → Issue Store Credit); 296767 then uses it on S11-6-2's invoice (customer Invoices tab: tick credit + invoice → New Payment, playbook `build/kb/APP-ACTIONS-PLAYBOOK/039-credit-memo-states-how-to-create-each-on.md`). 296752/296757 issue the credit as a test step.

## Held for an answer (do not redo)
- Credit tests 296752 / 296757 / 296767 / 296770: RUN (evidence ev/<item>/, facts.json). Results NOT posted yet — the QA lead chooses how to treat the Finance-tab lines (no Finance tab lists a credit, QA site + production); 296757's report step waits on sheet question 39.
- 296754 Blocked (M3 reachable only behind the screen) and 296717/296726/296727/296789/296760/396670 Blocked (Change Customer on invoiced work orders): questions 36–37 in Chris's question sheet https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (QA lead 10 Dec: questions go ONLY in that sheet, never Slack; production seen same day, `prod/pr01_cc.mjs`).
- 296778 RETIRED 10 Dec (QA lead chose to retire it): result 91178 Skipped with the reason (covered by 296777; unreachable without Create & Edit).
- SV-14080 (long name in deposit toast) — question 38 in the sheet.

## Queue after credits
296759 (long names design) · 296642 (maintenance schedule "ZZ BT Schedule": enrol asset, Create work order) · section 14 owner change (p38 stops at Contact) · section 8: 296724, 296730, 309184/309185 (location "BT-S8-22 Coast" with Remit To) · 296742/296743 (yopmail) · section 15 portal (Staging) · sections 17–24 · section 16 QuickBooks LAST.

## How to resume in one go
1. `cd build/bill-to/run62` · secrets in /tmp (qa cookies `/tmp/qa-cookies/qb1-*.{json,txt}`, TMS `/tmp/tms/token`); if a container restart wiped them, re-login per `build/APP-ACTIONS-PLAYBOOK.md` §A.
2. Detached runners: `/tmp/claude-0/runner.sh A|B` read `/tmp/claude-0/q.txt` ("tag|command"); never queue a line twice.
3. Post results: `/usr/bin/python3 ../../credit-terms/run66/tms_plain_result.py <item> <passed|blocked|failed|retest> results/<item>.txt v26.48.3-eb29626 pics…` (use `/usr/bin/python3` — `python3` on PATH is 3.11 with a broken Pillow).
