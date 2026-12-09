// b01_qb_ready.mjs — 9 Dec 2026, Bill To: does the QA lead's QuickBooks session (/tmp/intuit/qb-billto.json, company 9341457694439760) open the company? Read-only.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const OUT = new URL('./b01/', import.meta.url).pathname; const q = await qbStart(OUT, 'billto'); const p = q.page; const o = { at: new Date().toISOString() };
try { await p.goto(process.env.DEEP ? 'https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=9341457694439760' : 'https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000);
  o.url = p.url().replace(/[?#].*/, ''); o.text = (await q.text()).slice(0, 200); o.onCompany = /sandbox\.qbo\.intuit\.com\/app/.test(p.url()); o.pic = await q.shot('home');
  if (o.onCompany) { await p.goto('https://sandbox.qbo.intuit.com/app/customers', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); o.customers = (await q.text()).slice(0, 300); o.pic2 = await q.shot('customers'); }
} catch (e) { o.ERR = String(e).slice(0, 200); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 1200)); await q.close(); process.exit(0);
