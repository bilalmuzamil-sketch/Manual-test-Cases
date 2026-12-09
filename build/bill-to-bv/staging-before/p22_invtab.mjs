// Read only: the Invoices tab of BT-REL-2 Fleet (total and balance of its invoice) and of BT-REL-12 Original.
import { start } from './lib.mjs';
import { recs } from './common.mjs';
import fs from 'fs';
const OUT = 'p22'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const { REC } = recs(); const OUTR = {};
console.log('LOCATION', await K.ensureLoc());
for (const k of ['rel2Customer', 'rel12Original', 'rel10Customer']) await step(k, async () => { await page.goto(REC[k].url); await page.waitForTimeout(4000); await page.locator('main .q-tab', { hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(5000);
  const hdr = (await page.locator('main thead th').allInnerTexts()).map(T); const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(Boolean); OUTR[k] = { headers: hdr, rows }; console.log('INVTAB', k, JSON.stringify(OUTR[k])); await dump(k + '-invoices-tab', true); });
fs.writeFileSync('records-p22.json', JSON.stringify(OUTR, null, 1));
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
