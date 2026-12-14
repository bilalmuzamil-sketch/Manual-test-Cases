// Seeds customer "WSR-S10-<n> Customer" + contact + asset + Approved work order with one authorized line
// (from a parts-free canned line at the location). Recipe: APP-ACTIONS-PLAYBOOK "Seed a testable WO" +
// "THE CONTACT IS MANDATORY" (customer_id = contact). Usage: node seed_wo.mjs <n> <workplace_id> <tz> <canned_line_id>
import { login, api, changeLocation } from './lib.mjs';
const [n, wp, tz, canned] = process.argv.slice(2);
const { sessCookie: c } = await login('admin');
await changeLocation(c, wp, tz);
const out = { n, wp };
let r = await api(c, 'POST', '/api/customers/create', { name: `WSR-S10-${n} Customer` });
console.log('customer', r.status, JSON.stringify(r.body).slice(0, 200)); out.company_id = r.body?.data?.company_id || r.body?.data?.id;
r = await api(c, 'POST', '/api/contacts/create', { company_id: out.company_id, first_name: `WSR-S10-${n} Contact` });
console.log('contact', r.status, JSON.stringify(r.body).slice(0, 200)); out.contact_id = r.body?.data?.contact_id;
r = await api(c, 'POST', '/api/vehicles/create', { company_id: out.company_id, customer_id: out.contact_id, unit: `WSR-S10-${n} Unit` });
console.log('vehicle', r.status, JSON.stringify(r.body).slice(0, 200)); out.vehicle_id = r.body?.data?.vehicle_id || r.body?.data?.id;
r = await api(c, 'POST', '/api/work-orders/create', { company_id: out.company_id, customer_id: out.contact_id, vehicle_id: out.vehicle_id, workplace_id: wp, type: 'service', start_date: '2026-12-14', is_vehicle_here: true });
console.log('wo', r.status, JSON.stringify(r.body).slice(0, 200)); out.wo_id = r.body?.data?.work_order_id;
r = await api(c, 'POST', `/api/work-orders/${out.wo_id}/lines/create-from-canned-line`, { another: false, canned_line_id: canned, work_order_id: out.wo_id, status: 'authorized' });
console.log('line', r.status, JSON.stringify(r.body).slice(0, 200)); out.line_id = r.body?.data?.line_id;
r = await api(c, 'GET', `/api/work-orders/view/${out.wo_id}`);
const w = r.body?.data?.work_order || r.body?.data; out.number = w?.number || w?.work_order_number || w?.wo_number; out.status = w?.status;
console.log('view', r.status, out.number, out.status);
console.log('OUT ' + JSON.stringify(out));
// lead technician — the body the Lead Technician select sent (captured on WSR-S10-1, 14 Dec 2026)
if (process.argv[6]) {
  const r2 = await api(c, 'POST', '/api/work-orders/change-lead-technician', { work_order_id: out.wo_id, tech_assigned_id: process.argv[6] });
  console.log('lead', r2.status, JSON.stringify(r2.body).slice(0, 150));
}
