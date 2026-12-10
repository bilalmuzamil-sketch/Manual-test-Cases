// 10 Dec 2026 — READ ONLY: which test customers already exist on qb1 for the six unseen screens (search the Customers list).
import { start } from './lib.mjs';
const { r, page, dump, step, go } = await start('q22', '/customers');
const names = ['Test-SV-12289', 'BT-S11-7', 'BT-S7-15', 'BT-S7-33', 'BT-S12-10', 'BT-S15-2', 'BT-S3-21', 'BT-D-31', 'BT-S11', 'BT-S7', 'BT-'];
for (const n of names) await step(n, async () => { await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); const s = page.locator('main input:visible').first(); await s.fill(n); await page.waitForTimeout(3500);
  const rows = (await page.locator('main tbody tr').allInnerTexts()).map(t => t.replace(/\s+/g, ' ').trim()).filter(Boolean);
  const pag = (await page.locator('main').innerText()).match(/\d+-\d+ of \d+|Page \d+ of \d+/); console.log('SEARCH', n, pag ? pag[0] : '', rows.length, JSON.stringify(rows.slice(0, 25).map(x => x.slice(0, 70)))); });
await r.browser?.close?.(); process.exit(0);
