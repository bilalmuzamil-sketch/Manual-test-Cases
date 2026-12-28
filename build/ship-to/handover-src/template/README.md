# Ship To: automated tests for Staging

{{N}} tests of the Ship To feature, one per manual test, each named with its case number (`10005730 · A long Ship To banner …`).
Manual tests: https://tms.shopview.com/runs/70 · Status page: https://claude.ai/artifact/52j1tUzkUM7ug4M6yp6tUR

## Start (once per computer)

```bash
cd build/ship-to/playwright
npm ci
npx playwright install chromium      # Linux: npx playwright install --with-deps chromium
cp .env.example .env                 # then fill in BT_SSO, see below
npm run check                        # says "Ready" or what is missing and how to fix it
```

**BT_SSO** is the value of the cookie `sv_sso_session`. Sign in at https://app.staging.shopview.com, open the browser's developer tools,
Application, Cookies, copy the value. It lasts about a day; `npm run check` tells you when it has ended. Never commit it.

## Run

```bash
npm run handover                     # everything, no browser window
npm run handover:headed              # everything, with the browser on screen
npx playwright test -g @c10005730    # one test
npx playwright test tests/05-*       # one area (add --headed to watch)
npm run report -- playwright-report/side-by-side
```

`npm run handover` runs in two parts, the way it was proved: first the tests that can run side by side (`ST_WORKERS`, default 3), then the
few marked `@alone`, one by one, because they switch something for the whole company. It ends with one line: `SHIP TO SUITE: … passed, … failed`.
No test is repeated: a pass is a pass at the first try.

## Good to know

- **Data:** every test makes its own customers, work orders and invoices, with a random code in the names. Nothing has to be prepared or cleaned up.
- **Location:** the tests work at the location whose name holds `BT_WORKPLACE` (Staging Heavy Duty). It needs its own 5% tax and another location in its "Remit To" field.
- **"Internal Work Orders"** (Settings, Work Orders) must be on, as it is on Staging. The tests about closed No Charge and Internal work orders only read it; when it is off they stop and say so.
- **One run at a time.** Two runs at once would switch the older invoice layout under each other. Several workers inside one run are fine.
- **Slow Staging:** fixed waits grow with the measured speed of the site; the log then says `pace: …`.
- **Public API tests** (area 14) make their own API key on the first run and keep it in `work/` (not committed).
- **Printed PDFs** are checked by their text and its place on the page. `pdftoppm` (poppler) only adds a picture of the PDF; without it the checks are the same.
- **When a test fails:** the report shows every sentence of the written test as a step, and which one stopped. Run that test again with `ST_TRACE=1` for a full trace.
- **Moving tests into ShopView's own `e2e/` folder:** since 28 December 2026 its check (pull request 5382) wants a `@C…` case id, a `@P…` priority and a comment block that matches the test in the TMS on every new test. This folder does not need them.
- **Sign-in ended during a run:** every following test fails with "Could not sign in". Fill in a new BT_SSO and start again.

## How it is built

- `cases/*.json`: the written tests, word for word as in the TMS (set-up, steps, expected results).
- `tests/*.spec.ts`: one Playwright test per case, one file per area.
- `steps/`: the step definitions. Each sentence of a case is matched to one definition; a sentence without one, or an expected line nobody checked, fails the test.
- `fixtures/`: sign-in, making records, reading PDFs, waiting.
- `TMS-MAPPING.csv`: case, area, file. `handover-scope.csv`: every test of the run, in or out, with the reason.
- `ci/github-actions-example.yml`: an example for a cloud run.

This folder is made by `../handover-src/make_handover.py` from `../e2e` and `../../bill-to/e2e/fixtures`. Change it there, not here.

## Records that must stay on Staging

Two tests use a record that was made once and stays there. Please do not delete or change them:

- the location **ZZAUTOTEST No Tax Location**, which has no tax on purpose (test 10005906);
- the customer of the second company **ZZAUTOTEST Second Org** (test 10005659; nobody has to sign in there).

Two tests (10005760 and 10005915) are skipped on the first day of a month: they work with a payment dated yesterday, and the report shows a payment of another month differently.

If ShopView itself ends the sign-in while a test is going (for example because somebody changed the rights of the Admin user), that one test signs in again and starts over once; the log says `SIGN-IN ENDED`. Any other failure stays a failure at the first try.

## Left out (still run by hand)

Design, QuickBooks, customer portal, release-day tests, tests that needed values saved before the release, and tests that need a special connection
setting (offline, slowed, or a made-up server failure).
