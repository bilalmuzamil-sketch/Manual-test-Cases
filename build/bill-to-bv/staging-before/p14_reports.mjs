// BT-S19-2 export customer with two back-dated invoices + the "before" Customer Invoice CSV; A/R Aging Summary (BT-REL-2); Sales By Customer today (BT-REL-10).
import { start } from './lib.mjs';
import { P, recs, kit, woFlow, exportInvoices } from './common.mjs';
import fs from 'fs';
const OUT = 'p14'; const K = await start(OUT, '/reports'); const { page, T, dump, step, dlg, mclick, fld, pick, location, r, go } = K; const { REC, save } = recs(); const { customer, ensureAsset } = kit(K, REC, save); const W = woFlow(K);
console.log('LOCATION', await K.ensureLoc()); fs.mkdirSync('csv', { recursive: true });
const DAY = process.env.DAY || '03/03/2022';
await step('emptycheck', async () => { if (REC.exportDay) return; const o = await exportInvoices(K, DAY, DAY, null); console.log('EMPTY CHECK', JSON.stringify(o)); if (o.responseRows !== 0) throw new Error('day ' + DAY + ' is not empty: ' + JSON.stringify(o)); REC.exportDay = { day: DAY, emptyBefore: true }; save(); });
for (const [key, amt] of [['s19x1', '60'], ['s19x2', '90']]) await step(key, async () => { if (REC[key]?.invoiced === true) return; await customer('s19xCustomer', P + 'BT-S19-2 Export Customer', '4035550192'); await ensureAsset(REC.s19xCustomer.url); await K.ensureLoc();
  if (!REC[key]?.url) { REC[key] = { url: await W.newWO(REC.s19xCustomer.url, P + 'BT-S19-2 ' + key + ' line', amt) }; save(); }
  await page.goto(REC[key].url); await page.waitForTimeout(4000); if (!/Closed |Create Invoice/.test(T(await page.locator('main').innerText()))) await W.complete();
  const t = await W.invoice(REC[key].url, DAY); Object.assign(REC[key], W.readInv(t), { invoiced: true }, { total: (t.match(/Total \$?([\d,.]+)/) || [])[1] }); save(); console.log('INV', key, JSON.stringify(REC[key])); await dump(key + '-finance', true); });
await step('export', async () => { const o = await exportInvoices(K, DAY, DAY, 'csv/BT-S19-2-before-' + DAY.replace(/\//g, '-') + '.csv'); console.log('EXPORT', JSON.stringify(o)); REC.exportBefore = o; save(); await dump('export-done'); });
await step('aging', async () => { await go('/reports'); await mclick(page.locator('.nav-left-section').getByText('A/R Aging Summary').first()); await page.waitForTimeout(6000); const s = page.locator('main input:visible').first(); if (await s.count()) { await s.fill('BT-REL-2'); await page.waitForTimeout(4000); }
  const t = T(await page.locator('main').innerText()); const m = t.match(/Test-SV-12289 BT-REL-2 Fleet[^A-Za-z]*/); REC.rel2Aging = { row: m && m[0], head: t.slice(0, 600) }; save(); console.log('AGING', JSON.stringify(REC.rel2Aging)); await dump('ar-aging-summary', true); });
await step('sales', async () => { await go('/reports'); await mclick(page.locator('.nav-left-section').getByText('Sales By Customer').first()); await page.waitForTimeout(6000); const t0 = T(await page.locator('main').innerText()); console.log('SBC HEAD', t0.slice(0, 500));
  const s = page.locator('main input:visible').first(); if (await s.count()) { await s.fill('Test-SV-12289'); await page.waitForTimeout(4000); } const t = T(await page.locator('main').innerText()); REC.salesByCustomer = { text: t.slice(0, 2500) }; save(); console.log('SBC', t.slice(0, 1500)); await dump('sales-by-customer', true); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
