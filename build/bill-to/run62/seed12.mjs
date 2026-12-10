// seed12.mjs — 10 Dec 2026, Bill To run 62 section 12 (Deleting a customer that pays for others): payers with no work, assets or contacts, branches with
// "Bill Invoices To" saved as the payer (created in the order each case names), a work order / part sale billed to a payer, a payer with one contact.
// Fort Worth. Idempotent: seed12.json.
import { session, customer, asset, workOrder, partSale, billTo, contact, namedContact, view, setCustomer } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seed12.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const C = async (name, payer) => { if (S[name]) return S[name]; const r = await customer(a, name); if (r.status !== 201) throw new Error('customer ' + name + ' ' + r.status); const o = { id: r.id };
  if (payer) o.set = (await setCustomer(a, r.id, name, { default_bill_to_company_id: S[payer].id })).status; S[name] = o; save(); await new Promise((res) => setTimeout(res, 1200)); return o; };
const R = async (k, f) => { if (S[k]?.done) return; try { const o = (await f()) || {}; S[k] = { ...o, done: true }; save(); console.log(k, JSON.stringify(S[k]).slice(0, 200)); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } };
await R('S12-1', async () => { await C('BT-S12-1 Payer'); await C('BT-S12-1 Branch', 'BT-S12-1 Payer'); });
await R('S12-2', async () => { await C('BT-S12-2 Payer'); await C('BT-S12-2 Zulu Branch', 'BT-S12-2 Payer'); await C('BT-S12-2 Alpha Branch', 'BT-S12-2 Payer'); });
await R('S12-3', async () => { await C('BT-S12-3 Payer'); await C('BT-S12-3 Branch', 'BT-S12-3 Payer'); });
await R('S12-4', async () => { await C('BT-S12-4 Payer'); await C('BT-S12-4 Branch'); const as = await asset(a, S['BT-S12-4 Branch'].id, 'BT-S12-4 Unit'); const w = await workOrder(a, S['BT-S12-4 Branch'].id, as.vehicle_id, as.contact_id); const bt = await billTo(a, w.id, S['BT-S12-4 Payer'].id); return { id: w.id, bt, number: (await view(a, w.id)).display_number }; });
await R('S12-5', async () => { await C('BT-S12-5 Payer'); await C('BT-S12-5 Branch'); const ct = await contact(a, S['BT-S12-5 Branch'].id); const ps = await partSale(a, S['BT-S12-5 Branch'].id, ct); const bt = await billTo(a, ps.id, S['BT-S12-5 Payer'].id); return { id: ps.id, bt, number: (await view(a, ps.id)).display_number }; });
await R('S12-6', async () => { await C('BT-S12-6 Payer'); await C('BT-S12-6 Branch', 'BT-S12-6 Payer'); const as = await asset(a, S['BT-S12-6 Branch'].id, 'BT-S12-6 Unit'); const w = await workOrder(a, S['BT-S12-6 Branch'].id, as.vehicle_id, as.contact_id); const v = await view(a, w.id); return { id: w.id, number: v.display_number, bill_to: v.bill_to_company_name }; });
await R('S12-7', async () => { await C('BT-S12-7 Payer'); const ct = await namedContact(a, S['BT-S12-7 Payer'].id, 'BT-S12-7', 'Contact'); await C('BT-S12-7 Branch', 'BT-S12-7 Payer'); return { contact: ct.id }; });
await R('S12-8', async () => { await C('BT-S12-8 Payer'); await C('BT-S12-8 Branch', 'BT-S12-8 Payer'); });
await R('S12-9', async () => { await C('BT-S12-9 Payer'); await C('BT-S12-9 Branch', 'BT-S12-9 Payer'); });
await R('S12-10', async () => { const P = 'BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest'; await C(P); await C('BT-S12-10 Northern Plains Heavy Truck and Trailer Repair Services West', P); await C('BT-S12-10 Short Branch', P); await C('BT-S12-10 A&B "Fleet" O\'Neil (1<2) & 3>1 Sons', P); });
await R('S12-11', async () => { await C('BT-S12-11 Payer'); for (const n of ['Delta', 'Bravo', 'Alpha', 'Charlie']) await C(`BT-S12-11 ${n} Branch`, 'BT-S12-11 Payer'); });
await R('S12-12', async () => { await C('BT-S12-12 Payer'); for (const n of ['Charlie', 'Alpha', 'Bravo']) await C(`BT-S12-12 ${n} Branch`, 'BT-S12-12 Payer'); });
console.log('done'); process.exit(0);
