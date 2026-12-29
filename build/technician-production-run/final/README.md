# Technician Production, final round of run 90 (test site sv13755)

**Do not start before the QA lead's green signal.** 400 tests run on the test site; the 39 Staging tests are not part of this round.

## Start (one line)

    build/technician-production-run/final/start.sh --check      # proves everything is ready; makes nothing
    build/technician-production-run/final/start.sh              # 2 browsers (Ship To may run beside it)
    build/technician-production-run/final/start.sh --lanes 3    # 3 browsers, when nothing else runs

While it runs: `echo 3 > /tmp/claude-0/tp/final/final1/lanes` changes the number of browsers (1 to 3) · `start.sh --status` last lines and counts · `start.sh --stop` stops; the same start command goes on where it stopped.

What it does, in this order: check again · `final/START` (time) · state of every test and result saved (`snap-start.json`) · run 90 brought to the newest words (`run_update_versions.py --run 90 --apply`, stops on any changed result) · every test read again; tests whose words changed after the scripts were made (`prepared.json`) are **held back and named**, `hold_changed.json` · time zone of our own "TP …" locations set to the one where it is morning now, a "TP Night …" location whose midnight comes in 30 to 90 minutes, one new role and two users · the queue (`plan.py`) · three easy tests first (if none runs to the end, everything stops) · new and reworked tests · all others, one location at a time · tests that measure loading, alone · second halves of the two-day tests · the 50,000-row test alone at the end · one second try for every test that stopped · a line `DONE`.

Expected: about **4.7 hours with 2 browsers, 3.2 with 3** (last round's times plus making the records). The two-day tests end only after their location's midnight plus up to 4 hours.

Folder outside git: `/tmp/claude-0/tp/final/final1/` (`status`, `logs/`, `out/<group>/<test>/` with result.json and a picture of every step, `made/`, `queue.json`, `state.json`, `post.log`).

## Judge

- `TP_ROUND=final1 python3 looks.py [ids]` (one folder up): lines still open, with the figures seen and the folder of the pictures.
- Looked at and right: add to `final/judged.json`: `{"<test>": {"<step>.<line>": "what was seen"}}`.
- First run of a new script (76 tests, `firstrun.json`): look at its pictures once, then add the id to `final/cleared.json`.
- `final/EYE.md`: 171 lines in 70 tests that only an eye can judge, by test id. A line without a rule never counts as passed.

## Post

- Passed: every 4 minutes by itself, only when every line is proved or judged. By hand: `TP_ROUND=final1 python3 post_run90.py [--dry] [--only id,id]`. Ledger `final/results/posted.json`; reasons to wait: `final/hold.json`.
- Failed or Blocked: `failed/<id>.json` as last time, then `TP_ROUND=final1 python3 post_failed90.py failed/<id>.json [--dry]`.
- One test again: `rm /tmp/claude-0/tp/final/final1/made/<id>.json`, then `TP_IDS=<id> TP_TZ=<main zone of round.json> final/lane.sh again tests/100-final.spec.ts`.

## Finish

`python3 final/compare.py` (this round beside 27/28 December, `COMPARE.md`) · `python3 run90_snapshot.py /tmp/claude-0/tp/final/final1/snap-end.json --compare /tmp/claude-0/tp/final/final1/snap-start.json` (missing must be empty).

## Status page

https://claude.ai/artifact/JdAwWNRvrcvfBxXbRGuzeL (slug 8eb8422f-85da-4d4a-853e-4132360e0b09; documents in `final/docs`). `status.csv` and `tickets.csv` are written again after every posting round (`make_final_csv.py`); the coordinator turns them into the documents and uploads them.

## Proofs without the site

From `build/bill-to/e2e` with `TP_ROUND=final1`, `npx playwright test -c ../../technician-production-run/e2e/playwright.config.ts tests/<name>`: `90-dry` (every set-up sentence and step understood; which lines need an eye) · `94-plan` (places, times, order → `plan.json`; then `plan.py --list`) · `95-flow` (the real set-up of all tests against a stand-in for the site) · `92-sim` (the rules against a model of the report) · `93-replay` (the rules against the tables of 27/28 December). After a test's words change: `fetch.py`, `diff.py`, adapt, `90-dry`, `94-plan`, `changed.py --save`.

## Try first, may need a repair of the script

10008594 (part window) · 10008602 (New Labor Rate window, exactly seven rates) · 10008603, 10008076 (new pairs of locations) · 10008604 (Invoice Date in last quarter) · 10008610 (which location holds the larger number) · 10008651 (Fixed Line Total) · 10008583, 10006238 (line set back after a reversal) · 10008592, 10008593, 10008595 (names on the Edit Line window) · 10008586, 10008621 (faster than the page) · 10006415 (fields of the staff record) · 10008650 (technician without company) · 10006198, 10006205, 10008407 (new shops, throw-away inbox).

## Known before the start

- 10008394, 10008395: likely Failed again (SV-15130, open).
- 10008619: on a test site a lost connection opens the site's own "Environment Sleeping" page; the script keeps that page away, but the message may still be the test site's and not the product's. Then it belongs to Staging.
- 10008628: a technician made for a test has no password; the second sign-in is put into the same browser within the 30 seconds, everything else the browser kept is left as it is.
- 10008598 needs the 3rd of a month or later; 10008604 Monday to Friday. In January "This month" no longer holds the ready records of 26 to 28 December: 10006309 then needs new records over three days.
- 10006378 says "discuss with Bilal" before it is run; it is last in the queue.

## Tests a new tester could not follow as written (not edited)

- 10006198: "Open the email that says you have been invited to join that organization, click Accept Invitation": while Admin is still signed in this only opens Work Orders. 10006205 and 10008407 say "Log out of ShopView first (click your initials at the top right, then Logout)"; 10006198 does not.
- 10008596: "The records below … are put on the test site for this test. Do not make or change them yourself.": neither the location nor the names of ready records are given (other ready-record tests say "Work at the location …").
