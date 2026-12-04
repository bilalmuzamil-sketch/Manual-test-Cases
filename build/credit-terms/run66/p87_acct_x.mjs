// p87_acct_x.mjs — 4 Dec 2026, run 66: is the Accounting module (its invoice form has the only "Invoice date" edit found in the app's code: input_invoice_date_accounting_invoice) reachable here? Read-only: /accounting and /explore-accounting.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p87/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); });
for (const r of ['accounting', 'explore-accounting']) { await p.goto(`https://${s.HOST}/${r}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o[r] = { url: p.url(), text: (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 900), buttons: await p.locator('button').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 15)) }; o[r].pic = await s.shot(r); }
o.bookkeeping = await p.evaluate(() => localStorage.getItem('bookkeeping_enabled'));
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2500)); await s.close(); process.exit(0);
