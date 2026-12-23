# Ship To — RESUME
## NOW (23 Dec 2026 10:45 UTC) — READY, DO NOT START: wait for the QA lead's green flag (W17)
**His decisions (23 Dec):** TMS Evidence Run (Rule 168) · General scope (Rule 110) · NO PRD comparison, trust the tests as written (Rule 81; so results say nothing about PRD v36 agreement) · also run the 16 held "one direct run in the test browser" tests, each result saying how it was done.
**Sign-in:** saved 10:40 UTC in /tmp/qa-cookies/sv13430-sso.txt + qb1-sso.txt (earlier values lived ~9–24 h; re-check first). Both sites checked with tests/00-signin.spec.ts: admin, Fort Worth Fleet Center.
**On the green flag:**
1. `build/ship-to/e2e/run.sh sv13430 signin tests/00-signin.spec.ts` (log /tmp/claude-0/st-signin.log); read app-version (Dipesh may have deployed PRD v34–v36).
2. `python3 build/ship-to/run70/fetch_run70.py` (tests may have been edited) and `run70_snapshot.py snap-70-start.json`.
3. Admin has 60 permissions here against 113 on Staging: read the role first (Rule 118, Reset To Template) before judging any permission test.
4. Group A from section 01, then B, C, G, E; D QuickBooks last, on qb1, at South Dallas (QA 1 CA) and ZZAUTOTEST Ship To US (QA 1 US) — connected, see PROJECT-STATE; needs our turn on the shared QuickBooks login. **The 16 held tests: he chose that I run them (23 Dec, "1. B").** 14 already carry a Passed from the build verification session (23 Dec 10:47 UTC, "Run for the tester in the test browser", no pictures); I run all 16 so each has its pictures. The last 2 (10007838, 10007839) read the credit memo's shipping address stored in QuickBooks: that session had them in progress, check for a result first.
5. Status page for this run: ask which style (Rules 163/167).
