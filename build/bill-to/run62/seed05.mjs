// seed05.mjs — 9 Dec 2026, Bill To run 62 section 05 (Locked Bill To): every precondition record, built through the app's own calls (btapi.mjs):
// customers, asset, work order / part sale, Bill To picked, then Approved + deposits, or Complete + invoice (+ payment). Idempotent: seed05.json.
import { session, customer, asset, workOrder, partSale, billTo, contact, makeComplete, approve, invoiceWO, deposit, payFull, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const S = fs.existsSync('seed05.json') ? JSON.parse(fs.readFileSync('seed05.json', 'utf8')) : {}; const save = () => fs.writeFileSync('seed05.json', JSON.stringify(S, null, 1));
const C = async (name) => { if (!S[name]) { const r = await customer(a, name); if (r.status !== 201) throw new Error('seed ' + name + ' ' + r.status); S[name] = { id: r.id }; save(); } return S[name]; };
async function job(key, { ps = false, payer, other, state, deps = [], depFirst = false, pay = false }) { if (S[key]?.done) return S[key]; const n = key; const cust = await C(`BT-${n} Customer`); if (payer) await C(`BT-${n} Payer`); if (other) await C(`BT-${n} Other`);
  let id; if (ps) { const ct = await contact(a, cust.id); id = (await partSale(a, cust.id, ct)).id; } else { const as = await asset(a, cust.id, `BT-${n} Unit`); id = (await workOrder(a, cust.id, as.vehicle_id, as.contact_id)).id; }
  const o = { id }; if (payer) o.bt = await billTo(a, id, S[`BT-${n} Payer`].id);
  if (state === 'approved') { o.ap = await approve(a, id); for (const d of deps) (o.dep ||= []).push(await deposit(a, id, d)); }
  if (state === 'complete' || state === 'invoiced' || state === 'paid') { if (depFirst) for (const d of deps) (o.dep ||= []).push(await deposit(a, id, d)); o.cp = await makeComplete(a, id); }
  if (state === 'invoiced' || state === 'paid') o.inv = await invoiceWO(a, id); if (state === 'paid') o.pay = await payFull(a, id);
  const w = await view(a, id); o.number = w.display_number; o.status = w.status; o.bill_to = w.bill_to_company_name; o.lock = w.bill_to_deposit_lock; o.balance = w.invoice_balance; o.done = true; S[key] = o; save(); console.log(key, JSON.stringify(o).slice(0, 300)); return o; }
const J = [['S5-1', { payer: 1, state: 'invoiced' }], ['S5-18', { payer: 1, other: 1, state: 'invoiced' }], ['S5-2', { ps: 1, payer: 1, state: 'invoiced' }], ['S5-3', { payer: 1, state: 'paid' }],
  ['S5-4', { payer: 1, state: 'approved', deps: [10] }], ['S5-7', { ps: 1, payer: 1, state: 'approved', deps: [20] }], ['S5-5', { payer: 1, other: 1, state: 'approved', deps: [10, 15.5] }],
  ['S5-12', { payer: 1, state: 'invoiced' }], ['S5-13', { payer: 1, state: 'approved', deps: [10] }], ['S5-14', { payer: 1, other: 1, state: 'complete' }], ['S5-15', { payer: 1, other: 1, state: 'approved' }],
  ['S5-16', { payer: 1, state: 'invoiced', deps: [10], depFirst: 1 }], ['S5-17', { payer: 1, state: 'approved', deps: [10] }], ['S5-8', { payer: 1, state: 'invoiced' }], ['S5-9', { payer: 1, state: 'invoiced' }],
  ['S5-10', { payer: 1, state: 'approved', deps: [10] }], ['S5-11', { payer: 1, state: 'approved', deps: [10] }], ['S5-19', { payer: 1, state: 'invoiced' }], ['S5-20', { payer: 1, state: 'approved', deps: [10] }]];
for (const [k, o] of J) { if (process.env.ONLY && !process.env.ONLY.split(',').includes(k)) continue; try { await job(k, o); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } }
// S5-21: a self-billed invoiced work order for "BT-S5-21 Old", and "BT-S5-21 New" with an asset
if (!S['S5-21']?.done) { const old = await C('BT-S5-21 Old'); const nw = await C('BT-S5-21 New'); const as = await asset(a, old.id, 'BT-S5-21 Old Unit'); await asset(a, nw.id, 'BT-S5-21 New Unit'); const id = (await workOrder(a, old.id, as.vehicle_id, as.contact_id)).id; const o = { id, cp: await makeComplete(a, id), inv: await invoiceWO(a, id) }; const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, done: true }); S['S5-21'] = o; save(); console.log('S5-21', JSON.stringify(o)); }
process.exit(0);
