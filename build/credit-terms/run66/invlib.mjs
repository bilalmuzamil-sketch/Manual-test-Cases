// invlib.mjs — 4 Dec 2026, run 66: invoice-ready work orders and invoices on the QA site, through the app's own calls (recipe from build/aging-reports/exec/seedlib.mjs,
// facts only): customer → contact → vehicle → work order → canned line (authorized) → tech story → line complete → "Mark reviewed" on the Lines tab → (optional) invoice.
import { MV } from './mvlib.mjs';
export const CANNED = '3a212080-8c00-4981-a46d-de91db43f3e7', WP = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
export function INV(s) { const m = MV(s); const p = s.page;
  const ok = (t, r) => { if (r.status >= 300) throw new Error(t + ' ' + r.status + ' ' + JSON.stringify(r.j).slice(0, 200)); return r.j; };
  const readyWO = async (name, term, limit = 0, { existing, workplace } = {}) => { let company_id = existing; if (!company_id) company_id = (await m.createCustomer(name, term, limit)).id;
    const ct = ok('contact', await m.call('/api/contacts/create', { company_id, first_name: 'ZZ', last_name: 'CreditTerms' })); const contact_id = ct.data?.contact_id;
    const v = ok('vehicle', await m.call('/api/vehicles/create', { company_id, customer_id: contact_id, unit: 'ZZ' + (Date.now() % 1e5), vin: 'ZZVIN' + (Date.now() % 1e9) })); const vehicle_id = v.data?.vehicle_id || v.data?.id;
    const w = ok('wo', await m.call('/api/work-orders/create', { company_id, vehicle_id, workplace_id: workplace || WP, start_date: new Date().toISOString().slice(0, 10), is_vehicle_here: true, mileage: 1000 })); const id = w.data?.work_order_id;
    ok('wo-contact', await m.call('/api/work-orders/change-contact', { work_order_id: id, vehicle_id, contact_id, update_vehicle: true }));
    ok('line', await m.call(`/api/work-orders/${id}/lines/create-from-canned-line`, { canned_line_id: CANNED, status: 'authorized' }));
    const lines = await m.call('/api/work-orders/lines/' + id, null, 'GET'); const line_id = lines.j.data.collection[0].line_id;
    ok('story', await m.call('/api/work-orders/lines/change-story', { line_id, tech_story: 'ZZAUTOTEST credit terms seed work done', work_order_id: id }));
    ok('complete', await m.call('/api/work-orders/lines/change-status', { line_id, work_order_id: id, status: 'complete' }));
    await p.goto(`https://${s.HOST}/workorders/${id}/lines`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); const mr = p.locator('[data-test-id="button_mark_reviewed"]'); let reviewed = false; if (await mr.count()) { await mr.click(); await p.waitForTimeout(3000); reviewed = true; }
    const view = await m.call('/api/work-orders/view/' + id, null, 'GET'); return { customerId: company_id, contact_id, vehicle_id, woId: id, number: view.j?.data?.number || view.j?.data?.work_order?.number, status: view.j?.data?.status || view.j?.data?.work_order?.status, reviewed }; };
  return { readyWO, call: m.call };
}
