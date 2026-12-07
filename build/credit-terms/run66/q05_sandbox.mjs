// q05_sandbox.mjs — 7 Dec 2026, run 66: the QuickBooks companies Staging syncs to live on the SANDBOX site (sandbox.qbo.intuit.com): Staging Heavy Duty - 9919 →
// "STAGING Canada", US Location → "STAGING US" (QA lead's screenshot of his assistant's browser, 7 Dec). Does the handed-over Intuit session (WHICH=can|us) open the
// sandbox? Read-only: home page company name, then Sales transactions filtered to Invoices.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const W = process.env.WHICH || 'us'; const OUT = new URL(`./qb/q05-${W}/`, import.meta.url).pathname; const q = await qbStart(OUT, W); const p = q.page; const o = { which: W };
try {
  for (const u of ['https://sandbox.qbo.intuit.com/app/homepage', 'https://sandbox.qbo.intuit.com/app/sales?jobId=sales-payments']) { await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(15000); o[u.split('/app/')[1]] = { url: p.url().slice(0, 140), text: (await q.text()).slice(0, 700) }; await q.shot(u.split('/app/')[1].replace(/\W+/g, '-')); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await q.close(); process.exit(0);
