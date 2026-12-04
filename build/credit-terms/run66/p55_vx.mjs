// p55_vx.mjs — 4 Dec 2026: reactivate Net 60 (left inactive by a failed vendor step); read the New Vendor window's field labels and the vendor page route for a known vendor.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./p55/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const c = CT(s); const o = {};
await c.open('Inactive'); o.inactive = await c.names(); if (o.inactive.includes('Net 60')) o.re60 = await c.menu('Net 60', 'Reactivate');
await p.goto(`https://${s.HOST}/parts/vendors`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); o.btns = (await p.locator('main button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 8);
await p.getByRole('button', { name: /New Vendor/i }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last(); o.labels = await d.locator('.q-field').evaluateAll((es) => es.map((e) => [(e.querySelector('.q-field__label')?.innerText || '').trim(), (e.querySelector('.q-field__prefix')?.innerText || '').trim(), e.querySelector('input')?.getAttribute('aria-label')])); o.pic = await s.shot('new-vendor');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
