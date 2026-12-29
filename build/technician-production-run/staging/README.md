# Technician Production on Staging: the 35 after-release tests of run 90

**Two starts live here: `start_staging.sh` (35 before/after tests, below) and `all/start_all.sh` (repeat of all test-site tests, last chapter).**

**State 29 Dec 2026, 11:10 UTC: Technician Production is NOT on Staging.** Proof: the page address `technician-production` does not occur in the main program Staging serves (it does on the test site), and the Reports menu has no such entry. Staging went from v26.52.4-487fd3d to v26.52.5-c02580c at about 11:00 UTC, still without it.

## ON HOLD since 29 Dec 2026, 11:17 UTC (QA lead: hold everything until his green signal)

Nothing runs. Nothing is to be read, prepared or started on Staging or the test site before that signal.

**Done:** readings before the release for 33 of 35 tests (`before/LIST.md`); the other two, 10008158 and 10008164, measure loading time on the new report and have no "before". Scripts for all 35, the plan, the comparison (tried on two readings of the same pages: no difference) and the start command.

**What the readings rest on:** 31 tests have their official pictures attached in the test system, all of them open. Today's reading was compared with those pictures by eye (totals, or the first rows) for every report except Parts Velocity (10008637), which was only read, not compared with its picture. The reports 10008639 to 10008645 and the pages 10008646, 10008652, 10008665, 10008666, 10008667 were read twice with the same result; 10006416 to 10006420 and 10008630 to 10008638 were read once. Staging changed its version at about 11:00 UTC: rows of `LIST.md` read after 11:00 that say v26.52.4 were read on v26.52.5 (the label is that of the start of the run).

**Not done:** Parts Velocity beside its attached picture · the nine scripts for the new report have never run (the report is not there), so expect a repair in one or two · the last check of `start_staging.sh --check` after these readings were saved · the times below are estimates.

**Next step after the green signal:** the round on the test site (`final/start.sh`); when the feature is on Staging: `start_staging.sh --check`, `start_staging.sh`, then `all/start_all.sh`.

    build/technician-production-run/staging/start_staging.sh --check    # is it there, sign-in, readings before, plan, scripts; changes nothing
    build/technician-production-run/staging/start_staging.sh --watch    # asks every 5 minutes until it is there; starts nothing
    build/technician-production-run/staging/start_staging.sh            # only after the QA lead's green signal
    build/technician-production-run/staging/start_staging.sh --status

The check ends with READY (the report is there), WAITING FOR THE RELEASE (all prepared, the report is not there) or NOT READY (with the problem).

## What the start does (about 50 minutes, 2 browsers)

1. **26 pages read again and compared row by row** with the readings of 29 Dec (`snap.spec.ts`, `compare.py`): every filter, column, row, order, figure and total; read only, every write is stopped in the browser. About 40 minutes.
2. **4 tests that only look** at ready records (10008167, 10008168, 10008403, 10008100). About 4 minutes, beside 1.
3. **2 that measure loading** (10008158, 10008164), alone. The range is counted in the report's own CSV first. About 6 minutes.
4. **3 that use a record up**, last: 10008165 (S2-54998), 10008166 (S2-55000), 10008099 (marks "Diagnose - Engine" of S2-15119 Complete). Spare records for a second go: S2-54999, S2-55001.

Results go to `/tmp/claude-0/tp/final/staging1/`; posting and judging as in `final/README.md` with `TP_ROUND=staging1`. The nine tests of 2 to 4 are held until somebody looked at their pictures once (`final/cleared.json`).

## Readings before the release

`before/LIST.md` has every page with time, version and pictures; `before/<test>.json` the filters, columns, totals, numbers and a fingerprint of every row. Full text and pictures stay in `/tmp/claude-0/tp/stg/before-2026-12-29` (customer and staff names; this repository is public). If that folder is gone, `compare.py` works with the fingerprints and still names the rows that differ. The official pictures are attached to the tests in the test system.

- **Parts Velocity (10008637):** Demand, Last Sale and On Hand speak of today, not of November; they are left out of the comparison (the attached pictures do not show them).
- **Long lists:** Parts Velocity, Inventory Value and Part Sales are read to 1,500 rows and the totals; all others completely.
- **10008646:** "Last month" moves on; only the filters are compared, as the test says.

## Order matters

Nothing of a repeat of the test-site round may be made on Staging before group 1 has finished: some of its records are invoiced with a date in last month or last quarter, and A/R Aging and Internal Work Orders are read for all locations.

## The repeat of all test-site tests on Staging (prepared 29 Dec 2026, offline; nothing of it has run)

Order given by the QA lead: 1. all tests on the test site · 2. the developers move the feature to Staging · 3. all tests again on Staging · 4. the release. On Staging: first `start_staging.sh` (the 35 before/after tests, they need untouched data), then this repeat.

    build/technician-production-run/staging/all/start_all.sh --check --offline   # asks no site: words, set-ups, steps, plan, times
    build/technician-production-run/staging/all/start_all.sh --check             # also asks Staging: sign-in, version, is the report there
    build/technician-production-run/staging/all/start_all.sh                     # only after the QA lead's green signal; 2 browsers, --lanes 3 or 4
    build/technician-production-run/staging/all/start_all.sh --post              # also writes the results into run 90; can be given later too
    build/technician-production-run/staging/all/start_all.sh --status            # --stop stops; the same start command goes on

