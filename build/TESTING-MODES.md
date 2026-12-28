# The two ways of testing a TMS test run — "TMS Evidence Run" and "Automation Hand-over Build" (Rule 168)

QA lead, 19 Dec 2026: *"I want both the process to be with you but name them differently, so when I ask you to start testing
the test cases from the test run in TMS for any feature you ask me the option to select one from."*

**Whenever he asks to start testing the test cases of a TMS test run, for any feature, ask which of the two he wants — every
time, before anything runs — with the option text below (plain words, Rule 103/134/151), and wait for his pick.**
If his message already names one of the two (by name, or unmistakably: "nightly / Playwright / hand-over / automation
engineer" → 2; "final pass / record the results in the run / test the run like the 387" → 1), say which one you understood
and start; never guess between them.

---

## Option text to put to him (copy, fill in the feature and the run)

> **Which way should I test <feature> (test run <N>)?**
>
> **1. TMS Evidence Run** — I test every test in the run on the site, one by one, the way I did the 387 Bill To tests.
> I check each result myself against the test's expected result, take marked-up screenshots, and write Passed, Failed or
> Blocked with the pictures into the test run in TMS. Defects are prepared for your go-ahead. Covers everything in the run,
> design, portal, QuickBooks and release-day tests included. **Use it when you want the test run itself filled in with proof.**
>
> **2. Automation Hand-over Build** — I write (or update) the automated Playwright scripts for the run's tests, then prove
> they are steady: each one must pass with and without a screen, in repeated full runs on Staging, with every cause of a
> failure fixed. A status page shows how many are ready. At the end you get a link to hand the scripts to the QA automation
> engineer (as we did for Mudassir). Nothing is written into the test run. Tests that need something a nightly machine
> cannot have (a QuickBooks sign-in, release-day data, design judgement) are listed as left out, with the reason.
> **Use it when the goal is a nightly automated run.**
>
> **My recommendation:** <1 or 2, and why in one sentence>.

---

## 1 · TMS Evidence Run — how it is done (Bill To, 16–17 Dec 2026: 387/387 Passed on Staging)

1. Scope (Rule 110) and site; read the site's block in `build/SITE-FACTS.md` (156); recall the suite (127).
2. Read every test of the run LIVE from TMS (Rule 12/100); reconcile each Expected with the live source once per pass (106).
3. Run each test on the site — by the suite's Playwright specs where they exist (full config, `BT_ONEOFFS=1` for one-off
   site checks), by special tools where a test needs another system (e.g. QuickBooks: `build/bill-to/stg/qb/`), by a
   probe for anything else. Queues as in `build/bill-to/stg/queues/` (one Staging job at a time).
4. Look at every picture; annotate (`annotate_v2.py`); judge against the Expected (148/149); fresh checks only (165).
5. Write each result into the TMS run with `push_results_to_run.py --screenshots yes` (130/132/135/148); title prefixes (133).
6. Failed ⇒ defect prepared, genuineness + comparison gates (140/143), filed only per his go-ahead (62/113).
7. Status pages by environment (167); report in five tables (98).
Worked example: `build/bill-to/RESUME.md`, `build/bill-to/stg/queues/README.md`, learnings L0883–L0916.

## 2 · Automation Hand-over Build — how it is done (Bill To, 17–19 Dec 2026: 251/251 ready for Mudassir)

1. Scope: which tests go in (his ruling; leave out what a nightly machine cannot do — design judgement, portal sign-ins,
   QuickBooks sign-in, release-day data, developer-made data), as a CSV (`handover-scope.csv`).
2. A hand-over config that selects only those tests with no shell variables (`playwright.handover.config.ts`,
   `handover/handover-cases.txt`), runnable on Windows/macOS/Linux/CI; `npm run handover` and `npm run handover:headed`.
3. Make the scripts portable: no machine paths, no secrets (`.env.example`), fixed pauses replaced by waits on what the next
   step needs, shared helpers for the site's known traps (`gotoReady`, the page guard, `clickCreateInvoice`, unique
   per-run names).
4. Prove it: whole-file runs on Staging, one worker, no retries, both headless and headed (Xvfb), detached and resumable
   (`handover/proof.sh`, `proof-chain-resumable.sh`, `proof_repair.sh`, `proof_repair_rounds.sh`). A test is READY only
   when it passed a headed and a headless whole-file run that both started after the last change to its spec or the shared
   code, with no failure since. Every failure is root-caused from its trace and screenshots, fixed, logged in
   `automation-fixes.csv` and the learnings log, and re-proved.
