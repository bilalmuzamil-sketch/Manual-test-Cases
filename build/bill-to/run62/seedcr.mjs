// seedcr.mjs — 10 Dec 2026, Bill To run 62 credit tests: records with PART lines. Parts are added the way the Add Part window does
// (POST /api/work-orders/part/make-request, an in-stock inventory part from inventory-parts-as-options-with-remaining-catalogue-parts, its bin, a
// fixed sell price). STEP=probe: one work order (BT-S11-10) up to "part added", prints the part request + work order totals. Idempotent: seedcr.json.
import { session, customer, asset, workOrder, partSale, billTo, view, setCustomer, fixedLine, EXEMPT } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seedcr.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => { const F0 = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; fs.writeFileSync(FN, JSON.stringify({ ...F0, ...S }, null, 1)); }; // merge-save (10 Dec)
const C = async (name) => { if (S[name]) return S[name]; const r = await customer(a, name); if (r.status !== 201) throw new Error('customer ' + name + ' ' + r.status); const o = { id: r.id };
  o.set = (await setCustomer(a, r.id, name, { shop_supplies_charge: 0 }, EXEMPT)).status; S[name] = o; save(); return o; };
const used = new Set(S.usedParts || []);
async function stockPart() { const r = await a.call('/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=200&search=filter');
  const L = (r.j?.data?.collection || []).filter((x) => x.part_type === 'inventory_part' && Number(x.quantity) >= 1 && x.binLocations?.some((b) => b.quantity >= 1) && !used.has(x.value));
  const x = L[0]; used.add(x.value); S.usedParts = [...used]; save(); return x; }
export async function addPart(woId, lineId, price) { const x = await stockPart(); const bin = x.binLocations.find((b) => b.quantity >= 1);
  const body = { ...x, purchase_price: x.purchase_price / 100, sell_price: price, cost: x.cost / 100, fixed_sell_price: price, is_fixed_price: true, environmental_charge: null, margin: 45, quantity: 1, optionKey: x.value + '-inventory_part', description: x.name, inventory_part_id: x.value, catalogue_part_id: null, part_source_type: 'inventory', part_category_id: x.category, another: false, line: lineId, work_order: woId, bins: [{ id: bin.binLocationId, name: bin.name, quantity: 1 }] };
  delete body.binLocations; const r = await a.call('/api/work-orders/part/make-request', body); return { status: r.status, part: x.name, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; }
const reqs = async (id) => (await a.call(`/api/work-orders/${id}/parts/list-requests-by-line?search=&filters%5B0%5D%5Bfield%5D=work_order&filters%5B0%5D%5Bvalue%5D=${id}`)).j?.data?.collection || [];
// STEP=api (10 Dec 2026): every record, parts added at fixed prices, NOT invoiced (invoicing is done on screen by crui.mjs so the totals are the app's own).
// (The probe work order S11-10 = S12289-20065 got a stray default-price FILTER OIL part while the add-part body was being found; it is abandoned: S11-10 is rebuilt as 'S11-10b'.)
// 10 Dec 2026: a fixed line's total REPLACES its parts (fixedLine() sets fixed_line_parts_price '0' → the invoice left the parts out: S10-8 invoiced $0, S11-6-1 $80).
// WO lines are now made with the parts share set: fixed_line_total = labour + parts, fixed_line_parts_price = parts (line2).
const line2 = async (id, labour, partsSum) => (await a.call('/api/work-orders/lines/create', { work_order_id: id, line_name: 'ZZAUTOTEST parts line', description: 'ZZAUTOTEST parts line', time_estimate: '0', tech_time: '0', status: 'authorized', is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: true, is_warranty: false, tech_story: '', fixed_line_total: (Number(labour) + partsSum).toFixed(2), fixed_line_labor_price: Number(labour).toFixed(2), fixed_line_parts_price: partsSum.toFixed(2), assigned_techs: [], another: false })).status;
const WO = async (k, branch, payer, labour, parts) => { S[k] ||= {}; const o = S[k]; if (o.done) return o;
  if (!o.id) { const as = await asset(a, S[branch].id, k + ' Unit'); const w = await workOrder(a, S[branch].id, as.vehicle_id, as.contact_id); o.id = w.id; if (payer) o.bt = await billTo(a, w.id, S[payer].id); save(); }
  if (!o.line) { o.lineSt = parts.length ? await line2(o.id, labour, parts.reduce((x, y) => x + y, 0)) : await fixedLine(a, o.id, labour); const L = (await a.call('/api/work-orders/lines/' + o.id)).j?.data?.collection || []; o.line = L[0]?.line_id; save(); }
  o.parts ||= []; for (let i = o.parts.length; i < parts.length; i++) { o.parts.push(await addPart(o.id, o.line, parts[i])); save(); }
  const v = await view(a, o.id); Object.assign(o, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, done: o.parts.every((p) => p.status === 201) }); save(); console.log(k, JSON.stringify(o).slice(0, 300)); return o; };
