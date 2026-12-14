// seedF.mjs — 10 Dec 2026, Bill To run 62 Design group F records (Invoices tab, New Payment, send window, reverse warnings), Fort Worth, built through the
// app's own calls (btapi.mjs; contacts as seed09.mjs: Billing department set by contacts/change when create drops it). Idempotent: seedF.json.
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, payFull, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seedF.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const C = async (name) => { if (S[name]) return S[name]; const r = await customer(a, name); if (r.status !== 201) throw new Error('customer ' + name + ' ' + r.status); S[name] = { id: r.id, contacts: {} }; save(); return S[name]; };
const mail = (s) => 'zzbt-' + s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40).replace(/-$/, '') + '@yopmail.com';
const CT = async (cust, first, last, department) => { const key = `${first} ${last}`; if (S[cust].contacts[key]) return S[cust].contacts[key];
  const body = { company_id: S[cust].id, first_name: first, last_name: last, email: mail(key), ...(department ? { department } : {}) }; const r = await a.call('/api/contacts/create', body); const id = r.j?.data?.contact_id; if (!id) throw new Error('contact ' + key);
  const o = { id, email: body.email }; if (department) { const v = await a.call(`/api/customers/${S[cust].id}/contacts?per_page=100`); const row = (v.j?.data?.contacts || []).find((c) => c.id === id); o.dep = row?.department;
    if (row && row.department !== department) { await a.call('/api/contacts/change', { ...row, contact_id: id, company_id: S[cust].id, department }); const v2 = await a.call(`/api/customers/${S[cust].id}/contacts?per_page=100`); o.dep = (v2.j?.data?.contacts || []).find((c) => c.id === id)?.department; } }
  S[cust].contacts[key] = o; save(); return o; };
async function J(k, cust, payer, { paid = false } = {}) { if (S[k]?.done) return S[k]; const c = S[cust]; const as = await asset(a, c.id, `BT-${k} Unit`); const id = (await workOrder(a, c.id, as.vehicle_id, as.contact_id)).id; const o = { id };
  if (payer) o.bt = await billTo(a, id, S[payer].id); o.cp = await makeComplete(a, id); o.inv = await invoiceWO(a, id); if (paid) o.pay = await payFull(a, id);
  const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, balance: w.invoice_balance, done: true }); S[k] = o; save(); console.log(k, JSON.stringify(o).slice(0, 240)); return o; }
const R = async (k, f) => { try { await f(); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } };
for (const n of [46, 48]) await R('D-' + n, async () => { await C(`BT-D-${n} Payer`); await C(`BT-D-${n} Customer`); await C(`BT-D-${n} Customer Two`); await J(`D-${n}-1`, `BT-D-${n} Customer`, `BT-D-${n} Payer`); await J(`D-${n}-2`, `BT-D-${n} Customer Two`, `BT-D-${n} Payer`); });
await R('D-47', async () => { await C('BT-D-47 Payer'); await C('BT-D-47 Customer'); await J('D-47', 'BT-D-47 Customer', 'BT-D-47 Payer'); });
await R('D-78', async () => { await C('BT-D-78 Payer'); await C('BT-D-78 Customer'); await J('D-78-1', 'BT-D-78 Customer', 'BT-D-78 Payer', { paid: true }); await J('D-78-2', 'BT-D-78 Payer', null); });
await R('D-49', async () => { await C('BT-D-49 Payer'); await C('BT-D-49 Customer'); await CT('BT-D-49 Payer', 'Bea', 'Billing49', 'billing'); await CT('BT-D-49 Customer', 'Cal', 'Customer49'); await J('D-49', 'BT-D-49 Customer', 'BT-D-49 Payer'); });
for (const n of [50, 52, 53]) await R('D-' + n, async () => { await C(`BT-D-${n} Payer`); await C(`BT-D-${n} Customer`); await J('D-' + n, `BT-D-${n} Customer`, `BT-D-${n} Payer`, { paid: true }); });
await R('D-51', async () => { await C('BT-D-51 Customer'); await J('D-51', 'BT-D-51 Customer', null, { paid: true }); });
// 14 Dec 2026: fresh paid jobs for the SV-14092 retest — the 10 Dec ones (D-50/51/53) now show Reverse blocked ("linked to other accounting activity").
for (const n of ['50R', '53R']) await R('D-' + n, async () => { await C(`BT-D-${n} Payer`); await C(`BT-D-${n} Customer`); await J('D-' + n, `BT-D-${n} Customer`, `BT-D-${n} Payer`, { paid: true }); });
await R('D-51R', async () => { await C('BT-D-51R Customer'); await J('D-51R', 'BT-D-51R Customer', null, { paid: true }); });
process.exit(0);
