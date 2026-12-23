// Make OUR OWN records for the walk (customer Test-SV-13430 Shop A): a work order with one labour line, optionally Complete. Returns ids.
export const CO = '7cadff4b-b3b5-4c5f-ba44-abe9b7d1cb20', CONTACT = 'b6008757-0a0f-43d9-8cd3-e4fada2c2b1c', ASSET = '8e2306b9-811c-41ba-91be-8c4d1511658c', SDSC = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
export async function makeWO(api, log, { complete = false, hours = '1', company = CO, contact = CONTACT, asset = ASSET } = {}) {
  const w = await api('POST', 'work-orders/create', { is_vehicle_here: true, mileage: null, engine_hours: null, tech_assigned_id: null, vin: '', vehicle_id: asset, company_id: company, customer_id: contact, no_charge: false, workplace_id: process.env.WP || SDSC, type: 'service', no_charge_category_key: null, original_work_order_id: null, original_not_in_shopview: false, original_line_id: null });
  const id = w.d.work_order_id; await finishWO(api, log, id, { complete, hours }); return id;
}
export async function finishWO(api, log, id, { complete = true, hours = '1', line = null } = {}) {
  const out = []; if (!line) { const l = await api('POST', 'work-orders/lines/create', { assigned_techs: [], description: '', line_name: 'Test labor', tech_assigned_id: null, is_diagnosis: false, is_authorized_to_repair: true, is_parts_required_are_authorized: false, logged_techs: [], deletable: false, time_estimate: hours, tech_time: hours, work_order_id: id, status: 'authorized', another: false, labour_type_id: 'a2296198-4fdd-4e99-8829-a3bef455939a' }); out.push(['line', l.s]); line = l.d.line_id; }
  if (complete) { for (const [n, p, b] of [['mileage', 'work-orders/change-mileage', { work_order_id: id, mileage: '123456' }], ['story', 'work-orders/lines/change-story', { line_id: line, tech_story: 'Done', work_order_id: id }], ['lineDone', 'work-orders/lines/change-status', { line_id: line, status: 'complete' }], ['woDone', 'work-orders/change-status', { id, status: 'complete' }]]) { const r = await api('POST', p, b); out.push([n, r.s, r.s > 299 ? JSON.stringify(r.d).slice(0, 160) : '']); } }
  log('SEED', id, out); return line;
}
