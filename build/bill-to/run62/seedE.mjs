// seedE.mjs — 10 Dec 2026, Bill To run 62 Design group E (invoices / estimates printed from the Finance tab): every record the document design tests name.
// Fort Worth Fleet Center = Remit To set (Custom "ZZ Remit Fort Worth", seed08b); South Dallas Service Center (SD) = "To this address" = the section-8 "no Remit To" location.
// Customers get a phone and a full address (street, Address 2, city, province, postal). Idempotent: seedE.json. Same recipe as seed08.mjs / seed08b.mjs.
import { session, customer, asset, workOrder, partSale, billTo, contact, makeComplete, approve, invoiceWO, view, setCustomer, SD } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const b = await session('admin', SD); /* a work order is made at the SESSION's location whatever workplace_id says (seed14 recipe): South Dallas records use b */ const S = fs.existsSync('seedE.json') ? JSON.parse(fs.readFileSync('seedE.json', 'utf8')) : {}; const save = () => fs.writeFileSync('seedE.json', JSON.stringify(S, null, 1));
const ADDR = (a1, a2, city, prov, pc, cc = 'CA', tel = null) => ({ address_1: a1, address_2: a2, city, state_or_province: prov, postal_code: pc, country_code: cc, ...(tel ? { telephone: tel } : {}) });
let ph = 100; const FULL = (n) => ADDR(`${n} Road`, 'Unit 2', 'Calgary', 'Alberta', 'T2P 1J9', 'CA', `40355501${String(ph++).slice(-2)}`);
const C = async (name, ex = {}) => { if (S[name]) return S[name]; const r = await customer(a, name, null, ex); if (r.status !== 201) throw new Error('seed ' + name + ' ' + r.status + ' ' + JSON.stringify(r.raw?.j || '').slice(0, 200));
  const o = { id: r.id, set: (await setCustomer(a, r.id, name, ex)).status }; S[name] = o; save(); return o; };
const MM = { International: ['669ff8b4-ee60-4edd-94a3-8070323fe0d1', '94888172-fc44-4884-8bfe-ea928a654184'] };
async function A(cid, unit, ymm) { const r = await asset(a, cid, unit); const [mk, md] = ymm ? MM[ymm[1]] : ['0464fbc6-ee61-4546-8ad7-4f49626c07a3', null];
  const v = await a.call('/api/vehicles/change', { vehicle_id: r.vehicle_id, company_id: cid, customer_id: r.contact_id, unit, year: ymm ? ymm[0] : 2020, vehicle_maker_id: mk, vehicle_model_id: md, vin: 'ZZBT' + (Date.now() % 1e9) }); r.ymm = v.status; return r; }
const now = () => new Date().toISOString().replace(/\.\d+Z$/, '+00:00');
async function invoiceAt(id, wp, s = a) { if (!wp) return invoiceWO(a, id); const w = await view(s, id); const r = await s.call('/api/invoices/create', { invoice_number: w.display_number, due_date: now(), discount: 0, cost: '165.75', customer_id: w.customer_id, company_id: w.company_id, work_order_id: id, work_place_id: wp, work_order_part_cost: '0.00', work_order_labour_cost: '150.00', time_estimate: '0.00', include_declined: false, created_on: now(), tax: { id: '819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b', name: 'GST', isEnabledLabor: true, isEnabledParts: true, isEnabledShopSupplies: true, isDefault: true, isDeletable: false, rates: [{ id: 'f98f5826-14d7-475e-8d1b-3fc10bf400bc', name: 'GST', percentage: 5, amount: 8.29 }], rateTotal: 5, amountTotal: 8.29 } }); return { status: r.status, invoice_id: r.j?.data?.invoice_id, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 200) : undefined }; }
async function J(k, cust, { ps, pick, state, unit, ymm, noVehicle, wp }) { if (S[k]?.done) return S[k]; const c = S[cust]; const o = {}; const s = wp === SD ? b : a;
  if (ps) { if (noVehicle) { const ct = await contact(a, c.id); o.id = (await partSale(a, c.id, ct)).id; } else { const as = await A(c.id, unit || `BT-${k} Unit`, ymm); const r = await a.call('/api/part-sales', { customer_id: as.contact_id, contact_id: null, vehicle_id: as.vehicle_id, mileage: null, engine_hours: null, licence_plate: null, vin: null, company_id: c.id }); const d0 = r.j?.data; const d = Array.isArray(d0) ? d0[0] || {} : d0 || {}; o.id = d.work_order_id || d.id || d.part_sale_id; } }
  else { const as = await A(c.id, unit || `BT-${k} Unit`, ymm); o.id = (await workOrder(s, c.id, as.vehicle_id, as.contact_id, ...(wp ? [wp] : []))).id; }
  if (pick) o.bt = await billTo(s, o.id, S[pick].id);
  if (state === 'approved') o.st = await approve(s, o.id);
  if (state === 'invoiced') { o.st = await makeComplete(s, o.id); o.inv = wp === SD ? await invoiceAt(o.id, wp, s) : await invoiceWO(a, o.id); }
  const w = await view(s, o.id); Object.assign(o, { workplace: w.workplace_id, number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id, done: true }); S[k] = o; save(); console.log(k, JSON.stringify(o).slice(0, 220)); return o; }
