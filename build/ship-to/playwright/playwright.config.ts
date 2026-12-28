import fs from 'fs'; import { fileURLToPath } from 'url'; import { defineConfig } from 'playwright/test';
/**
 * Ship To — end-to-end suite (TMS run 70). Every test starts with the TMS CASE id it automates and is tagged with it: `npx playwright test -g @c10005730`.
 * Settings come from `.env` in this folder (copy .env.example); a real environment variable wins over the file. Nothing secret is committed.
 */
const env = fileURLToPath(new URL('./.env', import.meta.url));
if (fs.existsSync(env)) for (const l of fs.readFileSync(env, 'utf8').split(/\r?\n/)) { const m = l.match(/^\s*([A-Z][A-Z0-9_]*)\s*=\s*(.*?)\s*$/); if (m && m[2] && process.env[m[1]] === undefined) process.env[m[1]] = m[2].replace(/^(["'])(.*)\1$/, '$2'); }
process.env.BT_APP ||= 'https://app.staging.shopview.com'; process.env.BT_WORKPLACE ||= 'Heavy Duty'; process.env.ST_LITERAL ||= '1'; process.env.ST_STRICT ||= '1'; process.env.ST_TIDY ||= '1'; process.env.BT_STEPSHOTS ||= '0';
if (process.env.BT_SSO) process.env.BT_SSO = process.env.BT_SSO.replace(/^sv_sso_session=/, '').trim();
if (process.argv.some((a) => a === '--headed' || a === '--debug' || a === '--ui' || a.startsWith('--ui=')) || process.env.PWDEBUG) process.env.BT_HEADED = '1';
export default defineConfig({
  testDir: './tests', globalSetup: './global-setup.ts',
  timeout: 480_000, expect: { timeout: 15_000 },
  // Each worker signs in once and makes its own records, so several can run side by side. Tests that change a company-wide setting are tagged @alone; run.mjs runs them afterwards, one by one.
  workers: +(process.env.ST_WORKERS || 1), fullyParallel: true, retries: 0,
  reporter: [['list'], ['json', { outputFile: process.env.ST_JSON || 'results/results.json' }], ['html', { open: 'never', outputFolder: process.env.ST_HTML || 'playwright-report' }]],
  outputDir: process.env.ST_OUT || 'test-results',
  use: { baseURL: process.env.BT_APP, ignoreHTTPSErrors: true, screenshot: 'only-on-failure', trace: process.env.ST_TRACE ? 'retain-on-failure' : 'off' /* a trace of every test costs about a third of the time: set ST_TRACE=1 and run the one failing test again */, actionTimeout: 60_000 },
});
