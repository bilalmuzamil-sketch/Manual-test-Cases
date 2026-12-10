// p59_acct.mjs — 10 Dec 2026, 296724/296730: the batch invoice prints from the Accounting module ("Print N selected", L0779), which the shared Admin cannot open (403, L0737).
// Route (L0679 / aging pm1_perms.mjs): a test staff member "ZZAUTOTEST BT Accounting" with the organization's "Admin/Accounting" role, enrolled at Fort Worth + South Dallas,
// then POST /api/switch-user on OUR session; the browser (same cookie) reloads as that person. ALWAYS exit-switch-user at the end.
import { session } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const o = {}; fs.mkdirSync('p59', { recursive: true }); const J = (r) => r.j; const coll = (d) => Array.isArray(d) ? d : d?.collection ?? d?.data ?? [];
const FW = 'f8a8b802-7780-4b16-bf10-343caeb616b2'; const SD = process.env.SD;
const roles = coll(J(await a.call('/api/organizations/d55bc308-e61a-438d-b5f1-c7a73c89d49f/roles?pagination[rowsPerPage]=200'))?.data); o.acctRoles = roles.filter((r) => /account/i.test(r.name ?? r.label)).map((r) => [r.id, r.name ?? r.label]);
const role = roles.find((r) => /^Admin\/Accounting$/i.test(r.name ?? r.label)); if (!role) { fs.writeFileSync('p59/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); throw new Error('no Admin/Accounting role'); }
const deps = coll(J(await a.call('/api/departments'))?.data); const svc = deps.find((d) => (d.name ?? d.label) === 'Service') ?? deps[0];
const email = 'zz.bt.acct@qb1.shopview.local'; const find = async () => coll(J(await a.call('/api/staff?limit=200&search=' + encodeURIComponent(email)))?.data).find((x) => String(x.email).toLowerCase() === email);
let row = await find(); if (!row) { const c = await a.call('/api/iam/create', { email, first_name: 'ZZAUTOTEST BT', last_name: 'Accounting', role_id: role.id, departments: [svc?.id].filter(Boolean), workPlaceId: FW, workplace_id: FW }); o.create = [c.status, JSON.stringify(J(c)).slice(0, 200)]; row = await find(); }
o.rowKeys = row && Object.keys(row).join(','); row.user_id ??= row.id ?? row.user?.id ?? row.userId ?? (o.create ? JSON.parse(o.create[1].replace(/^.*?(\{"data)/,'$1')).data?.user_id : null) ?? process.env.ACCT_UID; o.row = row && { staff_id: row.staff_id, user_id: row.user_id, role: row.role_name ?? row.role?.name };
for (const w of [FW, SD].filter(Boolean)) { const en = await a.call('/api/staff/enrollment/create', { staffId: row.staff_id, workplaceId: w, departmentId: svc?.id }); o['enrol ' + w.slice(0, 8)] = en.status; }
let u; try { let sw = await a.call('/api/switch-user', { user_id: row.user_id }); if (sw.status >= 300) { await a.call('/api/exit-switch-user', {}); sw = await a.call('/api/switch-user', { user_id: row.user_id }); } o.switch = [sw.status, JSON.stringify(J(sw)).slice(0, 160)];
  o.chloc = (await a.call('/api/iam/change-location', { workplace_id: FW, workplace_timezone: 'America/Chicago' })).status; o.acctApi = (await a.call('/api/accounting/invoices?page=1')).status;
  u = await ui(); const { p } = u; await u.s.go('/accounting'); await p.waitForTimeout(6000); await p.screenshot({ path: 'p59/1-accounting.png' });
  o.nav = await p.locator('a.accounting-nav-item, a').evaluateAll((es) => es.map((e) => e.innerText.trim() + ' -> ' + (e.getAttribute('href') || '')).filter((t) => /accounting/i.test(t))).catch(() => []);
  o.text = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 800);
} finally { o.exit = (await a.call('/api/exit-switch-user', {})).status; fs.writeFileSync('p59/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); }
process.exit(0);
