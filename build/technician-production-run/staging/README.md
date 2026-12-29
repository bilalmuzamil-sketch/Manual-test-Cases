# Technician Production on Staging: the 35 after-release tests of run 90

**State 29 Dec 2026, 11:10 UTC: Technician Production is NOT on Staging.** Proof: the page address `technician-production` does not occur in the main program Staging serves (it does on the test site), and the Reports menu has no such entry. Staging went from v26.52.4-487fd3d to v26.52.5-c02580c at about 11:00 UTC, still without it.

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
