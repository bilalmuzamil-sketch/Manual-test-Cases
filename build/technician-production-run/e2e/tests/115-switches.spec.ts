// 115-switches — read only: which on/off switches (organization features) the signed-in shop has, whether the report opens and whether the My Timesheets card shows.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as E from '../engine.js';
test('switches', async ({ s, page }) => { void s; page.on('response', async (r) => { if (/feature-flags/.test(r.url())) console.log('SWITCHES', r.status(), (await r.text().catch(() => '')).slice(0, 2500)); });
  await page.reload(); await page.waitForTimeout(5000); console.log('VERSION', await page.evaluate(() => (document.querySelector('meta[name=app-version]') as any)?.content));
  await E.openReports(page); console.log('NAV', JSON.stringify(await page.locator('[data-test-id^=report_nav_]').filter({ visible: true }).allInnerTexts())); await E.openTP(page).catch((e: any) => console.log('REPORT', String(e).slice(0, 200))); console.log('AT', page.url()); await page.screenshot({ path: '/tmp/claude-0/tp/sw-report.png' }); });
