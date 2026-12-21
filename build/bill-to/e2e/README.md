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

- **Which site:** `BT_APP`, default `https://app.staging.shopview.com` (17 Dec 2026: the suite runs on Staging, in the cloud both headless and headed; the QA sites were retired on 16 Dec). The run first checks the site HAS Bill To and stops with that sentence if not.
- **Sign-in:** `BT_SSO` = the `sv_sso_session` cookie of a browser signed in to that site (no password exists for Google sign-in). It lasts about
  two days. **For a nightly run** keep it in the CI secret store and refresh it, or give the suite a non-Google login — see "For the nightly run".
- **Data:** each test creates its own records (`BT-S<section>-<n> … <run stamp>`) through the app's own calls, so runs never depend on
  leftovers and nothing needs cleaning up (QA lead: test data is dummy; no cleanup).
- **One worker** on purpose: two sign-ins as the same person can end each other's session.

## For the nightly run (automation engineer)

- Needs Node 22, `npm ci`, `npx playwright install --with-deps chromium`, and the env vars above as secrets. Example workflow: `ci/github-actions-example.yml`.
- Open point: the Google session cookie expires; an unattended nightly job needs either a refreshed secret or a non-Google test login on the target site.

## PRD v38 (21 Dec 2026)
- `tests/11b-reverse-accountinghub-on.spec.ts` — case 10007759 (S11-R5b: AccountingHub's blocked message instead of the Reverse warnings). Library only, NOT in run 62 and NOT in the hand-over set (QA lead 21 Dec). Its own file on purpose: it needs AccountingHub ON, and every other Reverse test hides it in the shared browser. Proved on Staging v26.50.3-f7114a1 alone (r5b ×2) and after the hiding tests (r5e ×2).
- The 11 Reverse warning tests got a precondition line (organization without AccountingHub live); their scripts already hide AccountingHub, so no script change (Rule 169), re-run r5e ×2.

## Not automated (and why)

Rule 115: a case is automated only when a test can judge it fairly; otherwise it stays a hand check and is named here.

| Case(s) | Why it stays a hand check |
|---|---|
| QuickBooks: 10000841, 10000842, 10000843, 10000844, 10000847, 10005189, 10001745, 10005347, 10005348 | each reads the QuickBooks sandbox company itself (needs an Intuit sign-in a nightly machine does not have; we never type Intuit passwords or pass CAPTCHAs) or needs a "name twin" whose set-up includes a rename INSIDE QuickBooks. A test that skipped those steps would pass while proving nothing. 10000845 (no QuickBooks link) IS automated |
| 10000673 | needs a paid work order set back to Complete by a developer — a state the product itself refuses to create |
| 10000959 | needs an invoice made before the Bill To release — cannot be created any more |
| 10005314 | needs a maintenance service set up and back-dated on screen; writing it costs more than running it by hand three times |
| 10000926 (waits on Chris question 46), and Design 10005390, 10005391, 10005397, 10005399 | need a location's "Remit To" set a particular way (or a new location) on the Settings screen — an org-wide change that alters every other document test; costlier to automate safely than to run by hand |
| 10005473 step 3 | the hover tooltip on a long Bill To name did not appear headless in two attempts (the "..." part IS automated) |
| 10000887 | an imported historical invoice — needs the Invoices import file |
| 10000834, 10006518 | the result is the "New Invoice Ready" email in a real mailbox — steps 1-2 and the setup ARE automated since 17 Dec 2026 in `tests/zz-stg-invmail.spec.ts` (seed → register from the invitation → invoice on screen); the mailbox step is read by hand with Gmail and drawn with `run62/mailtable.mjs` |
| 10006521 | needs a Canadian Interac card on the card reader; the portal's simulator list offers none. 16 Dec 2026: the Stripe Terminal SDK's own simulator setting (paymentMethodType interac_present) gives one — see 10006528 in 15-customer-portal.spec.ts (BT_NEW1216=1); 10006521 not converted yet |
| 10006522 | needs a developer to cut the portal off from ShopView for the deposit check |
| 10006520 step 6 | the refund emails need a real mailbox, and the shop copy needs the portal's Payment Notifications switched on |
| "Staging - …" / release-day cases (10005190, 10000846, 10000857, 10000860, 10005188, 10005345, 10005192 …) | compare with before-values taken on Staging; run on Staging on release day |
| Design — what stays a glance | the 81 automated Design tests check words, order, placement, colour family and wrapping/overlap (fixtures/design.ts); box borders, roundness and exact likeness to the attached pictures stay a quick human look |

**Customer portal sign-in** (10000839, 10005956, 10000832, 10005188, 10000833) runs when `BT_PORTAL_EMAIL`, `BT_PORTAL_PASS` and `BT_PORTAL_CUSTOMER_ID` name a registered portal contact and its customer; 10006519 also needs a second contact of another customer (`BT_PORTAL2_EMAIL`, `BT_PORTAL2_PASS`, `BT_PORTAL2_CUSTOMER_ID`). See `.env.example`; without them those tests skip and say why. 10000837 and 10000838 need no contact. 10006520 needs a card reader registered for the location (portal → Settings: Point of Sale; on the QA site the simulated "ZZ BT simulated reader") and holds the portal's own capture call for a few seconds to make the Bill To change land between the check and the charge (the window the PRD accepts) — the request is delayed, never changed.

**"Collect In Portal" greyed out ("No active location")** means the test browser has no active location: the app keeps it in the browser (localStorage `location`, written by the normal sign-in). `fixtures/boot.ts` writes it (15 Dec 2026, L0859); a hand-made sign-in must pick the location from the profile menu once.

Restricted-permission cases ARE automated: `fixtures/roles.ts` runs them as a staff member whose role lacks the permission ("ZZ BT …" roles,
"zz.bt.…" staff; made once per site through the Roles screen if missing), via the admin's "switch user", and always switches back. Records for
those tests are made BEFORE switching. Because "switch user" changes the shared sign-in, never run two copies of the suite at once.

**AccountingHub on the QA site:** it blocks Reverse on paid invoices. Tests about the Reverse Warning window hide AccountingHub in THEIR OWN
browser only (`hideAccountingHub()`, L0844) — nothing changes for the company.

## Status (15 Dec 2026, sv12289 builds v26.50.1-6506083 → v26.50.2-ab9ad31)

| Section | Tests in run 62 | Passed by hand | Automated |
|---|---|---|---|
| Saved default Bill To on the customer page | 14 | 14 | 14 |
| Bill Invoices To in New Customer and Edit Customer | 10 | 10 | 10 |
| Bill To on the work order and part sale Customer card | 24 | 24 | 22 |
| Authorizer list when someone else pays | 10 | 10 | 10 |
| Locked Bill To - invoiced and deposits | 22 | 20 | 20 |
| Change Customer with a Bill To | 16 | 16 | 16 |
| Invoicing to the Bill To | 39 | 38 | 37 |
| Customer, Bill To and Remit Payment To on invoices and estimates | 23 | 21 | 16 |
| Invoice email to the Bill To | 10 | 9 | 9 |
| Receivables follow the Bill To | 12 | 11 | 11 |
| Reverse and invoice again | 14 | 13 | 13 |
| Deleting a customer that pays for others | 12 | 11 | 11 |
| Work Order Log | 9 | 9 | 9 |
| Asset Work Orders tab - whole history and Customer filter | 8 | 8 | 8 |
| Customer portal | 14 | 10 | 9 |
| QuickBooks sync | 12 | 10 | 1 |
| AccountingHub | 5 | 5 | 4 |
| IBS and invoice export | 7 | 5 | 5 |
| API - Public API Bill To on work orders and invoices | 7 | 7 | 7 |
| Totals and balances follow the Bill To | 7 | 7 | 7 |
| Release day | 9 | 1 | 0 |
| What must not change | 12 | 11 | 10 |
| Internal and No Charge work orders | 11 | 11 | 11 |
| Design — how it looks | 85 | 85 | 81 |
| **Total** | **392** | **366** | **341** |

**Latest runs on the QA site (sv12289, build v26.50.2-ab9ad31, 16 Dec 2026 ~08:30 UTC):** 344 tests automated — **299 passed their latest run, 42 still fail, 3 new gated portal tests (C10006526/27/28, `BT_NEW1216=1`)** passed in the worker's own runs; 51 stay hand checks.
In the hand-over count (customer and work order screens, invoices and money, reverse and invoice again, Public API): **224 of 225 pass**. Left: 10000813 — step 4's header location switch does not take in the script (header stays Fort Worth Fleet Center). 10000737's Expected was changed on the QA lead's say-so (16 Dec: no "Add Deposit" on a Complete work order) and passes; 10000778 passes (part sale part authorized + picked, payer on Net 30, invoice charged to the account — playbook §Z.4).
**Accounting Hub is back** (redeployed by Dipesh 16 Dec) and its **4 tests pass**. Design (34 failing) is out of the hand-over count.

Verification on the QA site is running section by section; the latest pass/fail of every automated test is in the run log, and any test that
fails for its own reasons is fixed or, after two attempts, dropped to a hand check (Rule 115).

`TMS-MAPPING.csv` lists every run-62 test: TMS run item, case id, section, title, its manual result, and the spec file + test that automates it
(regenerate with `python3 make_mapping.py`; needs the TMS token in `/tmp/tms/token`).

### What the nightly run needs to stay steady (learned in the 18 Dec 2026 proof runs)

- **Its own quick-login account, used by nobody else while it runs.** Every sign-in through quick-login key `admin` starts a new session for that account
  and ENDS the previous one. On 18 Dec 08:59 UTC test 10000873 signed in at 08:59:35, its calls answered 200 until 08:59:39, and at 08:59:49 every call
  answered `401 session_expired` — someone else signed in as the same account in those ten seconds (nothing in the run did). Run nightly against a
  key/account reserved for it, or at an hour when nobody else uses quick-login `admin` on the target site. One worker only, for the same reason.
- **The Google session cookie (BT_SSO) has a fixed end, about 24 h after it was made.** Signing out of the app and in again returns the SAME cookie;
  a sign-in from a private (Incognito) window gives a new one at any time. Check a cookie without disturbing a running job: GET
  `/api/auth/me/fe-permissions` with only `sv_sso_session` → `not_authenticated` = alive, `sso_required` = ended.
- **BT_PUBLIC_API_KEY** (file 19, Public API) comes from the CI secret store; it is never written into the repository.
- **Slow site:** `fixtures/pace.ts` stretches fixed pauses by the site's measured speed (median of the last 40 answers ÷ 600 ms, at most ×3; the test time
  limit grows too). `BT_PACE=0` turns it off; `BT_PACE_BASE_MS`, `BT_PACE_MAX` tune it. A pause that waits for a message ends as soon as the message shows.
