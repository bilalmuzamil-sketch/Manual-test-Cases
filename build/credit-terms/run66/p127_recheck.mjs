// p127_recheck.mjs — 4 Dec 2026, run 66: re-check of the 43 Staging moves (QA lead: "recheck if they can now be tested on QA").
// QuickBooks now shows as connected (p126, ~16:45 UTC; at ~15:20 it read "Connect to QuickBooks"). This reads: the full feature-flag list, the QuickBooks
// integration (company, connection), whether a NEW customer + invoice now syncs (no "needs to be reconnected" on QB Unexported), whether the app can read
// QuickBooks' terms, the portal configuration page, and the Accounting module state.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import { INV } from './invlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p127/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s), iv = INV(s); const o = {}; const T = String(Date.now() % 10000).padStart(4, '0');
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); }); await p.waitForTimeout(3000);
const g = async (path) => { const r = await m.call(path, null, 'GET'); return { s: r.status, j: r.j }; };
try {
  const me = await g('/api/auth/me'); const org = me.j?.data?.organization_id || me.j?.data?.details?.organization_id || me.j?.data?.user?.organization_id; o.org = !!org;
  const f = await g('/api/organization/feature-flags' + (org ? '?organization_id=' + org : '')); o.flags = (f.j?.data?.features || []).map((x) => x.name);
  const integ = await g('/api/bookkeeping/integration'); o.integration = JSON.stringify(integ.j).replace(/"(access|refresh)_?token"\s*:\s*"[^"]*"/gi, '"$1":"<hidden>"').slice(0, 800);
  const os = await g('/api/bookkeeping/integration/options-sync'); o.optionsSync = { s: os.s, keys: os.j?.data ? Object.keys(os.j.data).slice(0, 30) : JSON.stringify(os.j).slice(0, 300) };
  o.acct = (await g('/api/accounting/settings')).s;
  // does a brand-new invoice sync now?
  const w = await iv.readyWO(`ZZ QBcheck ${T}`, 'Net 30', 0); o.wo = w.number; o.inv = (await m.call('/api/invoices/create', { work_order_id: w.woId })).status; o.invAt = new Date().toISOString();
  await p.waitForTimeout(120000);
  const ue = await g('/api/bookkeeping/unexported-items?pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=50&filters%5B0%5D%5Bfield%5D=groupName&filters%5B0%5D%5Bvalue%5D=customer'); const col = ue.j?.data?.collection || [];
  o.unexportedNewest = col.slice(0, 6).map((x) => [x.date, x.typeLabel, x.number, x.customer, (x.errorMessage || '').slice(0, 90)]); o.mine = col.filter((x) => (x.customer || '').includes(`ZZ QBcheck ${T}`)).map((x) => [x.typeLabel, x.number, (x.errorMessage || '').slice(0, 120)]);
  await p.goto(`https://${s.HOST}/reports/unexported-items`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.pic1 = await s.shot('qb-unexported-after');
  await p.goto(`https://${s.HOST}/administration/quickbooks`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.qbText = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 400); o.pic2 = await s.shot('qb-settings');
  await p.goto(`https://${s.HOST}/settings/portal-configuration`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); o.portal = { url: p.url().replace(/^https:\/\/[^/]+/, ''), text: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400) }; o.pic3 = await s.shot('portal-config');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4500)); await s.close(); process.exit(0);
