// q06_switch.mjs — 7 Dec 2026, run 66: from the QA lead's QuickBooks sandbox session (US staging), open QuickBooks' own gear menu > Switch company, list the companies
// this sign-in reaches, and (PICK=<name part>) open the one Staging Heavy Duty - 9919 syncs to (STAGING Canada / CAN Staging). The session after the switch is saved
// back to /tmp/intuit/qb-sbx.json (chmod 600) for the test scripts. Read-only in QuickBooks.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const OUT = new URL('./qb/q06/', import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'us'); const p = q.page; const o = {};
try {
  await p.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); o.start = (await q.text()).slice(0, 120);
  const gear = p.locator('button[aria-label*="Settings" i], [data-id="settings"], button[aria-label*="gear" i]').first(); o.gear = await gear.count(); if (o.gear) { await gear.click(); await p.waitForTimeout(3000); }
  o.menu = (await q.text()).match(/YOUR COMPANY.{0,400}|Switch company.{0,100}/)?.[0]; o.pic1 = await q.shot('gear');
  const sw = p.getByText(/^Switch company$/i).first(); o.sw = await sw.count(); if (o.sw) { await sw.click(); await p.waitForTimeout(12000); }
  o.list = { url: p.url().slice(0, 140), text: (await q.text()).slice(0, 900) }; o.pic2 = await q.shot('switch-list'); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
  if (process.env.PICK) { const it = p.getByText(new RegExp(process.env.PICK, 'i')).first(); o.pickCount = await it.count(); if (o.pickCount) { await it.click(); await p.waitForTimeout(18000); }
    o.after = { url: p.url().slice(0, 140), text: (await q.text()).slice(0, 300) }; o.pic3 = await q.shot('after-pick');
    const st = await q.ctx.cookies(); const keep = {}; for (const c of st) if (/intuit\.com$/.test(c.domain) && !/^(_|AMCV|s_|utag|ttcsid|fs_uid|LPVID|nmstat|aam|ajs|analytics|Optanon|CONSENT|did|ivid|cpra|ccpa|websdk|zoom)/.test(c.name)) keep[c.name] = c.value;
    fs.writeFileSync('/tmp/intuit/qb-sbx.json', JSON.stringify({ company: process.env.PICK, cookies: keep })); fs.chmodSync('/tmp/intuit/qb-sbx.json', 0o600); o.saved = Object.keys(keep).length; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await q.close(); process.exit(0);
