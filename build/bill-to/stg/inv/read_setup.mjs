// read_setup.mjs — 16 Dec 2026 Staging, read-only: staff marked Sales Rep, every location's QuickBooks link (GET /api/bookkeeping/integration per
// x-location-id, as Settings → QuickBooks does), the organization's "openapi" feature, and whether the 7 Dec Public API key still answers. No secrets printed.
import { session, API } from '../stgapi.mjs'; import fs from 'fs';
const LE = 'f8a8b802-7780-4b16-bf10-343caeb616b2';
const a = await session('admin', LE); const o = {};
const st = []; for (let p = 1; p <= 20; p++) { const r = await a.call(`/api/staff?limit=200&page=${p}`); const d = r.j?.data; const L = d?.collection || d || []; if (p === 1) o.staffStatus = r.status; st.push(...L); if (L.length < 200) break; }
o.staff = { total: st.length, active: st.filter((x) => x.is_active !== false).length, reps: st.filter((x) => x.is_sales_rep).map((x) => [x.first_name, x.last_name, x.is_active, x.id]), keys: Object.keys(st[0] || {}).join(',') };
o.staffCandidates = st.filter((x) => x.is_active !== false && /admin|shopview/i.test((x.email || '') + (x.first_name || ''))).slice(0, 8).map((x) => [x.id, x.first_name, x.last_name, String(x.email || '').replace(/^(.).*@/, '$1…@'), x.role?.name || x.role_name]);
const w = await a.call('/api/staff/my-workplaces'); const wl = Array.isArray(w.j?.data) ? w.j.data : (w.j?.data?.workplaces || w.j?.data?.collection || []);
o.locs = []; for (const x of wl) { const b = await session('admin', x.id).then((s) => s.call('/api/bookkeeping/integration')); o.locs.push({ name: x.name, id: x.id, qbStatus: b.status, qb: JSON.stringify(b.j?.data ?? b.j).slice(0, 220) }); }
const ff = await a.call('/api/organization/features').catch(() => null); o.orgFeatures = ff && { status: ff.status, s: JSON.stringify(ff.j).slice(0, 300) };
const fe = await a.call('/api/auth/me/fe-permissions'); const fd = fe.j?.data || fe.j || {}; o.feKeys = Object.keys(fd).slice(0, 30);
const fl = JSON.stringify(fd); o.openapiMentioned = /openapi/i.test(fl);
if (fs.existsSync('/tmp/stg-openapi/key')) { const k = fs.readFileSync('/tmp/stg-openapi/key', 'utf8').trim(); const r = await fetch(`https://${API}/api/v1/customers?per_page=1`, { headers: { Authorization: 'Bearer ' + k, Accept: 'application/json' } }); o.oldKey = { status: r.status, body: (await r.text()).slice(0, 200).replace(/svk_[A-Za-z0-9_]+/g, 'svk_…') }; }
console.log(JSON.stringify(o, null, 1)); process.exit(0);
