# Ship To — RESUME
## NOW (23 Dec 2026 12:10 UTC) — READY, DO NOT START: wait for the QA lead's green flag ("Do not start until I ask you", 23 Dec 12:00 UTC)
- **Sign-ins (his message of 12:00 UTC):** sv13430 + qb1 same value as before, ENDS 23 Dec 15:24 UTC (20:24 his time) · Staging new value, ends 24 Dec 11:50 UTC · QuickBooks in /tmp/intuit/qb-shipto-1223.json (102 cookies, copied ~11:58 UTC) NOT OPENED: each use moves the shared session on and can sign the build verification session out; open it only when the QuickBooks tests start, from this file, blocking only sign-OUT requests, and save it back.
- **Site version moved: sv13430 and qb1 v26.52.0-4188232** (was 8e20e02 / 2d2209a); the served Ship To screen code is the same size with the same texts as this morning, no "Show all" in it ⇒ Dipesh's Update All list change is not on screen; server-side changes (tax delete, history) unknown until tried. Staging v26.52.0-d84343c, still no Ship To. Run 70 unchanged since 11:05 UTC (449 Untested · 14 Passed · 12 Retest · 2 Skipped). All stories still Code Review.
- The QA lead asked Dipesh (Slack 14:51 +04) to deploy those changes and to make three records: S13430-20918 and S13430-20950 back to Complete, and a Canada/Texas address on Test-SV-13430 Shop A.

## (earlier) 23 Dec 2026 10:45 UTC
**His decisions (23 Dec):** TMS Evidence Run (Rule 168) · General scope (Rule 110) · NO PRD comparison, trust the tests as written (Rule 81; so results say nothing about PRD v36 agreement) · also run the 16 held "one direct run in the test browser" tests, each result saying how it was done.
**Sign-in:** saved 10:40 UTC in /tmp/qa-cookies/sv13430-sso.txt + qb1-sso.txt (earlier values lived ~9–24 h; re-check first). Both sites checked with tests/00-signin.spec.ts: admin, Fort Worth Fleet Center.
**On the green flag:**
1. `build/ship-to/e2e/run.sh sv13430 signin tests/00-signin.spec.ts` (log /tmp/claude-0/st-signin.log); read app-version (Dipesh may have deployed PRD v34–v36).
2. `python3 build/ship-to/run70/fetch_run70.py` (tests may have been edited) and `run70_snapshot.py snap-70-start.json`.
3. Admin has 60 permissions here against 113 on Staging: read the role first (Rule 118, Reset To Template) before judging any permission test.
4. Group A from section 01, then B, C, G, E; D QuickBooks last, on qb1, at South Dallas (QA 1 CA) and ZZAUTOTEST Ship To US (QA 1 US) — connected, see PROJECT-STATE; needs our turn on the shared QuickBooks login. **The 16 held tests: he chose that I run them (23 Dec, "1. B").** 14 already carry a Passed from the build verification session (23 Dec 10:47 UTC, "Run for the tester in the test browser", no pictures); I run all 16 so each has its pictures. The last 2 (10007838, 10007839) read the credit memo's shipping address stored in QuickBooks: that session had them in progress, check for a result first.
5. Status page for this run: ask which style (Rules 163/167).
