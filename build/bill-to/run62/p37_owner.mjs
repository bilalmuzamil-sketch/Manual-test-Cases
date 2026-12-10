// p37_owner.mjs — 10 Dec 2026, Bill To section 14 seeding route: move an asset to another customer the way the Edit Asset window saves it —
// POST /api/vehicles/change {id, vehicle_id, company_id: NEW owner, customer_id: NEW owner's contact, unit, vin, year, mileage, ...} (VehicleDialog code) —
// and read the owner back from both customers' vehicle lists. ZZ data only. Exports moveAsset() for seeds.
import { session, customer, asset, contact } from './btapi.mjs';
export async function moveAsset(a, vehicle_id, unit, vin, company_id, contact_id) { const b = { id: vehicle_id, vehicle_id, company_id, customer_id: contact_id, unit, vin, year: 2020, mileage: 1000, color: null, drivetrain: null, engine: null, engine_hours: null, licence_plate: null, notes: null, pin_notes: false, trim: null, maker_name: 'WESTERN STAR' };
  const r = await a.call('/api/vehicles/change', b); return { status: r.status, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; }
if (process.argv[1].endsWith('p37_owner.mjs')) { const a = await session(); const t = Date.now() % 1e5; const A = await customer(a, 'ZZ BT owner probe A ' + t); const B = await customer(a, 'ZZ BT owner probe B ' + t);
  const as = await asset(a, A.id, 'ZZ probe unit ' + t); const ctB = await contact(a, B.id); const list = async (id) => { const r = await a.call(`/api/customers/${id}/vehicles?per_page=20`); const d = r.j?.data; return (d?.vehicles || d?.collection || []).map((v) => `${v.unit}|${v.vin}`); };
  const before = await list(A.id); console.log('before A', before, 'B', await list(B.id)); const vin = before[0].split('|')[1]; console.log('move', await moveAsset(a, as.vehicle_id, 'ZZ probe unit ' + t, vin, B.id, ctB)); console.log('after A', await list(A.id), 'B', await list(B.id)); process.exit(0); }
