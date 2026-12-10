// seed15.mjs — 10 Dec 2026, Bill To run 62 section 15 (Internal and No Charge work orders): 296865–296871, 396629–396632. "Internal Work Orders" was
// switched on and saved by p53_internal.mjs (Settings → Work Orders). An internal customer = customers/change with internal:true,
// default_internal_category_key:null (the Edit Customer "Internal customer" box, body recorded by p53). Fort Worth. Idempotent: seed15.json.
import { session, customer, asset, workOrder, partSale, billTo, view, setCustomer, fixedLine, completeLines, invoiceExact, approve, EXEMPT } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seed15.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {};
const save = () => { const F0 = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; fs.writeFileSync(FN, JSON.stringify({ ...F0, ...S }, null, 1)); };
const C = async (name, { internal, payer, unit } = {}) => { if (S[name]?.id) return S[name]; const r = await customer(a, name, payer ? S[payer].id : null); if (r.status !== 201) throw new Error('customer ' + name + ' ' + r.status); const o = { id: r.id };
  o.set = (await setCustomer(a, r.id, name, { shop_supplies_charge: 0, ...(payer ? { default_bill_to_company_id: S[payer].id } : {}), ...(internal ? { internal: true, default_internal_category_key: null } : {}) }, EXEMPT)).status;
  if (unit) { const as = await asset(a, r.id, unit); o.vehicle = as.vehicle_id; o.contact = as.contact_id; } S[name] = o; save(); return o; };
const WO = async (k, cust, { payer, state = 'estimate' } = {}) => { if (S[k]?.done) return S[k]; const c = S[cust]; const w = await workOrder(a, c.id, c.vehicle, c.contact); const o = { id: w.id };
  if (payer) o.bt = await billTo(a, w.id, S[payer].id);
  if (state === 'approved') o.st = await approve(a, w.id); if (state === 'invoiced') { o.line = await fixedLine(a, w.id, '100.00'); o.c = await completeLines(a, w.id); o.inv = await invoiceExact(a, w.id, '100.00'); }
  const v = await view(a, w.id); Object.assign(o, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, done: true }); S[k] = o; save(); console.log(k, JSON.stringify(o).slice(0, 220)); return o; };
const PS = async (k, cust, payer) => { if (S[k]?.done) return S[k]; const ct = await a.call('/api/contacts/create', { company_id: S[cust].id, first_name: 'ZZ', last_name: 'BillTo' }); const r = await partSale(a, S[cust].id, ct.j?.data?.contact_id); const o = { id: r.id };
  o.bt = await billTo(a, r.id, S[payer].id); const v = await view(a, r.id); Object.assign(o, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, done: true }); S[k] = o; save(); console.log(k, JSON.stringify(o).slice(0, 220)); return o; };
const R = async (k, f) => { try { await f(); console.log(k, 'ok'); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } };
await R('S15-1', async () => { await C('BT-S15-1 Internal Shop', { internal: true, unit: 'BT-S15-1 Shop Truck' }); await C('BT-S15-1 Fleet', { unit: 'BT-S15-1 Unit' }); await WO('BT-S15-1-1', 'BT-S15-1 Internal Shop'); await WO('BT-S15-1-2', 'BT-S15-1 Fleet'); });
await R('S15-2', async () => { await C('BT-S15-2 Fleet', { unit: 'BT-S15-2 Unit' }); await C('BT-S15-2 Payer'); await WO('BT-S15-2', 'BT-S15-2 Fleet', { payer: 'BT-S15-2 Payer', state: 'approved' }); });
await R('S15-3', async () => { await C('BT-S15-3 Parent'); await C('BT-S15-3 Other Payer'); await C('BT-S15-3 Branch', { payer: 'BT-S15-3 Parent', unit: 'BT-S15-3 Unit' }); await WO('BT-S15-3', 'BT-S15-3 Branch', { payer: 'BT-S15-3 Other Payer', state: 'approved' }); });
await R('S15-4', async () => { await C('BT-S15-4 Fleet', { unit: 'BT-S15-4 Unit' }); await C('BT-S15-4 Payer'); await C('BT-S15-4 Internal Shop', { internal: true }); await WO('BT-S15-4', 'BT-S15-4 Fleet', { payer: 'BT-S15-4 Payer', state: 'approved' }); });
await R('S15-5', async () => { await C('BT-S15-5 Fleet', { unit: 'BT-S15-5 Unit' }); await C('BT-S15-5 Payer'); await C('BT-S15-5 Internal Shop', { internal: true }); await WO('BT-S15-5', 'BT-S15-5 Fleet'); });
await R('S15-6', async () => { await C('BT-S15-6 Fleet', { unit: 'BT-S15-6 Unit' }); await C('BT-S15-6 Payer'); await WO('BT-S15-6', 'BT-S15-6 Fleet', { state: 'approved' }); });
await R('S15-7', async () => { await C('BT-S15-7 Fleet'); await C('BT-S15-7 Payer'); await C('BT-S15-7 Internal Shop', { internal: true }); });
await R('S15-8', async () => { await C('BT-S15-8 Payer'); await C('BT-S15-8 Branch', { payer: 'BT-S15-8 Payer' }); });
await R('S15-9', async () => { await C('BT-S15-9 Fleet', { unit: 'BT-S15-9 Unit' }); await C('BT-S15-9 Payer'); await WO('BT-S15-9', 'BT-S15-9 Fleet', { payer: 'BT-S15-9 Payer' }); });
await R('S15-10', async () => { await C('BT-S15-10 Fleet'); await C('BT-S15-10 Payer'); await PS('BT-S15-10', 'BT-S15-10 Fleet', 'BT-S15-10 Payer'); });
await R('S15-11', async () => { await C('BT-S15-11 Fleet', { unit: 'BT-S15-11 Unit' }); await C('BT-S15-11 Payer'); await WO('BT-S15-11', 'BT-S15-11 Fleet', { payer: 'BT-S15-11 Payer', state: 'invoiced' }); });
const chk = await a.call(`/api/customers/${S['BT-S15-1 Internal Shop'].id}`); console.log('internal flag read back:', JSON.stringify(chk.j?.data).match(/"internal":[a-z]+/)?.[0]);
process.exit(0);
