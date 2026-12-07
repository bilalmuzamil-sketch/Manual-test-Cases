// q09_match.mjs — 7 Dec 2026, run 66: which sandbox company is each Staging location's QuickBooks? Staging's own integration lists the QuickBooks customer and
// vendor names it reads (qb/map/<loc>.json). Here, in the QA lead's Intuit session (WHICH=stgcan|us), read the company name and look the names up in QuickBooks'
// Customers / Vendors lists (their own search box). Read-only.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const W = process.env.WHICH || 'stgcan'; const NAMES = (process.env.NAMES || '').split('|').filter(Boolean); const OUT = new URL(`./qb/q09-${W}/`, import.meta.url).pathname; const q = await qbStart(OUT, W); const p = q.page; const o = { which: W };
const H = 'https://sandbox.qbo.intuit.com';
try {
  await p.goto(H + '/app/customers', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(16000); o.url = p.url().slice(0, 120);
  o.companyName = (await q.text()).slice(20, 60); o.custTop = (await q.text()).replace(/^.*?(CUSTOMER|NAME)/, '$1').slice(0, 500); o.pic = await q.shot('customers');
  o.inputs = await p.locator('input').evaluateAll((els) => els.filter((e) => e.offsetParent).map((e) => e.placeholder || e.getAttribute('aria-label')).filter(Boolean));
  for (const nm of NAMES) { const box = p.locator('input[aria-label="Search"]:not([placeholder^="Navigate"])').first(); if (!(await box.count())) { o.noBox = true; break; }
    await box.click({ force: true }).catch(() => {}); await box.fill(''); await box.type(nm.slice(0, 18), { delay: 40 }); await p.waitForTimeout(6000);
    const t = await q.text(); o['has:' + nm] = t.includes(nm); o['pic:' + nm] = await q.shot('find-' + nm.replace(/\W+/g, '-').slice(0, 20)); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await q.close(); process.exit(0);
