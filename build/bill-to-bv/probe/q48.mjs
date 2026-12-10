// 10 Dec 2026 — sv12289: do the Accounting Hub tests' own records exist (customers "BT-S18-…", work orders BT-S18-…)? Customers search
// (clicked "Search", typed), read rows only.
import { start, A } from './lib.mjs';
const K = await start('q48', '/customers'); const { page } = K; const T = s => (s || '').replace(/\s+/g, ' ').trim();
for (const q of ['BT-S18', 'BT-S16', 'BT-S11-13', 'BT-S5-2']) { await page.goto(A + '/customers'); await page.waitForTimeout(3500); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800);
  await page.locator('main input:visible').first().fill(q); await page.waitForTimeout(4000); const rows = (await page.locator('main tbody tr:visible').allInnerTexts()).map(T).filter(x => x.includes(q));
  console.log('CUSTOMERS', q, rows.length, JSON.stringify(rows.map(r => r.slice(0, 40)).slice(0, 12))); }
await K.r.browser.close(); process.exit(0);
