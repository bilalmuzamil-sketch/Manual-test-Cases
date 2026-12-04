// p128_acct.mjs — 4 Dec 2026, run 66 re-check: the organization's feature flags now include "Accounting", yet Admin gets 403 on /api/accounting/settings.
// The role editor has an "Accounting access" switch (Accounting section). A custom role "ZZ CT Accounting" (Admin template + Accounting access and every
// Accounting View / Create & Edit / setting) is made and given to the Tech user; Tech then opens /accounting, Vendor Bill export and a customer's status.
// Tech is put back on Technician at the end (read back).
import { qaStart } from './qalib.mjs'; import { RL } from './rolelib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p128/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const rl = RL(s); const o = {};
const nm = 'ZZ CT Accounting';
try {
  const tg = { acc: [{ sw: 'Accounting access' }, true], set: [{ sw: 'Accounting settings' }, true] };
  for (const row of ['Sales', 'Purchases', 'Banking', 'Fixed assets', 'Setup']) { tg[row + 'V'] = [{ row, box: 'View' }, true]; tg[row + 'C'] = [{ row, box: 'Create & Edit' }, true]; }
  tg.repV = [{ row: 'Financial reports', box: 'View' }, true];
  o.create = await rl.createRole(nm, 'Admin', tg); o.toggles = await rl.readToggles({ acc: { sw: 'Accounting access' } }).catch((e) => String(e).slice(0, 80)); o.pic0 = await s.shot('role');
  o.assign = await rl.assignRole('tech@shopview.com', nm);
  process.env.QL = 'Tech'; const t = await qaStart(OUT + 'tech'); const tp = t.page; try {
    await tp.goto(`https://${t.HOST}/accounting`, { waitUntil: 'domcontentloaded' }); await tp.waitForTimeout(8000); o.acct = { url: tp.url().replace(/^https:\/\/[^/]+/, ''), text: (await tp.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400) }; o.pic1 = await t.shot('accounting');
    const st = await tp.evaluate(async (h) => { const r = await fetch(`https://${h}/api/accounting/settings`, { credentials: 'include', headers: { accept: 'application/json' } }); return { s: r.status, t: (await r.text()).slice(0, 300) }; }, t.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com')); o.acctApi = st;
    o.nav = (await tp.locator('header, nav').allInnerTexts()).join(' ').replace(/\s+/g, ' ').slice(0, 300);
  } finally { await t.close(); process.env.QL = 'Admin'; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
try { o.back = await rl.assignRole('tech@shopview.com', 'Technician'); } catch (e) { o.backErr = String(e).slice(0, 120); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
