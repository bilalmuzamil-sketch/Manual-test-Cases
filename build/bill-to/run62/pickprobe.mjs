// pickprobe.mjs — 16 Dec 2026 (writes ZZAUTOTEST data): why does pick-inventory-parts refuse every part? Adds the best-stocked part to (a) an
// Estimate part sale, (b) the same part sale after change-status approved, (c) an Approved work order — and tries to pick each; prints the answers.
import { session, customer, contact, partSale, fixedLine, view, workOrder, asset } from './btapi.mjs';
const a = await session(); const stamp = Date.now().toString().slice(-5);
const opts = (await a.call('/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=200&search=filter')).j?.data?.collection || [];
const L = opts.filter((x) => x.part_type === 'inventory_part' && Number(x.quantity) >= 1 && x.binLocations?.some((b) => b.quantity >= 1)).sort((p, q) => Number(q.quantity) - Number(p.quantity));
console.log('top parts', L.slice(0, 3).map((x) => `${x.part_number} q=${x.quantity} bins=${JSON.stringify(x.binLocations.map((b) => [b.name, b.quantity]))}`).join(' | '));
async function addAndPick(woId, label, x) {
  const ln = (await a.call('/api/work-orders/lines/' + woId)).j?.data?.collection || []; const line = ln[0]?.line_id; const bin = x.binLocations.find((b) => b.quantity >= 1);
  const body = { ...x, purchase_price: x.purchase_price / 100, sell_price: 80, cost: x.cost / 100, fixed_sell_price: 80, is_fixed_price: true, environmental_charge: null, margin: 45, quantity: 1, optionKey: x.value + '-inventory_part', description: x.name, inventory_part_id: x.value, catalogue_part_id: null, part_source_type: 'inventory', part_category_id: x.category, another: false, line, work_order: woId, bins: [{ id: bin.binLocationId, name: bin.name, quantity: 1 }] }; delete body.binLocations;
  const r = await a.call('/api/work-orders/part/make-request', body); const pr = r.j?.data; const P = pr?.part_request || pr; console.log(label, 'make-request', r.status, JSON.stringify(Object.fromEntries(Object.entries(P || {}).filter(([k]) => /status|pick|bin|quant|source|type|location|work_order/i.test(k)))).slice(0, 600));
  const pk = await a.call(`/api/work-orders/${woId}/pick-inventory-parts`, { partRequestIds: [pr?.id] }); console.log(label, 'pick', pk.status, JSON.stringify(pk.j).slice(0, 200)); return pr?.id; }
const c = await customer(a, 'BT-PICK Probe ' + stamp); const ct = await contact(a, c.id || c);
const cid = c.id || c; const ps = await partSale(a, cid, ct); const psId = ps.id || ps.work_order_id || ps; await fixedLine(a, psId, '0.00');
console.log('part sale status', (await view(a, psId)).status);
await addAndPick(psId, 'A estimate part sale', L[0]);
const st = await a.call('/api/work-orders/change-status', { id: psId, status: 'approved' }); console.log('change-status approved', st.status, JSON.stringify(st.j).slice(0, 150), '→', (await view(a, psId)).status);

const st9 = await a.call('/api/work-orders/change-status', { id: psId, status: 'approved' }); console.log('PS change-status approved', st9.status, '→', (await view(a, psId)).status);
await addAndPick(psId, 'B approved part sale', L[1] || L[0]);
