# Bill To — Playwright end-to-end suite (TMS run 62)

Automated versions of the Bill To manual test cases in **TMS run 62 "Bill To - Execution"** (https://tms.shopview.com/runs/62).
**One named test per manual case, TMS case id first** (`10000626 · The customer page shows Bill Invoices To with Change @c10000626`), so a red
result points straight at the case. `TMS-MAPPING.csv` lists every case → spec file → test.

Every automated case **passed by hand first** on the QA site (Rule 115: never automate a check that has not been run by hand). Expected results
come from the cases, which quote the Bill To PRD (Confluence page 1003585538) — never from the build.

## Run it

```bash
cd build/bill-to/e2e
npm ci && npx playwright install chromium
cp .env.example .env            # set BT_SSO (QA site / Staging) — see .env.example
set -a && . ./.env && set +a
npm test                        # all tests, one worker
npx playwright test --grep @c10000626     # one case
npx playwright test --headed    # watch it
npm run report                  # HTML report (failures keep a screenshot + trace)
```

- **Which site:** `BT_APP`. Bill To is on `https://sv12289.qa.shopview.com` today; switch to `https://app.staging.shopview.com` once it lands there.
  The run first checks the site HAS Bill To and stops with that sentence if not.
- **Sign-in:** `BT_SSO` = the `sv_sso_session` cookie of a browser signed in to that site (no password exists for Google sign-in). It lasts about
  two days. **For a nightly run** keep it in the CI secret store and refresh it, or give the suite a non-Google login — see "For the nightly run".
- **Data:** each test creates its own records (`BT-S<section>-<n> … <run stamp>`) through the app's own calls, so runs never depend on
  leftovers and nothing needs cleaning up (QA lead: test data is dummy; no cleanup).
- **One worker** on purpose: two sign-ins as the same person can end each other's session.

## For the nightly run (automation engineer)

- Needs Node 22, `npm ci`, `npx playwright install --with-deps chromium`, and the env vars above as secrets. Example workflow: `ci/github-actions-example.yml`.
- Open point: the Google session cookie expires; an unattended nightly job needs either a refreshed secret or a non-Google test login on the target site.

## Not automated (and why)

| Case | Why | How it is tested |
|---|---|---|
| 10001726 | long customer names in section 01 — still to write | by hand until written |

Restricted-permission cases (e.g. 10000636, 10000637, 10000653, 10000654) ARE automated: `fixtures/roles.ts` runs them as a staff member whose
role lacks the permission ("ZZ BT …" roles, "zz.bt.…" staff; made once per site through the Roles screen if missing), via the admin's
"switch user", and always switches back. Records for those tests are made BEFORE switching.

## Status

| Section | Cases | Automated | Verified green on the QA site |
|---|---|---|---|
| 01 Saved default Bill To on the customer page | 14 | 13 (10001726 long names: to do) | 13 / 13 green on sv12289, build v26.50.1-6506083, 15 Dec 2026 |
| 02 Bill Invoices To in New Customer and Edit Customer | 10 | 10 | 10 / 10 green on sv12289, build v26.50.1-6506083, 15 Dec 2026 |

`TMS-MAPPING.csv` lists every run-62 test: TMS run item, case id, section, title, its manual result, and the spec file + test that automates it
(regenerate with `python3 make_mapping.py`; needs the TMS token in `/tmp/tms/token`).
