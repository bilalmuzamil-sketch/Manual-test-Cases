// Rule 124 (QA lead 9 Dec 2026: no ChatGPT): ShopView half of the "Nothing is re-sent to QuickBooks at release" before-capture on staging —
// app version, is Credit Terms on staging yet, QB Unexported tab counts and first 20 rows per tab. Read only.
import { start } from '../../bill-to-bv/staging-before/lib.mjs';
import fs from 'fs';
const OUT = 'b20'; const K = await start(OUT, '/reports'); const { page, T, dump, step, go, mclick, location, r } = K; const R = { at: new Date().toISOString() };
await step('version', async () => { await go('/workorders'); R.version = await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null); console.log('VERSION', R.version);
  await go('/administration/credit-terms'); await page.waitForTimeout(3000); R.creditTermsPage = T(await page.locator('main').innerText()).slice(0, 300); console.log('CT PAGE', page.url(), R.creditTermsPage);
  await go('/administration'); await page.waitForTimeout(2000); R.settingsMenu = T(await page.locator('body').innerText()).match(/FINANCE.{0,120}/)?.[0]; console.log('SETTINGS FINANCE', R.settingsMenu); });
await step('unexported', async () => { await go('/reports'); await mclick(page.locator('.nav-left-section').getByText('QB Unexported', { exact: true }).first()); await page.waitForTimeout(7000);
  const tabs = page.locator('main .q-tab'); R.tabs = (await tabs.allInnerTexts()).map(T); console.log('TABS', JSON.stringify(R.tabs)); R.rows = {};
  for (let i = 0; i < await tabs.count(); i++) { await tabs.nth(i).click(); await page.waitForTimeout(5000); const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(Boolean).slice(0, 20); R.rows[R.tabs[i]] = rows; await dump('tab-' + i, true); console.log(R.tabs[i], rows.length, rows[0]); } });
fs.writeFileSync('records-b20-qb-before.json', JSON.stringify(R, null, 1)); console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
