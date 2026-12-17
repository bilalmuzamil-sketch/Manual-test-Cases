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
