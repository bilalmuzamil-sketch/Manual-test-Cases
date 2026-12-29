# Technician Production on Staging: the 35 after-release tests of run 90

**State 29 Dec 2026, 11:10 UTC: Technician Production is NOT on Staging.** Proof: the page address `technician-production` does not occur in the main program Staging serves (it does on the test site), and the Reports menu has no such entry. Staging went from v26.52.4-487fd3d to v26.52.5-c02580c at about 11:00 UTC, still without it.

## ON HOLD since 29 Dec 2026, 11:17 UTC (QA lead: hold everything until his green signal)

Nothing runs. Nothing is to be read, prepared or started on Staging or the test site before that signal.

**Done:** readings before the release for 33 of 35 tests (`before/LIST.md`); the other two, 10008158 and 10008164, measure loading time on the new report and have no "before". Scripts for all 35, the plan, the comparison (tried on two readings of the same pages: no difference) and the start command.

**What the readings rest on:** 31 tests have their official pictures attached in the test system, all of them open. Today's reading was compared with those pictures by eye (totals, or the first rows) for every report except Parts Velocity (10008637), which was only read, not compared with its picture. The reports 10008639 to 10008645 and the pages 10008646, 10008652, 10008665, 10008666, 10008667 were read twice with the same result; 10006416 to 10006420 and 10008630 to 10008638 were read once. Staging changed its version at about 11:00 UTC: rows of `LIST.md` read after 11:00 that say v26.52.4 were read on v26.52.5 (the label is that of the start of the run).

**Not done:** Parts Velocity beside its attached picture · the nine scripts for the new report have never run (the report is not there), so expect a repair in one or two · the last check of `start_staging.sh --check` after these readings were saved · the times below are estimates.

**Next step after the green signal:** `start_staging.sh --check`; when it says READY, `start_staging.sh`.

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

## A repeat of the 405 test-site tests on Staging: what it would take (not built)

**Time:** about 5.5 hours with 2 browsers (Staging answers more slowly), plus about half a day to change and try the scripts.

- **Locations:** 21 standing locations of our own ("TP Main", "TP S3" …, "TP Location-A/B/C", East, West), about 45 new ones during the run, one "TP Night": all have to be made on Staging, with the stock part. The list of locations of everybody who works there gets about 70 entries longer.
- **Roles and users:** 7 roles and 14 users of ours, made the same way; the setup file (`setup.json`, `users.json`) holds ids of the test site and needs one copy per site.
- **Ready records that exist only on the test site:** 10006229, 10006254, 10006255, 10006269, 10006303, 10006309, 10006326, 10006378 (50,000 rows), 10008057, 10008096, 10008587, 10008596, 10008650: made again, found again, or left out.
- **Real shops:** South Dallas Service Center is Staging Heavy Duty - 9919 and Fort Worth Fleet Center is Staging Lethbridge - 4310 (same data copy, other names in the words of 21 tests). At Heavy Duty nothing may be made with a date in November or on 1 to 26 December.
- **Clock:** the same trick as on the test site (own locations moved to the time zone where it is morning); Heavy Duty stays America/Edmonton.
- **New shops (3 tests)** and **the connection tests (5)** can run there as they are; on Staging a lost connection does not jump to a sleeping page.
- **10008610** can only be done there or with ready invoices: on the test site all new numbers start with S13755-.
