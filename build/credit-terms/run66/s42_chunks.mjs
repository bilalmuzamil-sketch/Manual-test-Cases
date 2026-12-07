// s42_chunks.mjs — list every JS file the AccountingHub Invoices page loads, save them for grep (bundle reading, Rule 97 "walk stalls => grep the chunks").
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s42/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const urls = new Set();
p.on('response', async (r) => { const u = r.url(); if (/\.js(\?|$)/.test(u) && /shopview/.test(u)) { urls.add(u); try { fs.writeFileSync(OUT + u.split('/').pop().split('?')[0], await r.body()); } catch {} } });
await p.goto(`https://${s.HOST}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000);
const err = await p.evaluate(() => { const o = {}; for (const k of Object.keys(localStorage)) o[k] = (localStorage.getItem(k) || '').slice(0, 80); return o; });
console.log(urls.size, JSON.stringify(Object.keys(err))); await s.close(); process.exit(0);
