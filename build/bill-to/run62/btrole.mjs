// btrole.mjs — 9 Dec 2026, Bill To run 62: test a screen AS a user with a restricted role on qb1.
// ensureRole(name, offList): custom role from the Admin template with the listed permissions turned OFF (rolelib.mjs, through the screen), read back.
// ensureStaff(email, roleName): staff member at Fort Worth with that role (/api/iam/create, the Staff page's call).
// asUser(email, fn): POST /api/switch-user on the admin browser session, open a NEW context carrying the switched user + fe-permissions, run fn(page),
// ALWAYS /api/exit-switch-user afterwards (the admin session is the QA lead's cookie session).
import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import { RL, T } from '../../credit-terms/run66/rolelib.mjs';
process.env.QAFILE = '/tmp/qa-cookies/qb1-full.json'; process.env.DPR = process.env.DPR || '2';
export const ORG = 'd55bc308-e61a-438d-b5f1-c7a73c89d49f', FW = 'f8a8b802-7780-4b16-bf10-343caeb616b2', API = 'https://sv12289api.qa.shopview.com';
export const P = { woCE: { row: 'Manage work orders the core', box: 'Create & Edit' }, psCE: { row: 'Manage part sales, returns', box: 'Create & Edit' }, custCE: { row: 'Access and maintain customer records', box: 'Create & Edit' }, apar: T.apar, sfd: { sw: 'See Financial Data' }, invView: { row: 'Generate invoices and record payments', box: 'View' }, custView: { row: 'Access and maintain customer records', box: 'View' } };
export async function roleSession() {
  const s = await qaStart('/tmp/claude-0/btrole/'); const p = s.page; const coll = (d) => Array.isArray(d) ? d : d?.collection ?? [];
  s.call = (path, body, method) => p.evaluate(async ([u, b, m, loc]) => { const r = await fetch(u, { method: m || (b ? 'POST' : 'GET'), credentials: 'include', headers: { 'content-type': 'application/json', accept: 'application/json', 'x-location-id': loc }, body: b ? JSON.stringify(b) : undefined }); let j = null; try { j = await r.json(); } catch {} return { status: r.status, j }; }, [API + path, body, method, FW]);
  const r = RL(s);
  const ensureRole = async (name, off) => { const tg = Object.fromEntries(off.map((k) => [k, [P[k], false]])); /* turning a switch off can ask to confirm ("Disable View and Manage AP/AR Data?") — answer Disable whenever that box shows */ const conf = setInterval(() => { p.locator('.q-dialog:visible button').filter({ hasText: /^\s*(Disable|Create Anyway|Save Anyway|Edit Anyway)\s*$/ }).last().click({ timeout: 500 }).catch(() => {}); }, 700); let res; try { res = await r.createRole(name, 'Admin', tg); } finally { clearInterval(conf); } await r.editRole(name); res.readBack = await r.readToggles(Object.fromEntries(off.map((k) => [k, P[k]]))); return res; };
  const roleId = async (name) => coll((await s.call(`/api/organizations/${ORG}/roles?pagination[rowsPerPage]=200`)).j?.data).find((x) => (x.name ?? x.label) === name)?.id;
  const ensureStaff = async (email, last, roleName) => { const rid = await roleId(roleName); const deps = coll((await s.call('/api/departments')).j?.data); const svc = deps.find((d) => (d.name ?? d.label) === 'Service') ?? deps[0];
    const find = async () => coll((await s.call('/api/staff?limit=200&search=' + encodeURIComponent(email))).j?.data).find((x) => String(x.email).toLowerCase() === email);
    let row = await find(); let cr = null; if (!row) { cr = await s.call('/api/iam/create', { email, first_name: 'ZZAUTOTEST BT', last_name: last, role_id: rid, departments: [svc?.id].filter(Boolean), workPlaceId: FW, workplace_id: FW }); row = await find(); }
    if (row) await s.call('/api/staff/enrollment/create', { staffId: row.staff_id, workplaceId: FW, departmentId: svc?.id });
    if (row && row.role_id && row.role_id !== rid) await r.assignRole(email, roleName).catch(() => {}); row = await find(); return { row, rid, create: cr && [cr.status, JSON.stringify(cr.j).slice(0, 160)] }; };
  const asUser = async (row, fn, opt = {}) => { let sw = await s.call('/api/switch-user', { user_id: row.id }); if (sw.status >= 300) { await s.call('/api/exit-switch-user', {}); sw = await s.call('/api/switch-user', { user_id: row.id }); } if (sw.status >= 300) throw new Error('switch ' + sw.status + ' ' + JSON.stringify(sw.j).slice(0, 160));
    const fe = (await s.call('/api/auth/me/fe-permissions')).j?.data ?? null; const user = sw.j?.data ?? null; let q, ctx;
    try { ctx = await p.context().browser().newContext({ storageState: await p.context().storageState(), viewport: opt.phone ? { width: 390, height: 844 } : { width: 1440, height: 900 }, deviceScaleFactor: 2, hasTouch: !!opt.phone, isMobile: !!opt.phone, timezoneId: 'Asia/Karachi', ignoreHTTPSErrors: true });
      await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout)\b/i, (rt) => rt.abort());
      await ctx.addInitScript(([u, f, loc]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); localStorage.setItem('location', JSON.stringify(loc)); if (u?.token) localStorage.setItem('token', u.token); } catch {} }, [user, fe, FW]);
      q = await ctx.newPage(); q.setDefaultTimeout(20000); return await fn(q, { perms: (fe?.fe_permissions || []).map((x) => x.name || x.slug || x), who: user?.details?.name || user?.name });
    } finally { await ctx?.close().catch(() => {}); const ex = await s.call('/api/exit-switch-user', {}); console.log('exit-switch-user', ex.status); } };
  return { s, p, r, ensureRole, ensureStaff, asUser, roleId, close: s.close };
}