5. Status page (Staging style), refreshed every 3 hours; meaning of "%": proved ready for the nightly run, not just "passed once".
6. Hand-over: README section with the final status and the run conditions; the GitHub link to the suite folder (check the
   repository is public or that the engineer has access); a Slack draft to the engineer when asked.
Worked example: `build/bill-to/e2e/` (README "Hand-over status", `HANDOVER-PREP.md`, `handover/PROOF.md`),
`build/bill-to/report/automation-*.csv`, learnings L0918–L0925.

---

## 1a · FINAL PASS — a TMS Evidence Run repeated before the release (QA lead 19 Dec 2026: *"save the final pass method for you to use it repeatedly for the future testing suites too"*)

"Final pass" = option 1 (TMS Evidence Run) once more over the WHOLE test run on the release environment, right before release.
Every test is run again (Rule 101 — no delta), each new result is ADDED to the same TMS run (the earlier results stay in each test's
history), and it gets **its own new status page**, built exactly like the suite's first Staging status page (Rule 163/167 style).

1. **Read the run live** and compare with the last pass's list: tests added since (by anyone — name the author, Rule 38) are in
   scope and get run; retired (Skipped) ones stay out. Bill To 19 Dec: 392 tests (387 + 5 added on 18 Dec by another author).
2. **New status page** from the suite's first Staging page: copy `pages/staging/index.html` → `pages/final/index.html`, change
   only the words (title "… final pass on Staging", what counts, the three parts), new Data-type artifact (`type_url` of "Data"),
   datasets `staging` (final-pass status) + `progress` (final-pass parts). Data makers: `make_final_csv.py` (a test counts when its
   newest result is after the final-pass start AND the comment says "Final pass" and "Staging"), `make_final_progress_csv.py`
   (reads the final queue's status file; Part 1 automated files, Part 2 release-day checks, Part 3 other tools from
   `/tmp/claude-0/final-part3.txt`). Refresh: `refresh_final_page.sh`; schedule per Rule 167 (Mon–Fri hourly, his time), deleted
   when the pass ends. Give him the link at once.
3. **Part 1 — automated tests**: `stg/final/final_queue.sh` runs every spec file with the full config, one at a time, waiting for a
   fresh sign-in near expiry, retrying a VOID part; status in `/tmp/claude-0/final.status`.
4. **Post the passes** per file: `FINAL_PASS=final-<mmdd> python3 run62/post_staging.py <out-dir> <log>` — pictures per step,
   annotated; first line "Passed - Final pass on Staging … build …"; own ledger so nothing is posted twice.
5. **Failures are judged by hand** (Rules 135/140/143/148): look at the trace and pictures, re-run once if the site misbehaved,
   decide product fault vs test fault; a real fault gets a Failed result with pictures and a prepared ticket held for his go-ahead.
6. **Part 2/3**: release-day checks against the saved before-values; tests not automated (QuickBooks with its own tools and a live
   QuickBooks sign-in; portal email checks; one-off checks; newly added tests) run with the same tools as the first pass and posted
   with the same comment shape.
7. **End**: every test has a final-pass result; last page refresh; delete the schedule; one plain report (five tables, Rule 98)
   with the list of anything not Passed and its ticket (Rule 159).
Worked example: Bill To, 19 Dec 2026 — page https://claude.ai/artifact/HYeViExx4YFXRdpVyFgn4u.

> **Rule 169 (QA lead 2026-12-20):** whenever a test that already has a Playwright script is reworded (114(c), 136, 153, a ruling, a PRD change, a runnability fix), correct its script in the same pass and run it strict twice on the site so it does not fail or go flaky. Find it with `python3 build/testing-tools/script_for_case.py <case id>`. Full text: `build/rules/RULES-61-ONWARD.md` rule 169.

> **Hand-over scope (QA lead 2026-12-20):** an Automation Hand-over Build also leaves out every test that needed a before-release snapshot of the site (Rule 160) — not only release-day tests. Worked example: Bill To, 15 such tests taken out, 251 → 236 (`build/bill-to/report/handover_scope.py`, BEFORE set).

> **Before any Playwright work (Rule 168 amendment, QA lead 2026-12-20):** read `build/PLAYWRIGHT-PLAYBOOK.md` — mistakes never to repeat, traps already solved, speed-ups, the hand-over checklist; and before building a hand-over set, ask the QA lead the exclusion question in its §A (the kinds left out of the Bill To hand-over to Mudassir, with this feature's counts and my recommendation).

> **28 Dec 2026 (Rule 168 amendment):** a hand-over set leaves out the same kinds as Bill To for every feature, without asking; tell him the kinds with counts. Example and builder: `build/ship-to/handover-src/make_handover.py` → `build/ship-to/playwright/`.
