// seed13.mjs — 10 Dec 2026, Bill To run 62 section 13 (Work Order Log): Estimates billing themselves, defaults saved BEFORE the work order is made,
// Bill To changes made by the Admin (BT-S13-5, BT-S13-8 log entries), an invoiced work order (BT-S13-9). Fort Worth. Idempotent: seed13.json.
import { session, customer, asset, workOrder, partSale, billTo, contact, view, setCustomer, fixedLine, completeLines, invoiceExact, EXEMPT } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seed13.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const C = async (name, { payer, exempt } = {}) => { if (S[name]) return S[name]; const r = await customer(a, name); if (r.status !== 201) throw new Error('customer ' + name + ' ' + r.status); const o = { id: r.id };
  if (payer || exempt) o.set = (await setCustomer(a, r.id, name, { shop_supplies_charge: exempt ? 0 : null, ...(payer ? { default_bill_to_company_id: S[payer].id } : {}) }, exempt ? EXEMPT : null)).status; S[name] = o; save(); return o; };
const J = async (k, cust, unit, { pay, invoice } = {}) => { if (S[k]?.done) return S[k]; const as = await asset(a, S[cust].id, unit); const w = await workOrder(a, S[cust].id, as.vehicle_id, as.contact_id); const o = { id: w.id };
  if (pay) o.bt = await billTo(a, w.id, S[pay].id); if (invoice) { o.line = await fixedLine(a, w.id, '100.00'); o.c = await completeLines(a, w.id); o.inv = await invoiceExact(a, w.id, '100.00'); }
  const v = await view(a, w.id); Object.assign(o, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, done: true }); S[k] = o; save(); console.log(k, JSON.stringify(o).slice(0, 220)); return o; };
const R = async (k, f) => { try { await f(); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } };
await R('S13-1', async () => { await C('BT-S13-1 Branch'); await C('BT-S13-1 Payer'); await J('S13-1', 'BT-S13-1 Branch', 'BT-S13-1 Unit'); });
await R('S13-2', async () => { await C('BT-S13-2 Branch'); await C('BT-S13-2 Payer'); if (!S['S13-2']?.done) { const ct = await contact(a, S['BT-S13-2 Branch'].id); const ps = await partSale(a, S['BT-S13-2 Branch'].id, ct); const v = await view(a, ps.id); S['S13-2'] = { id: ps.id, number: v.display_number, done: true }; save(); console.log('S13-2', S['S13-2']); } });
await R('S13-3', async () => { await C('BT-S13-3 Payer One'); await C('BT-S13-3 Payer Two'); await C('BT-S13-3 Branch One', { payer: 'BT-S13-3 Payer One' }); await C('BT-S13-3 Branch Two', { payer: 'BT-S13-3 Payer Two' }); await J('S13-3', 'BT-S13-3 Branch One', 'BT-S13-3 Unit'); });
await R('S13-4', async () => { await C('BT-S13-4 Branch One'); await C('BT-S13-4 Branch Two'); await J('S13-4', 'BT-S13-4 Branch One', 'BT-S13-4 Unit'); });
await R('S13-5', async () => { await C('BT-S13-5 Branch'); await C('BT-S13-5 Payer'); await J('S13-5', 'BT-S13-5 Branch', 'BT-S13-5 Unit', { pay: 'BT-S13-5 Payer' }); });
await R('S13-6', async () => { await C('BT-S13-6 Northern Plains Heavy Truck and Trailer Repair Services West'); await C('BT-S13-6NorthernPlainsHeavyTruckandTrailerRepairServicesWest'); await C('BT-S13-6 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons');
  await J('S13-6', 'BT-S13-6 Northern Plains Heavy Truck and Trailer Repair Services West', 'BT-S13-6 Unit'); });
await R('S13-7', async () => { await C('BT-S13-7 Payer'); await C('BT-S13-7 Branch One'); await C('BT-S13-7 Branch Two', { payer: 'BT-S13-7 Payer' }); await J('S13-7', 'BT-S13-7 Branch One', 'BT-S13-7 Unit'); });
await R('S13-8', async () => { await C('BT-S13-8 Branch'); await C('BT-S13-8 Payer'); await J('S13-8', 'BT-S13-8 Branch', 'BT-S13-8 Unit', { pay: 'BT-S13-8 Payer' }); });
await R('S13-9', async () => { await C('BT-S13-9 Payer One', { exempt: true }); await C('BT-S13-9 Payer Two', { exempt: true }); await C('BT-S13-9 Branch One', { payer: 'BT-S13-9 Payer One', exempt: true }); await C('BT-S13-9 Branch Two', { payer: 'BT-S13-9 Payer Two', exempt: true }); await J('S13-9', 'BT-S13-9 Branch One', 'BT-S13-9 Unit', { invoice: true }); });
console.log('done'); process.exit(0);
