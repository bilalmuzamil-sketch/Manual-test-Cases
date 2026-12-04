// p126_flags.mjs — 4 Dec 2026, run 66 re-check of the Staging moves: is anything switched on now? Reads the organization's feature flags, the bookkeeping flag,
// the Accounting settings, Settings > QuickBooks, Settings > IBS, the customer portal settings, and tries (read-only first) whether the flags can be changed.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p126/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {};
await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000);
o.bookkeeping = await p.evaluate(() => localStorage.getItem('bookkeeping_enabled')); const u = await p.evaluate(() => { try { return JSON.parse(localStorage.getItem('user')); } catch { return null; } });
const orgId = u?.data?.details?.organization_id || u?.data?.organization_id || u?.details?.organization_id; o.orgId = !!orgId;
const g = async (path) => { const r = await m.call(path, null, 'GET'); return { s: r.status, j: JSON.stringify(r.j).slice(0, 700) }; };
o.flags = await g('/api/organization/feature-flags?organization_id=' + orgId); o.acctSettings = await g('/api/accounting/settings'); o.subs = await g('/api/accounting/subscriptions');
o.flagsPut = (await m.call('/api/organization/feature-flags', { organization_id: orgId }, 'PUT')).status; o.flagsPost = (await m.call('/api/organization/feature-flags', { organization_id: orgId }, 'POST')).status;
for (const [k, path] of [['qb', '/administration/quickbooks'], ['ibs', '/administration/ibs'], ['explore', '/explore-accounting'], ['acct', '/accounting'], ['portal', '/administration/customer-portal']]) { await p.goto(`https://${s.HOST}${path}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); o[k] = { url: p.url().replace(/^https:\/\/[^/]+/, ''), text: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 250) }; o['pic_' + k] = await s.shot(k); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
