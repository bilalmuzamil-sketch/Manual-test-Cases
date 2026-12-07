// q03_qbread.mjs — 7 Dec 2026, run 66: QuickBooks read-only check with the QA lead's session (WHICH=can|us): company name on the home page, the Terms list, and the
// invoice list (Sales > Invoices / Sales transactions filtered to invoices) total — for 334093 step 2 against the 4 Dec capture (1,119 invoices, newest 20).
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const W = process.env.WHICH || 'can'; const OUT = new URL(`./qb/q03-${W}/`, import.meta.url).pathname; const q = await qbStart(OUT, W); const p = q.page; const o = { which: W };
try {
  await p.goto('https://qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); o.home = { url: p.url().slice(0, 120), text: (await q.text()).slice(0, 300) }; o.pic1 = await q.shot('home'); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
  if (/qbo\.intuit\.com\/app/.test(p.url())) {
    await p.goto('https://qbo.intuit.com/app/terms', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); o.terms = { url: p.url().slice(0, 100), text: (await q.text()).slice(0, 1500) }; o.pic2 = await q.shot('terms');
    await p.goto('https://qbo.intuit.com/app/invoices', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); o.invoices = { url: p.url().slice(0, 100), text: (await q.text()).slice(0, 1500) }; o.pic3 = await q.shot('invoices');
  }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await q.close(); process.exit(0);
