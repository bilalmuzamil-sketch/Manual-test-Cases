import { defineConfig } from 'playwright/test';
/**
 * Bill To — end-to-end suite for TMS run 62 (https://tms.shopview.com/runs/62).
 * Every test is named with the TMS CASE id of the manual case it automates, first, and tagged with it (`--grep @c10000626` runs one case);
 * TMS-MAPPING.csv lists every case → spec → test. Each test makes its own records (names carry a run stamp), so runs never depend on
 * leftovers. Sign-in: BT_SSO (QA sites / Staging) or BT_USER + BT_PASS (production) — see README.md. Nothing secret is committed.
 */
if (process.argv.some((a) => a === '--headed' || a === '--debug' || a === '--ui' || a.startsWith('--ui=')) || process.env.PWDEBUG) process.env.BT_HEADED = '1';
export default defineConfig({
  testDir: './tests',
  // 17 Dec 2026 (hand-over): the zz-* files are our own one-off Staging checks, not part of the suite Mudassir runs; BT_ONEOFFS=1 includes them.
  testIgnore: process.env.BT_ONEOFFS ? [] : ['**/zz-*.spec.ts'],
  globalSetup: './global-setup.ts',
  timeout: 240_000,
  expect: { timeout: 20_000 },
  // One worker: two sign-ins as the same person can end each other's session.
  workers: 1,
  fullyParallel: false,
  retries: 0,
  reporter: [['list'], ['json', { outputFile: 'results/e2e-results.json' }], ['html', { open: 'never' }]],
  use: { baseURL: process.env.BT_APP || 'https://app.staging.shopview.com', ignoreHTTPSErrors: true, screenshot: (process.env.BT_SHOTS || (/staging/.test(process.env.BT_APP || '') ? 'on' : 'only-on-failure')) as any /* 16 Dec 2026: every Staging result carries a picture (Rules 130/148) */, trace: 'retain-on-failure', actionTimeout: 60_000 },
});
