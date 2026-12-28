# In flight — every open piece of work (Rule 172)

A new message adds a row before the work starts. A row leaves only when its result has been told to the QA lead.

| # | Asked (UTC) | What | State | Next step |
|---|---|---|---|---|
| 24 | 26 Dec 16:20 | "sort them after the release and show me the new words then": about 105 Ship To tests with fixed values (Rule 180) | not started on purpose; reminder set for Wed 30 Dec 09:10 his time | after the release of 29 Dec: read-only list, exact old and new words to him, no edit before his yes |
| 32 | 26 Dec 22:11 | Technician Production, run 90 on sv13755 (his answers 27 Dec: 1A Evidence Run; 2 "Yes and tag Chris ward and DM the defects to him with my slack key. You will create a thread name it accordingly and inside that thread keep on posting the links of the defects"; 3A keep assigned to Mudassir, I run them) | 335 of 352 Passed 28 Dec 00:10 UTC; the QA site is done except 10006205 (Nikola); 16 wait for Staging | build/technician-production-run/RESUME.md |
| 37 | 28 Dec 08:20 | Ship To Playwright hand-over for Mudassir (same kinds left out as Bill To, page, never flaky, quick) | package built: build/ship-to/playwright (357 tests; source handover-src/make_handover.py); proof pass h1 restarted 09:02 UTC (ST_WORKERS=7, headless, ~75 min); page https://claude.ai/artifact/52j1tUzkUM7ug4M6yp6tUR (slug 20a230f6-7bd0-4f43-822e-7b051ad5325a; data: report/playwright/make_pw_csv.py + runs.json + fixes.csv, 4 CSVs uploaded as assets, ArtifactData datasets tests/parts/left/fixes) `handover-src/prove.sh` | after h1: fix misses in e2e/handover-src, rebuild, h2 + two headed passes, README, Playwright status page, tell him the time and the link; DO NOT rebuild playwright/ while a pass runs |
