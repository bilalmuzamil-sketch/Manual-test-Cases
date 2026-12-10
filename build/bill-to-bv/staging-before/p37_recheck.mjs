// 10 Dec 2026 — READ ONLY re-check of every staging record the release-day Bill To tests rely on (QA lead: "we have only one shot").
// Captures the page text + a screenshot of each record; the comparison with the 9 Dec values is done by recheck_compare.py.
import { start } from './lib.mjs';
import { recs, exportInvoices } from './common.mjs';
import fs from 'fs';
const OUT = 'p37'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const { REC } = recs();
const R2 = fs.existsSync('records-round2.json') ? JSON.parse(fs.readFileSync('records-round2.json')) : {}; Object.assign(REC, R2);
const OUTR = {}; const save = () => fs.writeFileSync('records-p37.json', JSON.stringify(OUTR, null, 1));
console.log('LOCATION', await K.ensureLoc());
const grab = async (key, url, tab) => step(key, async () => { await page.goto(url); await page.waitForTimeout(5000);
  if (tab) { const tb = page.locator('main .q-tab', { hasText: new RegExp('^\\s*' + tab) }).first(); if (await tb.count()) { await tb.click(); await page.waitForTimeout(4500); } }
  const t = T(await page.locator('main').last().innerText()); const side = T(await page.locator('body').innerText());
  OUTR[key] = { url: page.url(), main: t.slice(0, 6000), body: side.slice(0, 6000) }; save(); console.log('GRAB', key, t.length); await dump(key, true); });
// work orders / part sale / purchase order: Finance tab for work orders
const wo = ['rel5bOldWO', 'rel5bNewWO', 'r2Rel13WO', 'r2S910WO', 'r2Reg13WO'];
for (const k of wo) await grab(k + '-finance', REC[k].url.replace(/\/(lines|parts).*$/, '/finance'));
await grab('rel1PartSale', REC.rel1PartSale.url); await grab('r2Reg13PO', REC.r2Reg13PO.url);
// customers: the customer page (card), then contacts where the test depends on them
const cust = ['rel1Customer', 'rel2Customer', 'rel3Customer', 'rel7Customer', 'rel8Customer', 'rel9Customer', 'rel10Customer', 'rel11Customer', 'rel12Original', 'rel12New', 'rel5Old', 'rel5New', 's19Customer', 's19xCustomer', 'r2Rel13Customer', 'r2S910Customer', 'r2Reg13Customer'];
for (const k of cust) await grab(k + '-card', REC[k].url);
for (const k of ['r2Rel13Customer', 'r2S910Customer', 'r2Reg13Customer']) await grab(k + '-contacts', REC[k].url.replace(/\/work-orders.*$/, '/contacts'));
await grab('r2Reg13Vendor-contacts', REC.r2Reg13Vendor.url);
await grab('rel5bAssetTab', REC.rel5bAssetTab.url); await grab('r2Reg13Asset', REC.r2Reg13Asset.url);
await grab('designSetting', REC.designSetting.url);
// the invoice export for 03/03/2022, compared with the before file
await step('export', async () => { const o = await exportInvoices(K, '03/03/2022', '03/03/2022', 'p37/recheck-03-03-2022.csv'); OUTR.export = o; save(); console.log('EXPORT', JSON.stringify(o).slice(0, 300)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
