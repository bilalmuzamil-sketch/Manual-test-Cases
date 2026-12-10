// p81_flags.mjs — 10 Dec 2026: can the QA lead's QA-site Admin switch an ORGANIZATION feature (Public API "openapi") on qb1? Read-only by default.
// Source (ShopView/shopview, build eb29626): POST /api/organization/feature-flags needs StaffAdminVoter STAFF_ADMIN_VIA_ADMIN_PORTAL_TOKEN =
// default Admin role + @shopview.com email + a Bearer from POST /api/token whose claim canAccessAdminPortal is true. MODE=read: who am I, mint the
// token (never printed), GET the flag list. MODE=enable FLAG=openapi: POST the current enabled list + that flag. Output p81/out-<MODE>.json (no secrets).
import { session, API } from './btapi.mjs'; import fs from 'fs';
const MODE = process.env.MODE || 'read'; const FLAG = process.env.FLAG || 'openapi'; const o = { mode: MODE }; fs.mkdirSync('p81', { recursive: true });
const a = await session(); const me = await a.call('/api/auth/me/fe-permissions'); const u = me.j?.data || me.j || {};
o.me = { email: (u.email || u.username || u.user?.email || '').replace(/^(.).*@/, '$1…@'), role: u.role?.name || u.role_name || u.user?.role?.name, keys: Object.keys(u).slice(0, 25) };
const t = await a.call('/api/token', {}); const tok = t.j?.data?.accessToken || t.j?.token; o.token = { status: t.status, have: !!tok, keys: Object.keys(t.j || {}), dataKeys: Object.keys(t.j?.data || {}) };
if (tok) { const claims = JSON.parse(Buffer.from(tok.split('.')[1], 'base64url').toString()); o.claims = { canAccessAdminPortal: claims.canAccessAdminPortal, keys: Object.keys(claims) }; o.org = claims.organizationId; }
const H = tok ? { Authorization: 'Bearer ' + tok } : {};
const bf = async (path, body, method = 'GET') => { const r = await fetch(`https://${API}${path}`, { method, headers: { ...H, Cookie: a.cookie, Accept: 'application/json', 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined }); let j; try { j = await r.json(); } catch { j = null; } return { status: r.status, j }; };
const L = await bf('/api/organization/feature-flags'); o.list = { status: L.status, sample: JSON.stringify(L.j).slice(0, 1500) };
const G = await bf('/api/feature-flags'); const all = G.j?.data?.featureFlags || G.j?.data?.features || G.j?.data || []; o.catalogue = { status: G.status, names: Array.isArray(all) ? all.map((f) => f.name) : JSON.stringify(G.j).slice(0, 300) };
const cur = (L.j?.data?.features || []).map((f) => f.featureFlagId); o.current = (L.j?.data?.features || []).map((f) => f.name);
const target = Array.isArray(all) && all.find((f) => String(f.name).toLowerCase() === FLAG.toLowerCase()); o.target = target && { id: target.id, name: target.name, alreadyOn: cur.includes(target.id) };
if (MODE === 'enable' && target && !cur.includes(target.id)) {
  const r = await bf('/api/organization/feature-flags', { organizationId: o.org, featureFlagIds: [...cur, target.id] }, 'POST'); o.post = { status: r.status, body: JSON.stringify(r.j).slice(0, 400) };
  const L2 = await bf('/api/organization/feature-flags'); o.after = (L2.j?.data?.features || []).map((f) => f.name);
}
fs.writeFileSync(`p81/out-${MODE}.json`, JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2500));