- **The site keeps every run's records.** Staging passed 8,000 customers in a few days. Tests look records up by unique names (each run adds a random
  word) and never by "the first N rows". The Counter Sale customer is found by name, then by scanning every page; `BT_COUNTER_SALE=<its name>` skips that.

## Hand-over scope for Mudassir (QA lead, 17 Dec 2026)
His words: *"exclude it from playwrite automated script too while excluding the design and post release and Quick books and portal related tests and all those tests in which we required help from the developers"* ("it" = 10000673, the old paid work order).
- The list is `handover-scope.csv` (made by `build/bill-to/report/handover_scope.py` from the live run-62 list): **258 tests in the hand-over suite, 129 left out** — 85 design · 18 post-release (release-day) · 14 Customer portal · 11 QuickBooks · 1 that needed a developer (10000673; 10006522 also needs one and is in the portal group). Developer help was found by scanning every run-62 result comment for "developer"/"Dipesh"; the three AccountingHub tests only quote a developer's explanation of a sync delay and stay in.
- The left-out tests' spec files stay in this folder (Rule 115); the hand-over run simply does not select them.

### Running the hand-over set (17 Dec 2026)

```bash
npm run handover            # the hand-over set only, headless (239 tests in 21 files since 20 Dec)
npm run handover:headed     # the same with the browser on screen
```