const R = async (k, f) => { try { await f(); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } };
const pair = async (n, opt) => R('D-' + n, async () => { await C(`BT-D-${n} Customer`, FULL(`BT-D-${n} Customer`)); await C(`BT-D-${n} Payer`, FULL(`BT-D-${n} Payer`)); await J('D-' + n, `BT-D-${n} Customer`, { pick: `BT-D-${n} Payer`, ...opt }); });
const solo = async (n, opt) => R('D-' + n, async () => { await C(`BT-D-${n} Customer`, FULL(`BT-D-${n} Customer`)); await J('D-' + n, `BT-D-${n} Customer`, opt); });
await pair(34, { state: 'invoiced' }); await pair(35, { state: 'invoiced' }); await pair(36, { state: 'invoiced', wp: SD }); await pair(37, { state: 'invoiced', wp: SD });
await pair(38, { state: 'approved' }); await pair(39, { ps: true, noVehicle: true, state: 'invoiced' }); await pair(40, { state: 'approved' }); await pair(66, { ps: true, state: 'invoiced', unit: 'BT-D-66 Unit', ymm: [2024, 'International'] });
await solo(41, { state: 'invoiced' }); await solo(42, { state: 'invoiced', wp: SD }); await solo(43, { state: 'invoiced' }); await solo(44, { state: 'invoiced', wp: SD });
// 296917: IBS numbers in the customer's IBS field (seed19i recipe); the long-name payer and the symbols payer
await R('D-45', async () => { const L = 'BT-D-45-NorthernPlainsHeavyTruckandTrailerRepairServicesWest', Y = 'BT-D-45 A&B "Fleet" O\'Neil <Parts> & Sons';
  await C('BT-D-45 Customer', { ...FULL('BT-D-45 Customer'), ibs: 'ZZ45CUST01' }); await C(L, { ...FULL('BT-D-45 Long'), ibs: 'ZZ45LONG02' }); await C(Y, { ...FULL('BT-D-45 Symbols'), ibs: 'ZZ45SYMB03' });
  for (const n of [L, Y]) { const g = await a.call('/api/customers/view/' + S[n].id); S[n].saved = { name: g.j?.data?.name ?? g.j?.data?.company?.name, ibs: JSON.stringify(g.j).match(/"ibs[^"]*":"([^"]*)"/)?.[1] }; save(); }
  await J('D-45-1', 'BT-D-45 Customer', { pick: L, state: 'invoiced', unit: 'BT-D-45-1 Unit' }); await J('D-45-2', 'BT-D-45 Customer', { pick: Y, state: 'invoiced', unit: 'BT-D-45-2 Unit' }); });
// 370916 / 370917 / 396672 / 396673: the exact addresses each case names
const BRIT = ADDR('8237 Brittney Divide', null, 'Walshhaven', 'British Columbia', 'P5H 7C4'), YUK = ADDR('2335 Thomas Well', null, 'North Walterberg', 'Yukon', 'E1P 1X4');
const LONGBC = ADDR('8237 Brittney Divide Industrial Park Access Road', null, 'Port Peterchester Heights North', 'British Columbia', 'P5H 7C4'), TAHOE = ADDR('4100 South Lake Tahoe Boulevard Building C', null, 'South Lake Tahoe Junction Crossing', 'California', '96150-1234', 'US');
for (const [n, cu, pa, opt] of [[86, BRIT, YUK, { state: 'invoiced' }], [87, BRIT, YUK, { state: 'invoiced' }], [88, LONGBC, TAHOE, { state: 'approved' }], [89, LONGBC, TAHOE, { ps: true, noVehicle: true, state: 'invoiced' }]])
  await R('D-' + n, async () => { await C(`BT-D-${n} Customer`, cu); await C(`BT-D-${n} Payer`, pa); await J('D-' + n, `BT-D-${n} Customer`, { pick: `BT-D-${n} Payer`, unit: `BT-D-${n} Unit`, ...opt }); });
process.exit(0);
