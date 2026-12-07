// q07_stgcan.mjs — 7 Dec 2026, run 66: is the sandbox company in the QA lead's new session (shown as "CAN Staging") the one Staging Heavy Duty sends to?
// Proof = the S2- invoices Staging created (S2-43178 on 3 Dec, S2-43180 today) are in it. Read-only: Invoices list, its own search box; Settings company name.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const W = process.env.WHICH || 'stgcan'; const OUT = new URL(`./qb/q07-${W}/`, import.meta.url).pathname; const q = await qbStart(OUT, W); const p = q.page; const o = { which: W };
const H = 'https://sandbox.qbo.intuit.com';
try {
  await p.goto(H + '/app/settings?p=Company', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); const t = await q.text(); o.company = (t.match(/Company name.{0,160}/) || [t.slice(0, 300)])[0]; o.picCo = await q.shot('company');
  await p.goto(H + '/app/invoices', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); o.invList = (await q.text()).slice(0, 1500); o.picList = await q.shot('invoices');
  const inputs = await p.locator('input').evaluateAll((els) => els.map((e) => ({ ph: e.placeholder, al: e.getAttribute('aria-label'), type: e.type, vis: !!e.offsetParent })).filter((x) => x.vis));
  o.inputs = inputs;
  for (const no of ['S2-43178', 'S2-43180']) {
    const box = p.locator('input[placeholder*="earch" i]:not([aria-label="Search"])').first();
    if (await box.count()) { await box.fill(''); await box.fill(no); await p.keyboard.press('Enter'); await p.waitForTimeout(9000); o[no] = (await q.text()).replace(/^.*?Batch actions/i, '').slice(0, 900); o['pic' + no] = await q.shot('find-' + no); }
  }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await q.close(); process.exit(0);
