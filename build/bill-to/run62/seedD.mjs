// seedD.mjs — 10 Dec 2026, Bill To run 62 Design group A (customer windows and card): BT-D-3 … BT-D-16 customers, saved defaults made with customer(name, payer)
// (the Edit Customer "Bill Invoices To" save), D-4 Customer has Address 2 "Apt. 891". Also a staff member "ZZAUTOTEST BT Foreman" with the Foreman role (no AP/AR) for 296884/296885.
import { session, customer } from './btapi.mjs'; import fs from 'fs';
const FN = 'seedD.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1)); const a = await session();
const C = async (n, payer, extra) => { if (!S[n]?.id) { const r = await customer(a, n, payer ? S[payer].id : null, extra || {}); S[n] = { id: r.id, st: r.status, bt: r.billTo }; save(); } return S[n]; };
await C('BT-D-3 A & J Truck & Trailer Repair');
for (const n of [4, 5, 7, 9, 10, 11, 12, 14, 15]) { await C(`BT-D-${n} Payer`); await C(n === 4 ? 'BT-D-4 Customer' : `BT-D-${n} Branch`, `BT-D-${n} Payer`, n === 4 ? { address_2: 'Apt. 891' } : {}); }
await C('BT-D-8 Customer'); await C('BT-D-16 Head Office'); await C('BT-D-16 Payer', 'BT-D-16 Head Office'); await C('BT-D-16 Branch', 'BT-D-16 Payer');
if (!S.foreman) { const coll = (d) => Array.isArray(d) ? d : d?.collection ?? []; const roles = coll((await a.call('/api/organizations/d55bc308-e61a-438d-b5f1-c7a73c89d49f/roles?pagination[rowsPerPage]=200')).j?.data); const role = roles.find((r) => /^Foreman$/i.test(r.name ?? r.label));
  const deps = coll((await a.call('/api/departments')).j?.data); const svc = deps.find((d) => (d.name ?? d.label) === 'Service') ?? deps[0]; const email = 'zz.bt.foreman@qb1.shopview.local';
  const c = await a.call('/api/iam/create', { email, first_name: 'ZZAUTOTEST BT', last_name: 'Foreman', role_id: role?.id, departments: [svc?.id], workPlaceId: 'f8a8b802-7780-4b16-bf10-343caeb616b2', workplace_id: 'f8a8b802-7780-4b16-bf10-343caeb616b2' });
  const row = coll((await a.call('/api/staff?limit=200&search=' + encodeURIComponent(email))).j?.data)[0]; S.foreman = { create: c.status, role: role && [role.id, role.name], user_id: row?.id, staff_id: row?.staff_id, role_label: row?.role_label }; save();
  if (role) { const rp = (await a.call('/api/roles/' + role.id)).j?.data; const s = JSON.stringify(rp); S.foreman.perms = { customersCE: /customersCreateAndEdit|customers.*create/i.test(s), apar: /ApAr|apArData|viewAndManageApAr/i.test(s) }; save(); } }
console.log(JSON.stringify({ n: Object.keys(S).length, foreman: S.foreman, bad: Object.entries(S).filter(([k, v]) => v.st && v.st !== 201).map(([k]) => k) }, null, 1)); process.exit(0);
