# Bill To — RESUME (Rule 150: overwritten at every step; read this first after any pause, restart or new session)

**Updated:** 10 Dec 2026 ~15:30 UTC · run 62 https://tms.shopview.com/runs/62 · QA site qb1.qa.shopview.com · build v26.48.3-eb29626 · folder `build/bill-to/run62/`

## Live run state (read from the run, 10 Dec ~08:00 UTC)
194 Passed · 19 Blocked · 11 Failed · 1 Retest · 1 Skipped · **158 not yet run**.

## In flight now
- Section 15 DONE 10 Dec: all 11 Passed (results 91192–91202). Records seed15.json; script `s15.mjs`; categories made by `p55_mkcat.mjs`. Case edits: 296868 preconditions (internal shop needs a contact), 396632 step 6 (close with X). 296866/296867 work orders are now converted back (re-priced) — re-running them needs fresh work orders (delete keys BT-S15-2 / BT-S15-3 in seed15.json, rerun seed15.mjs).
- 10 Dec ~09:15 UTC: 296724, 296730, 296818–296822 moved to Staging (Rule 144, AccountingHub service 502 on qb1 — proof `run62/gates/accounting-service-down-qb1.json`), Retest results 91203–91209. 296731 is a Staging release test (left untested).
- 309184/309185 Passed (91210/91211) — locations BT-S8-22/23 Coast made (p62), records seed08d.json, script s08d.mjs.
- 296742/296743 (email arrives): yopmail now CAPTCHA, outside mail service refused — question put to the QA lead (A his plus-addresses via Gmail / B a test mailbox / C Blocked); window steps can run meanwhile. 296748, 396664, 396665, 370913 are Staging tests (left untested).
- 10 Dec ~10:45 UTC: API 296830–296833, 296835–296837 → Staging (Rule 144, Public API not enabled on qb1 — `run62/gates/public-api-not-enabled-qb1.json`), Retest 91212–91218.
- 10 Dec ~11:40 UTC: 296823–296827 Passed (91219–91223; IBS works without a connection, L0792). 296828/296829 are Staging-after-release tests.
- What must not change: records ready (seedreg.json via seedreg.mjs/seedreg2/seedreg3; imported invoice ZZBT-REG6-0001 $210 via p70_import.mjs; sales rep staff "BT-REG-12 Rep"). $100 lines are LABOUR lines (said in results). 296864 = Staging. 10 Dec ~12:30 UTC: 296852 296853 296854 296855 296859 Passed (91224–91228), 296857 Blocked step 1 (91229; imported invoices not on the customer Invoices tab, same on production — wording question to the QA lead). 10 Dec ~13:15 UTC: 296856 296858 296860 296862 296863 Passed (91230–91234). What-must-not-change done except 296864 (Staging). NEXT: Release day (296845–296851, 309188, 396671), then Design (85).

- 10 Dec ~14:30 UTC: Design group A 296872–296887 DONE (script `run62/sdA.mjs`, records seedD.json, marks `run62/fixmarksA.py`, design pictures cached in /tmp/claude-0/designref from TMS attachments). Passed 296872 296874 296876 296877 296879 296882 296884; Failed on SV-14072 (card line not under IBS) 296878 296885 296886 296887; Failed with NO ticket (design-picture-only styling: grey help lines, blue Pays for number, bullet + grey Close, list opening above) 296873 296875 296880 296881 296883 (+296887) → sheet question 40 (row 45).
- Design group B 296888–296896: 8 Passed and posted (91252–91259); 296894 re-take queued (needs the asset WITH an open work order picked so "View open work orders" shows — WorkOrderDialog: vehicle_id && count > 0).
- Design group C (locked: 296897–296902, 296936, 296938, 370914) running: `run62/sdC.mjs` (seeds seedC.json). 296897/296898 judged Passed (results written, not posted).
- Queued after C: group D Credit Hold `run62/sdD.mjs` (seedDD.json; 296903 296904 296945 296946 296947), then group E documents `run62/sdE.mjs` (seedE.json via seedE.mjs — done/running; Fort Worth = Remit To set, South Dallas = no Remit To; modern first, legacy switched on the Settings screen, back to modern). Waiters: /tmp/claude-0/sdD.log (DDONE), sdE.log (EDONE).
- 396674 (batch invoice) → Staging (Rule 144, AccountingHub) once the Accounting module is re-checked on qb1 (p60_acctui.mjs) — plan like stg-plan-acct.json.

## Held for an answer (do not redo)
- 296757 waits on sheet question 39; 296754 and 296759 wait on Q37; Change Customer on invoiced work orders (296717/296726/296727/296789/296760/396670) wait on Q36. Sheet: https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (questions ONLY there, never Slack).
- Design styling (296873 296875 296880 296881 296883 296887 colour part) — Q40.
- SV-14080 — Q38. 296778 retired (Skipped).

## Queue (not yet run, in order)
2. Email 296742/296743 — waits on the QA lead's inbox answer.
4. Release day 296845–296851, 309188, 396671 (Staging after release) · Design remaining: 296897–296949 groups (lock, Credit Hold, documents, Invoices tab, send window, reverse, delete, asset tab, misc), 309189, 309190, 370914–370917, 396672–396674.
5. Staging: Customer portal 296798–296805, 296758, 296731, 296748, 296828, 296829, 396664, 396665, 370913, the API Retests 296830–296837, and the AccountingHub Retests 296724/296730/296818–296822.
6. QuickBooks 296806–296817 LAST.

## How to resume in one go
1. `cd build/bill-to/run62` · secrets in /tmp (qa cookies `/tmp/qa-cookies/qb1-*.{json,txt}`, TMS `/tmp/tms/token`); if a container restart wiped them, re-login per `build/APP-ACTIONS-PLAYBOOK.md` §A.
2. Detached runners: `/tmp/claude-0/runner.sh A|B` read `/tmp/claude-0/q.txt` ("tag|command"); never queue a line twice.
3. Post results: `/usr/bin/python3 ../../credit-terms/run66/tms_plain_result.py <item> <passed|blocked|failed|retest> results/<item>.txt v26.48.3-eb29626 pics…` (use `/usr/bin/python3` — `python3` on PATH is 3.11 with a broken Pillow).