const PS = async (k, branch, payer, price) => { S[k] ||= {}; const o = S[k]; if (o.done) return o;
  if (!o.id) { const ct = await a.call('/api/contacts/create', { company_id: S[branch].id, first_name: 'ZZ', last_name: 'BillTo' }); const r = await partSale(a, S[branch].id, ct.j?.data?.contact_id); o.id = r.id; o.psSt = r.status; if (payer) o.bt = await billTo(a, o.id, S[payer].id); save(); }
  if (!o.line) { const L = (await a.call('/api/work-orders/lines/' + o.id)).j?.data?.collection || []; o.line = L[0]?.line_id; o.lines = L.length; save(); } // a part sale has no line until one exists: fixedLine(id, '0.00') makes its 'Default' line (10 Dec)
  o.parts = (o.parts || []).filter((p) => p.status === 201); if (!o.parts.length) { o.parts.push(await addPart(o.id, o.line, price)); save(); }
  const v = await view(a, o.id); Object.assign(o, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, done: o.parts.length > 0 && o.parts.every((p) => p.status === 201) }); save(); console.log(k, JSON.stringify(o).slice(0, 300)); return o; };
if (process.env.STEP === 'api') {
  for (const n of ['BT-S10-3 Branch', 'BT-S10-3 Payer', 'BT-S10-8 Branch', 'BT-S10-8 Payer', 'BT-S11-6 Branch', 'BT-S11-6 Payer', 'BT-S11-10 Branch', 'BT-S11-10 Payer']) await C(n);
  await PS('S10-3', 'BT-S10-3 Branch', 'BT-S10-3 Payer', 80);
  await WO('S10-8', 'BT-S10-8 Branch', 'BT-S10-8 Payer', '0.00', [260, 40]);
  await WO('S11-6-1', 'BT-S11-6 Branch', 'BT-S11-6 Payer', '80.00', [20]);
  await WO('S11-6-2', 'BT-S11-6 Payer', null, '50.00', []);
  await WO('S11-10b', 'BT-S11-10 Branch', 'BT-S11-10 Payer', '80.00', [20]);
}
if (process.env.STEP === 'api2') { // S10-8c = CONTROL (10 Dec): a self-billed $50 part invoice: does a credit show on its Finance tab / lower Sales By Customer without Bill To? // rebuilt with line2 (S10-8 / S11-6-1 / S11-10b were made with a parts-0 fixed line — abandoned, wrong invoices reversed)
  for (const k of (process.env.ONLY || 'S11-10c,S10-8b,S11-6-1b').split(',')) { const m = { 'S11-10c': ['BT-S11-10 Branch', 'BT-S11-10 Payer', '80.00', [20]], 'S10-8b': ['BT-S10-8 Branch', 'BT-S10-8 Payer', '0.00', [260, 40]], 'S11-6-1b': ['BT-S11-6 Branch', 'BT-S11-6 Payer', '80.00', [20]], 'S10-8c': ['BT-S10-8C Self', null, '0.00', [50]] }[k]; if (k === 'S10-8c') await C('BT-S10-8C Self'); await WO(k, ...m); }
}
if ((process.env.STEP || 'probe') === 'probe') {
  await C('BT-S11-10 Branch'); await C('BT-S11-10 Payer'); const k = 'S11-10'; S[k] ||= {};
  if (!S[k].id) { const as = await asset(a, S['BT-S11-10 Branch'].id, 'S11-10 Unit'); const w = await workOrder(a, S['BT-S11-10 Branch'].id, as.vehicle_id, as.contact_id); S[k].id = w.id; S[k].bt = await billTo(a, w.id, S['BT-S11-10 Payer'].id); save(); }
  if (!S[k].line) { S[k].lineSt = await fixedLine(a, S[k].id, '80.00'); const L = (await a.call('/api/work-orders/lines/' + S[k].id)).j?.data?.collection || []; S[k].line = L[0]?.line_id; save(); }
  if (!S[k].part) { S[k].part = await addPart(S[k].id, S[k].line, 20); save(); }
  const R = await reqs(S[k].id); console.log(JSON.stringify(R.map((l) => ({ line: l.line_name, st: l.status, parts: (l.part_requests || []).map((q) => ({ d: q.description, sp: q.sell_price, q: q.quantity, st: q.status })) }))));
  const v = await view(a, S[k].id); console.log(JSON.stringify({ k, number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, total: v.total || v.total_price, parts: v.parts_total, keys: Object.keys(v).filter((x) => /total|price|cost/.test(x)).slice(0, 20) }));
}
process.exit(0);
