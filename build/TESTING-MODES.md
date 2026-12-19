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
