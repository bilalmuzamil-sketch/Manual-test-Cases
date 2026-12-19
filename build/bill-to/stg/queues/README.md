# Bill To on Staging — the full run-62 pass (16–17 Dec 2026, 387/387 Passed)

This is how every run-62 test was run on Staging, and how a final pre-release pass is repeated.
It is NOT the nightly hand-over set (that is `../../e2e/playwright.handover.config.ts`, 251 tests, `npm run handover`).

- `e2e_stgNN.sh` — one queue each: runs chosen spec files / `--grep @c<case>` from `../../e2e` with the FULL config
  (`playwright.config.ts`, every numbered file incl. 15 portal and 24 design) and `BT_ONEOFFS=1` for the `zz-stg-*` Staging one-offs
  (release-day, old-data, remit, invoice-mail checks). Sign-in is read from `/tmp/qa-cookies/staging-sso.txt` (never committed).
  Each queue appends `stgNN done …` to `/tmp/claude-0/stg.status`; queues 1–33 were copied here from /tmp on 19 Dec 2026.
- QuickBooks (10 tests): `../qb/` — `seed_stg.mjs` (PHASE 1–3) then `s16stg.mts`; needs a live QuickBooks sandbox sign-in (L0901).
- After each run: every picture is looked at, annotated, and the result is written to TMS run 62 with `push_results_to_run.py` (Rules 130/148).
