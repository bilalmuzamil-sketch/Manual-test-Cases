# Technician Production, final round of run 90 (test site sv13755)

**Do not start before the QA lead's green signal.** 405 tests run on the test site (counted on 29 Dec, 10:30 UTC); the 35 that still ask for Staging have their own start: `staging/README.md`. Where a test runs is read from its own words (`site()` in `fetch.py`), not from its section: 10008149, 10008150, 10008160, 10008396 and 10008587 stand in "To be Run On Staging" but use data of the test site.

**Words changed again? One command:** `final/refresh_words.sh` (touches no site): reads all tests, prints old and new lines, checks that the scripts understand them, makes the plan again and accepts only what is fully understood. Tests it still holds back are named; after adapting `e2e/special3.ts`: `final/refresh_words.sh --accept <id,id>`.

## Start (one line)

    build/technician-production-run/final/start.sh --check      # proves everything is ready; makes nothing
    build/technician-production-run/final/start.sh              # 2 browsers (Ship To may run beside it)
    build/technician-production-run/final/start.sh --lanes 3    # 3 browsers, when nothing else runs

While it runs: `echo 3 > /tmp/claude-0/tp/final/final1/lanes` changes the number of browsers (1 to 3) · `start.sh --status` last lines and counts · `start.sh --stop` stops; the same start command goes on where it stopped.

What it does, in this order: check again · `final/START` (time) · state of every test and result saved (`snap-start.json`) · run 90 brought to the newest words (`run_update_versions.py --run 90 --apply`, stops on any changed result) · every test read again; tests whose words changed after the scripts were made (`prepared.json`) are **held back and named**, `hold_changed.json` · time zone of our own "TP …" locations set to the one where it is morning now, a "TP Night …" location whose midnight comes in 30 to 90 minutes, one new role and two users · the queue (`plan.py`) · three easy tests first (if none runs to the end, everything stops) · new and reworked tests · all others, one location at a time · tests that measure loading, alone · second halves of the two-day tests · the 50,000-row test alone at the end · one second try for every test that stopped · a line `DONE`.

