// q23_open.mjs — 7 Dec 2026: open sandbox "STAGING Canada" (company 9341456794918254, learned in q22) with the developer portal's link form, then save the session
// (all cookies, /tmp only, chmod 600) as /tmp/intuit/qb-stgcanada.json for qblib (WHICH=stgcanada). Read-only in QuickBooks.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const ID = process.env.CID || '9341456794918254'; const OUT = new URL('./qb/q23/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcan'); const p = q.page; const o = {};
try { await p.goto(`https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=${ID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(25000);
  o.url = p.url().slice(0, 140); o.text = (await q.text()).slice(0, 500); o.pic = await q.shot('opened');
  await p.goto('https://sandbox.qbo.intuit.com/app/invoices', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(16000); o.inv = (await q.text()).replace(/^.*?Invoices/, 'Invoices').slice(0, 900); o.pic2 = await q.shot('invoices');
  const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; o.cur = dict['qbo.currentcompanyid'];
  fs.writeFileSync('/tmp/intuit/qb-stgcanada.json', JSON.stringify({ company: 'STAGING Canada', companyId: ID, cookies: dict })); fs.chmodSync('/tmp/intuit/qb-stgcanada.json', 0o600);
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await q.close(); process.exit(0);