- `playwright.handover.config.ts` selects the cases in `handover/handover-cases.txt` (no shell variables, so it runs the same on Windows, macOS, Linux and CI).
- **7 of the 258 hand-over cases are not in this set yet**: they need data the product cannot make on demand or a special location setup.
  They stay hand checks for now: 10000959 (invoice from before the Bill To release), 10000887 (imported historical invoice),
  10005314 (work order made from a due maintenance service — written as a one-off Staging check, `tests/zz-stg-old.spec.ts`),
  10000935 (batch invoice from AccountingHub), 10005339 / 10005478 / 10005479 (need a location with a specific Remit To setup).
- Extra evidence files (PDFs, notes) go to `test-results/evidence/` unless `BT_EVDIR` names another folder.
- The `zz-*` files are our own one-off Staging checks; they are skipped unless `BT_ONEOFFS=1`.
- How steady it is: `handover/PROOF.md` — the whole set run three times headless and once headed on Staging, every test's result per run.

### Hand-over status (20 Dec 2026) — 239 tests
- **20 Dec 2026, later:** three quick-click tests added (10006546, 10006547, 10006549 — file 25), each passed twice without a screen and twice on screen on Staging (10:43–11:06 UTC). Left out: 10006545 (needs a simulated slow connection) and 10006548 (its message depends on click timing the app decides; not repeatable).
- **20 Dec 2026:** on the QA lead's word, 15 tests that needed a Staging before-release snapshot were taken out of the hand-over set (handover-scope.csv, reason column). The remaining 236 are unchanged and keep the 19 Dec proof below.

