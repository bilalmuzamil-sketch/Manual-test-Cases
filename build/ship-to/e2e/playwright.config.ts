/**
 * Ship To (TMS run 70) — runner config. It reuses the proven Bill To harness (build/bill-to/e2e/fixtures: sign-in, seeding, PDF reading, pictures),
 * so specs import `test, expect, stepShot` from '../../../bill-to/e2e/fixtures/test.js' and nothing from 'playwright/test' directly
 * (two copies of the runner refuse to work together). Start it with ./run.sh, which sets the site and the sign-in.
 */
export default {
  testDir: './tests', timeout: 600_000, expect: { timeout: 15_000 }, workers: 1, retries: 0, fullyParallel: false,
  use: { screenshot: 'on', trace: 'retain-on-failure' },
};
