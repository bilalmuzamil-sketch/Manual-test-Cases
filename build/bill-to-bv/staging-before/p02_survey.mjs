// Read-only: report menu, export dialog (empty-range check), stocked inventory parts, invoice-design setting.
import { start, A } from './lib.mjs';
import fs from 'fs';
const OUT = 'p02'; const K = await start(OUT, '/reports'); const { r, page, T, dump, step, go, dlg, mclick, fld, pick, location } = K;
const api = async p => { const x = await r.ctx.request.get('https://api.staging.shopview.com' + p); return [x.status(), await x.text()]; };
console.log('LOCATION', await location());
await step('parts', async () => { const [s, t] = await api('/api/inventory/parts?limit=40&page=1'); console.log('PARTS', s); const j = JSON.parse(t); const c = j?.data?.collection || [];
  for (const p of c.slice(0, 40)) console.log('P', JSON.stringify({ pn: p.part_number, d: (p.description || '').slice(0, 30), q: p.quantity ?? p.total_quantity, bins: (p.binLocations || []).map(b => [b.binLocationName || b.name, b.quantity]).slice(0, 2), sell: p.sell_price, cost: p.cost, cat: p.category_name || p.category })); if (c[0]) console.log('KEYS', Object.keys(c[0]).join(',')); });
await step('menu', async () => { await go('/reports'); const t = T(await page.locator('.nav-left-section').first().innerText()); console.log('MENU', t); });
await step('export', async () => { await mclick(page.locator('.nav-left-section').getByText('Export Reports').first()); await page.waitForTimeout(2000); console.log('EXPORT LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents()));
  await mclick(fld(dlg(), /Report Name/)); await page.waitForTimeout(800); console.log('OPTS', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T))); await pick('Customer Invoice');
  await mclick(fld(dlg(), /Date range/)); await page.waitForTimeout(800); await pick('Custom'); await page.waitForTimeout(800); console.log('EXPORT LABELS2', JSON.stringify(await dlg().locator('.q-field__label').allTextContents())); await dump('export-filled'); await page.keyboard.press('Escape'); });
await step('design', async () => { await go('/administration'); await page.waitForTimeout(1500); const t = T(await page.locator('body').innerText()); console.log('ADMIN', t.slice(0, 1200)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