### Hand-over status (19 Dec 2026, 10:26 UTC) — all 251 ready
- **All 251 tests in the hand-over set are ready.** Each passed in a whole-file run with the browser on screen (Xvfb) AND in a whole-file run without a screen, both started after the last change to its spec or to the shared code, with no failure in any run since that change. One worker, no retries, on Staging (`Staging Lethbridge`).
- Per-test record: `../report/automation-tests.csv` (column `ready`); every run: `handover/PROOF.md`; every cause found and fixed: `../report/automation-fixes.csv`.
- Shared helpers a new test should use, because each one closed a real flaky failure: `gotoReady` (re-opens a page that half-loaded, up to 5 tries with pauses when Staging stops answering), `clickCreateInvoice` (waits for the invoice-create reply, not a fixed pause), the page guard in `fixtures/test.ts` (reloads "This section could not load"; a flow that builds on-screen state must check it survived and redo it once — see `payWindow` in `tests/10-receivables.spec.ts`), and a per-run word at the start of new names (`tests/03`, 10000686) so earlier runs' records never crowd a search.
- **Run conditions the nightly job needs:** a quick-login account nobody else signs in with while it runs (a second sign-in ends the first session — 10000873 failed once that way on 18 Dec); one run at a time against the same account; about 3 hours per pass headless, longer headed; set the sign-in values and `BT_PUBLIC_API_KEY` as in `.env.example`.

> **Before any Playwright work (Rule 168 amendment, QA lead 2026-12-20):** read `build/PLAYWRIGHT-PLAYBOOK.md` — mistakes never to repeat, traps already solved, speed-ups, the hand-over checklist; and before building a hand-over set, ask the QA lead the exclusion question in its §A (the kinds left out of the Bill To hand-over to Mudassir, with this feature's counts and my recommendation).