It does not start before the 35 and the round on the test site have finished. Without `--post` the results are only gathered (whether they belong in run 90 or in a run of their own is not decided).

**Time** (401 tests, 8.8 hours of work as measured on the test site; Staging reckoned 15% slower, with 25 minutes of set-up and 30 minutes for second tries): **about 6.5 hours with 2 browsers, 5.1 with 3, 4.4 with 4.** Four browsers at once have never been tried on this machine (4 processors, 15 GB) nor on Staging; begin with 3 and raise while it runs: `echo 4 > /tmp/claude-0/tp/final/staging2/lanes`. The tests that measure loading run alone in any case.

**How it is built.** The files of the test-site round are not changed. `all/mirror.py` makes a copy of them at every start (`e2e-stg/`, `all/gen/`, never committed), with the site, the sign-in file, the folders, the two real shops and the technicians' names exchanged; every repair made during the test-site round is therefore taken over by itself. `all/special-all.ts` holds the tests that need something else on Staging. Site and sign-in are parameters (`TP_APP`, `TP_SSO` in `all/lane.sh`). Results: `/tmp/claude-0/tp/final/staging2/`; judging as on the test site, with `python3 staging/all/gen/looks.py`, `staging/all/judged.json` and `staging/all/cleared.json` (a "seen" text goes public: no names of real people).

**What the start makes on Staging before the first test:** 25 locations of our own with the names of the test site (TP Main, TP S3 to S9, TP D1 to D8, TP X1, TP Location-A, B, C, East, West, TP Two Days, Test-SV-13755 Location C and D) and one "TP Night …", each with our stock part, in the time zone where it is morning; 7 roles and 14 users of ours; during the run about 45 more locations and three new shops. At Staging Heavy Duty - 9919 it makes one job dated today for the two busiest technicians (three tests want them this month) and the jobs of 10008065 and 10008396, dated today too.

**Protected:** no repeated test names S2-54998 to S2-55004, S2-69830, S2-15119 or S2-33016, and nothing at Heavy Duty is dated in November or on 1 to 26 December (the check proves the first and refuses to start while yesterday lies before 27 December). 10006298 and 10008604 give invoices at our own locations a date in last month or last quarter; they run at the end, but from then on "All locations" of A/R Aging and Internal Work Orders no longer equals the pictures.

### Tests that cannot be followed on Staging as they are worded (17)

Their words name a place, a record or a person of the test site. The words are not changed by us; the results of the 14 that run are held until the QA lead decides.

| Test | What its words name | On Staging |
|---|---|---|
| 10008149, 10008150, 10008160 | South Dallas Service Center; in two of them also a technician there | run at Staging Heavy Duty - 9919 (the same data copy) with the busiest technician there |
| 10008396 | South Dallas Service Center and Fort Worth Fleet Center | run at Staging Heavy Duty - 9919 and Staging Lethbridge - 4310 |
| 10006351 | a technician at South Dallas, S2-9910 to S2-10081 of September 2025 | runs at Heavy Duty; the start looks up who did those lines |
| 10006229 | Fort Worth Fleet Center, S3-15213, its technician | runs at Lethbridge if the record is there; the start looks |
| 10008587 | Fort Worth Fleet Center, S3-11305 | runs at Lethbridge |
| 10006254, 10008057, 10008596 | TP S4 with ready records (a labor fee that belongs to no line; one is S13755-20874) | the same records are made fresh at our TP S4, dated today (10008057: yesterday and today) |
| 10006255 | Test-SV-13755 Location D, S-19910 | same record made fresh, other names |
| 10006269 | Location D, S-19911, a technician deleted after clocking | made fresh by sending clock record and deletion at the same moment (up to 14 tries) |
| 10006303 | Location D and C, S-19912, a rate of another location | made fresh through a saved line of Location C |
| 10008096 | TP X1, two customers that differ in an accent | both customers made at the same moment |
| 10006326, 10008650 | Location D, S-19920, a job without a customer | **do not run.** Such a job can only be made by deleting its customer at the same moment, and until it is invoiced it stops the Completed tab of its location for everybody |
| 10006378 | Test-SV-13755 Location C, over 50,000 rows | **does not run.** 30,000 rows would have to be added in bulk; "Select all" of the locations is grey with more than 50 locations |

Also not in the repeat: **10006309** (words fine): its three lines are finished on three different days, so it can run about 25 hours after its first line. 10008650, 10006326, 10006309 and 10006378 make the 4 of 405 that do not run.

Runnable as worded, the test site is only an example or a way of speaking: 10006222, 10006320, 10008146, 10008147, 10008148, 10008159, 10008581, 10008586 (a location with a year of work: Heavy Duty), 10008169 (a shop with 140 labor rates or more: to be counted), 10006198, 10006205, 10008407 ("the address of the test site with /register"). 10008610 needs two locations with different number beginnings: possible on Staging, not on the test site.

### What still needs the real site

- Whether our own locations, roles and users can be made on Staging as on the test site (same calls, never tried there).
- The report's answer with the shop's technicians: who has over 1,000 lines and 1,000 hours last year, who has work last month only (10006300, 10008077); whoever is missing is named in `status` and that test stops with the reason.
- S3-15213, S3-11305 and S2-9910 to S2-10081 on the Staging copy; the number of labor rates.
- The seven self-made records above, first run: look at their pictures before clearing them (`all/gen/look.json`, 23 tests).
- The invitation mail of a new shop on Staging; the real speed; four browsers at once.
