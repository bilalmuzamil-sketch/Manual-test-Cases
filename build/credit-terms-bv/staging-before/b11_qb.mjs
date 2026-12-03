// Read only: staging QuickBooks settings page and the QB Unexported report (the ShopView side of the release-day QuickBooks test).
import { start } from './lib.mjs';
const OUT = 'b11'; const K = await start(OUT, '/administration/QuickBooks'); const { r, page, T, dump, step, go } = K;
await step('qbpage', async () => { await go('/administration/QuickBooks'); await page.waitForTimeout(3000); const t = await dump('quickbooks-settings', true); console.log('QB PAGE', JSON.stringify(T(t).slice(0, 500))); });
await step('unexported', async () => { await go('/reports/unexported-items'); await page.waitForTimeout(5000); const tabs = (await page.locator('main .q-tab').allInnerTexts()).map(T); console.log('TABS', JSON.stringify(tabs));
  for (let i = 0; i < tabs.length; i++) { await page.locator('main .q-tab').nth(i).click(); await page.waitForTimeout(3500); const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(Boolean); console.log('TAB', tabs[i], 'rows on page', rows.length, JSON.stringify(rows.slice(0, 3)).slice(0, 400)); await dump('qb-unexported-' + i, true); } });
await r.browser?.close?.(); process.exit(0);
