// s66_finonly.mjs — 9 Dec 2026, run 66 item 333871 (C723990) RE-TEST ON STAGING, QA lead's order after an outside report: "a user with only Settings → Finance
// saw Access restricted when opening Credit Terms on Staging". Our 7 Dec pass was on the QA site sv-11638, not Staging.
// Route (L0679, aging pm1_perms.mjs): Admin (QA lead's Staging session) creates/updates custom role "ZZ CT FinOnly" from the Service Manager template — Settings on,
// Finance on, Customers → Create & Edit off, View and Manage AP/AR Data off — reads it back; makes staff "ZZAUTOTEST CT FinOnly" with that role at Heavy Duty;
// POST /api/switch-user; a NEW browser context carries the switched person's own user + fe-permissions; walks Settings → Credit Terms (the case's route) and runs
// steps 1-6 (Net 30 row, then term A = an active shop term with 0 customers). ALWAYS exit-switch-user in finally (this is the QA lead's own session).
// Positive control: the Admin context opens the same Credit Terms page first (Rule 104).
import { stgStart } from './stglib.mjs'; import { CT, readMenu } from './ctlib.mjs'; import { RL, T } from './rolelib.mjs'; import fs from 'fs';
const OUT = new URL('./'+(process.env.ODIR||'s66')+'/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { at: new Date().toISOString(), where: s.where.name }; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const ORG = 'd55bc308-e61a-438d-b5f1-c7a73c89d49f', HEAVY = s.where.id, ROLE = process.env.ROLE || 'ZZ CT FinOnly', EMAIL = process.env.EMAIL || 'zz.ct.finonly@staging.shopview.local';
const coll = (d) => Array.isArray(d) ? d : d?.collection ?? []; let switched = false;
try {
  o.build = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content || null);
  const c0 = CT(s); await c0.open('Active'); o.adminCtl = { url: p.url(), rows: await p.locator('main tbody tr').count() }; o.adminPic = await s.shot('admin-credit-terms');
  const rows = await p.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.innerText.replace(/\s+/g, ' ').trim())));
  o.termA = (rows.find((r) => /^ZZ /.test(r[0]) && r[2] === '0' && !/Default/.test(r[0])) || [])[0] || null; o.net30Row = rows.find((r) => /^Net 30\b/.test(r[0]));
  const r = RL(s); const tg = { settings: [T.settings, true], finance: [T.finance, true], ce: [T.custCE, false], apar: [T.apar, false] };
  o.role = await r.createRole(ROLE, 'Service Manager', tg); await r.editRole(ROLE);
  if (process.env.STRICT) { // 9 Dec: every other permission OFF — only the Settings page switch and Finance stay on (the outside report's "only Settings → Finance")
    const lab = () => p.evaluate(() => [...document.querySelectorAll('[role=switch], [role=checkbox]')].map((t) => { let r = t; for (let k = 0; k < 4 && r.parentElement; k++) { r = r.parentElement; if (r.innerText.trim().length > 3) break; } return { on: t.getAttribute('aria-checked') === 'true', label: r.innerText.replace(/\s+/g, ' ').trim().slice(0, 60) }; }));
    for (let k = 0; k < 120; k++) { const L = await lab(); const i = L.findIndex((x) => x.on && !/^(Settings|Finance)\b/.test(x.label)); if (i < 0) break; await p.locator('[role=switch], [role=checkbox]').nth(i).click(); await p.waitForTimeout(250); }
    o.strictSet = { settings: await r.setToggle(T.settings, true), finance: await r.setToggle(T.finance, true) }; o.strictOn = (await lab()).filter((x) => x.on).map((x) => x.label); o.strictPic = await s.shot('strict-role'); o.strictSaved = await r.saveRole(); await r.editRole(ROLE); o.strictOnAfterSave = (await lab()).filter((x) => x.on).map((x) => x.label); } o.role.readBack = await r.readToggles(Object.fromEntries(Object.entries(tg).map(([k, [sp]]) => [k, sp]))); save();
  const roles = coll((await s.call(`/api/organizations/${ORG}/roles?pagination[rowsPerPage]=200`, null, 'GET')).j?.data); const rid = roles.find((x) => (x.name ?? x.label) === ROLE)?.id; o.roleId = rid;
  const deps = coll((await s.call('/api/departments', null, 'GET')).j?.data); const svc = deps.find((d) => (d.name ?? d.label) === 'Service') ?? deps[0];
  const find = async () => coll((await s.call('/api/staff?limit=200&search=' + encodeURIComponent(EMAIL), null, 'GET')).j?.data).find((x) => String(x.email).toLowerCase() === EMAIL);
  let row = await find(); if (!row) { const cr = await s.call('/api/iam/create', { email: EMAIL, first_name: 'ZZAUTOTEST CT', last_name: process.env.LAST || 'FinOnly', role_id: rid, departments: [svc?.id].filter(Boolean), workPlaceId: HEAVY, workplace_id: HEAVY }); o.create = [cr.status, JSON.stringify(cr.j).slice(0, 200)]; row = await find(); }
  if (row && row.role_id && row.role_id !== rid) o.roleOnRow = row.role_id;
  if (row) { const en = await s.call('/api/staff/enrollment/create', { staffId: row.staff_id, workplaceId: HEAVY, departmentId: svc?.id }); o.enrol = en.status; }
  o.staff = row ? { id: row.id, staff_id: row.staff_id, role: row.role_name ?? row.role?.name ?? row.role_id } : null; save(); if (!row) throw new Error('no staff row');
  if (o.staff.role !== ROLE && o.staff.role !== rid) { o.assign = await r.assignRole(EMAIL, ROLE).catch((e) => String(e).slice(0, 150)); }
  let sw = await s.call('/api/switch-user', { user_id: row.id }); if (sw.status >= 300) { await s.call('/api/exit-switch-user', {}); sw = await s.call('/api/switch-user', { user_id: row.id }); } o.switch = sw.status; if (sw.status >= 300) throw new Error('switch ' + sw.status + ' ' + JSON.stringify(sw.j).slice(0, 160)); switched = true;
  const fe = (await s.call('/api/auth/me/fe-permissions', null, 'GET')).j?.data ?? null; const user = sw.j?.data ?? null; o.switchedAs = user?.details?.name || user?.name; o.perms = (fe?.fe_permissions || fe || []).length;
  o.permNames = (fe?.fe_permissions || []).map((x) => x.name || x.slug || x);
  const ctx = await p.context().browser().newContext({ storageState: await p.context().storageState(), viewport: { width: 1440, height: 900 }, timezoneId: 'Asia/Karachi', ignoreHTTPSErrors: true });
  await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout)\b/i, (rt) => rt.abort());
  await ctx.addInitScript(([u, f, loc]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); localStorage.setItem('location', JSON.stringify(loc)); if (u?.token) localStorage.setItem('token', u.token); } catch {} }, [user, fe, HEAVY]);
  const q = await ctx.newPage(); q.setDefaultTimeout(20000); let n = 50; const shot = async (t) => { const f = `${OUT}/${++n}-${t}.png`; await q.screenshot({ path: f }); return f; }; const s2 = { page: q, HOST: s.HOST, shot };
  // Route as the case says: avatar menu → Settings → "Credit Terms" under Finance
  await q.goto(`https://${s.HOST}/workorders`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(6000); o.home = q.url();
  await q.goto(`https://${s.HOST}/administration/settings`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000); o.settingsUrl = q.url(); o.settingsText = (await q.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 300); o.leftMenu = await q.locator('aside, nav').allInnerTexts().then((a) => a.join(' | ').replace(/\s+/g, ' ').slice(0, 600)).catch(() => ''); o.picSettings = await shot('settings');
  const link = q.getByText('Credit Terms', { exact: true }).first(); o.menuLink = await link.count(); if (o.menuLink) { await link.click().catch(() => {}); await q.waitForTimeout(5000); }
  o.ctUrl = q.url(); o.ctText = (await q.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400); o.accessRestricted = /Access restricted/i.test(o.ctText + (await q.locator('body').innerText())); o.picCT = await shot('credit-terms-as-finonly');
  if (!o.accessRestricted) { const c = CT(s2); o.step12 = await readMenu(s2, c, 'Net 30'); 
    await c.open('Active'); await q.locator('main button[aria-label="Actions for Net 30"]').first().click(); await q.waitForTimeout(900); const mv = q.locator('.q-menu').last().getByText('Move Customers', { exact: true }).first(); await mv.click({ force: true }).catch(() => {}); await q.waitForTimeout(1500); o.step3 = { dialogs: await q.locator('.q-dialog:visible').count(), menuOpen: await q.locator('.q-menu:visible').count() }; o.pic3 = await shot('step3'); await q.keyboard.press('Escape'); await q.waitForTimeout(800); o.step4 = { menuOpen: await q.locator('.q-menu:visible').count() }; o.pic4 = await shot('step4');
    if (o.termA) o.step56 = await readMenu(s2, c, o.termA); }
  await ctx.close();
} catch (e) { o.ERR = String(e).slice(0, 300); try { o.errPic = await s.shot('error'); } catch {} }
finally { if (switched) { const ex = await s.call('/api/exit-switch-user', {}); o.exit = ex.status; const me = await s.call('/api/iam/view-profile/', null, 'GET'); o.backAs = me.j?.data?.user?.email; } save(); }
console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
