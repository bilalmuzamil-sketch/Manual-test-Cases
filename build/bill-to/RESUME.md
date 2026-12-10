# Bill To — RESUME (Rule 150: overwritten at every step; read this first after any pause, restart or new session)

**Updated:** 10 Dec 2026 ~08:00 UTC · run 62 https://tms.shopview.com/runs/62 · QA site qb1.qa.shopview.com · build v26.48.3-eb29626 · folder `build/bill-to/run62/`

## Live run state (read from the run, 10 Dec ~08:00 UTC)
194 Passed · 19 Blocked · 11 Failed · 1 Retest · 1 Skipped · **158 not yet run**.

## In flight now
- Section 15 DONE 10 Dec: all 11 Passed (results 91192–91202). Records seed15.json; script `s15.mjs`; categories made by `p55_mkcat.mjs`. Case edits: 296868 preconditions (internal shop needs a contact), 396632 step 6 (close with X). 296866/296867 work orders are now converted back (re-priced) — re-running them needs fresh work orders (delete keys BT-S15-2 / BT-S15-3 in seed15.json, rerun seed15.mjs).
- 10 Dec ~09:15 UTC: 296724, 296730, 296818–296822 moved to Staging (Rule 144, AccountingHub service 502 on qb1 — proof `run62/gates/accounting-service-down-qb1.json`), Retest results 91203–91209. 296731 is a Staging release test (left untested).
- NEXT: 309184, 309185 (new locations "BT-S8-22 Coast"/"BT-S8-23 Coast" with a custom Remit To, long addresses), then email 296742/296743/296748.

## Held for an answer (do not redo)
- 296757 waits on sheet question 39; 296754 and 296759 wait on Q37; Change Customer on invoiced work orders (296717/296726/296727/296789/296760/396670) wait on Q36. Sheet: https://docs.google.com/spreadsheets/d/1o55Q5O5kFNV1JWcBX2pFZy741A1enT8BomHWzJH_Vi8 (questions ONLY there, never Slack).
- SV-14080 — Q38. 296778 retired (Skipped).

## Queue (not yet run, in order)
1. Section 8: 309184, 309185 (296731 → Staging after release).
2. Email: 296742, 296743, 296748 (yopmail).
3. Locked: 396664, 396665 · Reverse: 370913.
4. API 296830–296833, 296835–296837 · IBS 296823–296829 · What must not change 296852–296860, 296862–296864 · Release day 296845–296851, 309188, 396671 · Design 296872… (85).
5. Staging: Customer portal 296798–296805, 296758, 296731, and the AccountingHub Retests 296724/296730/296818–296822.
6. QuickBooks 296806–296817 LAST.

## How to resume in one go
1. `cd build/bill-to/run62` · secrets in /tmp (qa cookies `/tmp/qa-cookies/qb1-*.{json,txt}`, TMS `/tmp/tms/token`); if a container restart wiped them, re-login per `build/APP-ACTIONS-PLAYBOOK.md` §A.
2. Detached runners: `/tmp/claude-0/runner.sh A|B` read `/tmp/claude-0/q.txt` ("tag|command"); never queue a line twice.
3. Post results: `/usr/bin/python3 ../../credit-terms/run66/tms_plain_result.py <item> <passed|blocked|failed|retest> results/<item>.txt v26.48.3-eb29626 pics…` (use `/usr/bin/python3` — `python3` on PATH is 3.11 with a broken Pillow).
