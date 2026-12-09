// b04_qb_switch.mjs — 9 Dec 2026, Bill To prep: open QuickBooks company CID (default 9341453626401695 "CAN Staging", the QA sites' company, L0746) through the
// developer-portal deeplink with the QA lead's session; if it opens, save the session as /tmp/intuit/qb-billto-can.json and check qb1 Fort Worth's QuickBooks customer names there.
import { qbStart } from '../credit-terms/run66/qblib.mjs'; import fs from 'fs';
const CID = process.env.CID || '9341453626401695'; const OUT = new URL('./b04/', import.meta.url).pathname; process.env.ALLOWSIGNIN = '1';
const q = await qbStart(OUT, 'billto'); const p = q.page; const o = { at: new Date().toISOString(), CID };
const names = ['A & J Truck & Trailer Repair', 'Abercrombie International Group', 'Aberdeen Diesel Services LLC', 'Adwin Ko', 'Alex Blakey', 'Andre Prefontaine', 'Anilkumar Pillai', 'Benjamin Yeung'];
try { await p.goto(`https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=${CID}`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(18000);
  o.url = p.url().replace(/[?#].*/, ''); const t = await q.text(); o.company = (t.match(/Skip to Main Content (.{0,40}?) (B|C) Create/) || [])[1] || t.slice(0, 160); o.onCompany = /sandbox\.qbo\.intuit\.com\/app/.test(p.url()); o.pic = await q.shot('after-deeplink');
  if (o.onCompany) { const ck = await p.context().cookies(); const dict = {}; for (const c of ck) if (/intuit\.com$/.test(c.domain)) dict[c.name] = c.value; o.cur = dict['qbo.currentcompanyid'];
    fs.writeFileSync('/tmp/intuit/qb-billto-can.json', JSON.stringify({ company: o.company, companyId: CID, cookies: dict })); fs.chmodSync('/tmp/intuit/qb-billto-can.json', 0o600);
    await p.goto('https://sandbox.qbo.intuit.com/app/customers', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000);
    const sb = p.locator('input[placeholder="Search"], input[aria-label*="Search" i]').filter({ visible: true }).first(); o.found = [];
    for (const n of names.slice(0, 4)) { try { await sb.fill(''); await sb.type(n, { delay: 20 }); await p.waitForTimeout(3500); o.found.push([n, (await q.text()).includes(n)]); } catch (e) { o.found.push([n, 'search err']); } }
    o.pic2 = await q.shot('customers-search'); }
} catch (e) { o.ERR = String(e).slice(0, 200); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await q.close(); process.exit(0);
