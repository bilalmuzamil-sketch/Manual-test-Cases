# RESUME: Technician Production, TMS run 90, on https://sv13755.qa.shopview.com
Way 1 (TMS evidence run). Order of the QA lead 27 Dec 03:19 (his time), "Continue unattended" 27 Dec. Tests stay assigned to Mudassir (user 6).
Defects: genuineness gate, then Story Defect under the owning story, Chris Ward mentioned, link posted in the DM thread to Chris (slack_as_him.py).
Step in flight: reading the tests, first look at the report on the site.
Resume: `python3 show.py <section>` for the tests; runner specs in e2e (see below).
Snapshot before any result: snap-90-start.json (338 tests, 2 with a result).
## How it runs (27 Dec, 23:15 UTC)
- `e2e/data.ts` makes a test's own data from its preconditions, `steps.ts` follows the steps, `engine.ts` + `rules.ts` check each expected line, `special.ts` = tests with their own set-up, `users.ts` = other users in their own browser.
- Start lanes: `cd e2e; TP_LOC="TP S4" ./lanes.sh s4 1 id,id,…` (at most 5 lanes at once, the site gets slow); state: `/tmp/claude-0/tp.status`, `python3 summary.py 'tp-s4' -l`.
- Post: `python3 post_run90.py --dry`, then without `--dry`. Ledger `results/posted.json`. Held tests with the reason: `hold.json`. Findings: `FINDINGS.md`.
- Two-day tests: data of 26 Dec is made at "TP Two Days" (London time); after 00:00 UTC finish and run them (`tests/05-prep.spec.ts`, /tmp/claude-0/tp/prep-*.json); 10006309 needs 28 Dec.
