// relday.config.ts — 16 Dec 2026: Playwright config for the Bill To RELEASE-DAY tests on Staging (run 62 "Staging - …" items), run from build/bill-to/e2e:
//   cd build/bill-to/e2e && TZ=America/Edmonton BT_APP=https://app.staging.shopview.com BT_WORKPLACE="Staging Heavy Duty" BT_DPR=2 BT_SSO=… \
//     npx playwright test --config ../stg/relday/relday.config.ts [--grep @i296731]
// It reuses the suite's sign-in and helpers (../../e2e/fixtures) without touching the suite. No imports here on purpose (module resolution from this folder).
export default {
  testDir: '.',
  timeout: 1_500_000,
  workers: 1,
  fullyParallel: false,
  retries: 0,
  reporter: [['list']],
  use: { ignoreHTTPSErrors: true, screenshot: 'off', trace: 'off', actionTimeout: 60_000 },
};
