# Mudassir hand-over — preparation notes (started 17 Dec 2026, while Staging runs)

QA lead, 17 Dec: the scripts handed to Mudassir run **headless and headed, on cloud and any machine, and must not be flaky at all**.
Scope: `handover-scope.csv` (258 in / 129 out: design, post-release, QuickBooks, Customer portal, developer-help tests).
This job starts **after** Staging testing is finished (his order). These are the findings to fix then, found by scanning (no Staging used).

| # | Finding | Where | Fix planned |
|---|---|---|---|
| 1 | 844 fixed `waitForTimeout` pauses across the specs | tests/*.ts | replace, in the 258 in-scope tests, with waits on what the next step needs (`expect(...).toBeVisible()`, `waitForResponse`, poll loops) — a fixed pause is the usual cause of "passes here, fails on a slower machine" |
| 2 | machine paths `/home/user/...` and `/tmp/claude-0/...` for evidence folders | tests/15-customer-portal.spec.ts, tests/08-documents-address-row.spec.ts, the zz-* specs | evidence under `test-results/` or an env var with a relative default; the zz-* Staging one-offs are not handed over |
| 3 | boot finds Playwright/Chromium in two possible places | fixtures/boot.ts | keep the fallback, document `npx playwright install chromium` for a plain machine |
| 4 | sign-in by a cookie copied into an env var (`BT_SSO`) | fixtures/boot.ts | document the env vars in the README (`.env.example`, never a real value), and the login path he uses |
| 5 | Staging-only traps found today (L0913): New Line window on a phone, slow lists | tests/24-design.spec.ts | design is out of scope, but the same retry helpers go into fixtures/ui.ts for the in-scope tests |
| 6 | flakiness proof | — | each in-scope test run 3× headless + 1× headed on Staging; anything not 4/4 is fixed or moved out with the reason |

## Step 1 — inventory of fixed pauses (17 Dec 2026, 14:03 UTC)
187 of the 258 hand-over tests are written as one `test('<case> …')` each and were counted directly; the other 71 are built in loops or shared
helpers and are counted when their file is worked on. Inside the 187: **467 fixed pauses**. Worst files first (work order):
07-invoicing (86) · 10-receivables (65) · 03-job-customer-card (38) · 05-locked (38) · 22-must-not-change (30) · 11-reverse (28) · 08-documents (26) ·
02-customer-windows (22) · 12-delete-payer (22) · 14-asset-tab (20) · 23-internal-no-charge (19) · 01, 04, 20 (16 each) · 13 (9) · 17 (7) · 06, 09, 18 (3) · 19 (0).
Method per file: replace each pause with a wait on what the next line needs (a visible element, a response, a value read back); run the file 3×
headless + 1× headed on Staging; a test not 4/4 is fixed or moved out of scope with its reason in the README.


## Progress
- 17 Dec 14:35 UTC — finding 2 DONE: evidence folders go through `evDir()` (fixtures/test.ts; default `test-results/evidence/<name>`, `BT_EVDIR` overrides); tests 08 and 15 changed; the zz-* one-off files are left out by `testIgnore` unless `BT_ONEOFFS=1` (354 tests in 23 files without them, 387 in 36 with). tsc clean. Our own runs set BT_ONEOFFS=1 and BT_EVDIR in /tmp/claude-0/portal-stg-run.env.
- Next: finding 1 (fixed pauses), worst files first: 07, 10, 03, 05, 22, 11, 08.
- 17 Dec 14:30 UTC — `openCustomer` (91 uses) now waits for the card's "Contacts" label + up to 3 s network quiet (`settle()` in fixtures/ui.ts) instead of a fixed 3.5 s. Proved once: tests/01 on Staging 14 passed (log /tmp/claude-0/q-ho1.log). Still owed: the 3x headless + 1x headed proof, on the next sign-in.
- Edits made after the 14:34 sign-in expiry are listed here as UNPROVED until run.
- 17 Dec 14:36 UTC — `openJob` (127 uses) changed to wait for the job card (Bill To field or phone details toggle) + network quiet + up to 2.5 s for the "New Line" window. UNPROVED: the proof run (tests/03 + 05) was cut by the sign-in expiring (40 tests 'Google session has expired'); rerun tests/03 + 05 on the next sign-in before going further.
- 17 Dec 15:05 UTC — `openJob` change PROVED: tests/03 + tests/05 on Staging, 42 passed (27.2 min, log /tmp/claude-0/q-ho2b.log).
- 17 Dec 15:06 UTC — `npm run handover` (playwright.handover.config.ts, 251 tests in 20 files) added; proof pass h1 queued (`handover/proof.sh h1`), results → handover/PROOF.md.
- 17 Dec ~15:20 UTC — QA lead: *"on cloud all those tests are run in headed and headless mode both and they run on staging"*. Defaults now Staging (fixtures/boot.ts APP, playwright.config baseURL, .env.example); `ci/github-actions-example.yml` rewritten for Bill To (matrix headless + headed under Xvfb, one after the other). Proof passes: h1/h2/h3 headless + `headed` under xvfb-run, all on Staging.
