// b02_qb_link.mjs — 9 Dec 2026, Bill To prep: which QuickBooks company each qb1 location is connected to (GET /api/bookkeeping/integration per x-location-id) — read-only.
import { qaStart } from '../credit-terms/run66/qalib.mjs'; import fs from 'fs';
process.env.QAFILE = process.env.QAFILE || '/tmp/qa-cookies/qb1-full.json';
const OUT = new URL('./b02/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = { at: new Date().toISOString() };
const A = 'https://sv12289api.qa.shopview.com';
for (const [name, id] of [['South Dallas Service Center', 'b3c8c820-f815-4cf1-8938-10956c5ee71a'], ['Fort Worth Fleet Center', 'f8a8b802-7780-4b16-bf10-343caeb616b2']]) {
  o[name] = await p.evaluate(async ([u, loc]) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json', 'x-location-id': loc } }); let j = null; try { j = await r.json(); } catch {} const d = j?.data || {}; return { st: r.status, keys: Object.keys(d).slice(0, 30), realm: d.realmId || d.realm_id || d.companyId || d.company_id || null, name: d.companyName || d.company_name || d.name || null, connected: d.connected ?? d.isConnected ?? d.status ?? null, hasAuthUrl: !!d.authUrl }; }, [A + '/api/bookkeeping/integration', id]); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