Expected: about **4.8 hours with 2 browsers, 3.3 with 3** (last round's times plus making the records). The two-day tests end only after their location's midnight plus up to 4 hours.

Folder outside git: `/tmp/claude-0/tp/final/final1/` (`status`, `logs/`, `out/<group>/<test>/` with result.json and a picture of every step, `made/`, `queue.json`, `state.json`, `post.log`).

## Judge

**For helpers:** `final/JUDGE-BRIEF.md` (one page and four equal parts; every helper writes only `judged-part<n>.json` and `cleared-part<n>.json`, `merge_judged.py` puts them together).

- `TP_ROUND=final1 python3 looks.py [ids]` (one folder up): lines still open, with the figures seen and the folder of the pictures.
- Looked at and right: add to `final/judged.json`: `{"<test>": {"<step>.<line>": "what was seen"}}`.
- First run of a new script (82 tests, `firstrun.json`): look at its pictures once, then add the id to `final/cleared.json`.
- `final/EYE.md`: 177 lines in 73 tests that only an eye can judge, by test id. A line without a rule never counts as passed.

## Post

- Passed: every 4 minutes by itself, only when every line is proved or judged. By hand: `TP_ROUND=final1 python3 post_run90.py [--dry] [--only id,id]`. Ledger `final/results/posted.json`; reasons to wait: `final/hold.json`.
- Failed or Blocked: `failed/<id>.json` as last time, then `TP_ROUND=final1 python3 post_failed90.py failed/<id>.json [--dry]`.
- One test again: `rm /tmp/claude-0/tp/final/final1/made/<id>.json`, then `TP_IDS=<id> TP_TZ=<main zone of round.json> final/lane.sh again tests/100-final.spec.ts`.

## Finish

`python3 final/compare.py` (this round beside 27/28 December, `COMPARE.md`) · `python3 run90_snapshot.py /tmp/claude-0/tp/final/final1/snap-end.json --compare /tmp/claude-0/tp/final/final1/snap-start.json` (missing must be empty).

## Status page

https://claude.ai/artifact/JdAwWNRvrcvfBxXbRGuzeL (slug 8eb8422f-85da-4d4a-853e-4132360e0b09; documents in `final/docs`). `status.csv` and `tickets.csv` are written again after every posting round (`make_final_csv.py`); the coordinator turns them into the documents and uploads them.

## Proofs without the site

From `build/bill-to/e2e` with `TP_ROUND=final1`, `npx playwright test -c ../../technician-production-run/e2e/playwright.config.ts tests/<name>`: `90-dry` (every set-up sentence and step understood; which lines need an eye) · `94-plan` (places, times, order → `plan.json`; then `plan.py --list`) · `95-flow` (the real set-up of all tests against a stand-in for the site) · `92-sim` (the rules against a model of the report) · `93-replay` (the rules against the tables of 27/28 December). After a test's words change: `fetch.py`, `diff.py`, adapt: all in `refresh_words.sh`.

## Try first, may need a repair of the script

10008594 (part window) · 10008602 (New Labor Rate window, exactly seven rates) · 10008603, 10008076 (new pairs of locations) · 10008604 (Invoice Date in last quarter) · 10008610 (which location holds the larger number) · 10008651 (Fixed Line Total) · 10006298 (work of last month typed in) · 10008149, 10008150, 10008160, 10008396, 10008619 (connection off) · 10008587 · 10008583, 10006238 (line set back after a reversal) · 10008592, 10008593, 10008595 (names on the Edit Line window) · 10008586, 10008621 (faster than the page) · 10006415 (fields of the staff record) · 10008650 (technician without company) · 10006198, 10006205, 10008407 (new shops, throw-away inbox).

## Known before the start

- **Ten tests wait for a developer's change** (`waitdev.json`, looked for in v26.52.3-6efa9de on 29 Dec, 10:45 UTC, not there): 10008397 to 10008401, 10008592, 10008593 (name of a deleted technician on a reopened line), 10008651 (dash in Billed Labor Rate), 10008394, 10008395 (SV-15130). They run late in the round, are never posted by themselves (`hold.json`) and stand as "Waiting for a colleague" in the list. When `--check` says the site has a newer version, look whether the change is in it before judging.
- Also held for a decision of the QA lead: 10008610 (every new number on the test site starts with S13755-, other beginnings cannot be made there), 10008616 (download choices grey), 10006378, 10008625 ("Yesterday" shows nothing for a clock that is still running).

- 10008394, 10008395: likely Failed again (SV-15130, open).
- 10008149, 10008150, 10008160, 10008396, 10008619 (connection off): the script really switches the browser's connection off. Read in the code of v26.52.3: the report's own requests wait while the browser is offline instead of failing, so after "turn off, then click" there may be **no message at all** until the connection is back. If so, this is a finding for the QA lead (judge first, compare with the requirement), not a script fault. When a request does fail, a test site leaves for its "Environment Sleeping" page after about 3 seconds; the script holds that jump back and notes it. All five are in `hold.json`: nothing is posted before somebody has read the note.
- 10008628: a technician made for a test has no password; the second sign-in is put into the same browser within the 30 seconds, everything else the browser kept is left as it is.
- 10008598 needs the 3rd of a month or later; 10008604 Monday to Friday. In January "This month" no longer holds the ready records of 26 to 28 December: 10006309 then needs new records over three days.
- 10006378 says to discuss it with the QA lead before it is run; it is last in the queue. "Select all" of the location filter is grey with more than 50 locations (this shop has 53 or 54): its result is held.

## Tests a new tester could not follow as written (not edited)

Nothing open: 10006198 now says to log out first, and 10008596 names TP S4 and its ready work order S13755-20874.
