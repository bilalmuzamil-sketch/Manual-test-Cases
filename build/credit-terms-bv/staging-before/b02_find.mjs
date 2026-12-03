// Read only: search staging customers and vendors for the CT-R121 records.
import { start } from './lib.mjs';
const OUT = 'b02'; const { r, page, T, dump, step, go } = await start(OUT);
for (const [p, q] of [['/customers', 'CT-R121'], ['/parts/vendors', 'CT-R121']]) await step(p, async () => { await go(p); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500);
  await page.locator('main input:visible').first().fill(q); await page.waitForTimeout(3500); const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T); console.log('FOUND', p, rows.length, JSON.stringify(rows.slice(0, 6))); });
await r.browser?.close?.(); process.exit(0);
