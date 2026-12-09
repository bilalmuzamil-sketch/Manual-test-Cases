// p07_probe.mjs — 9 Dec 2026, Bill To run 62 section 5 prep: can a qb1 work order be taken to Complete by API (canned line → story → line complete → WO complete),
// and what does the screen's Create Invoice send for a work order billed to another customer? Output p07/out.json (no secrets).
import { session, customer, asset, workOrder, billTo } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const o = {}; fs.mkdirSync('p07', { recursive: true });
const cl = await a.call('/api/canned-lines?per_page=5'); o.canned = [cl.status, JSON.stringify(cl.j).slice(0, 400)];
const c = await customer(a, 'BT-P07 Customer'); const pay = await customer(a, 'BT-P07 Payer'); const as = await asset(a, c.id, 'BT-P07 Unit'); const w = await workOrder(a, c.id, as.vehicle_id, as.contact_id); o.wo = w.id;
o.bt = await billTo(a, w.id, pay.id);
const ln = await a.call(`/api/work-orders/${w.id}/lines/create-from-canned-line`, { canned_line_id: '3a212080-8c00-4981-a46d-de91db43f3e7', status: 'authorized' }); o.line = [ln.status, JSON.stringify(ln.j).slice(0, 200)];
fs.writeFileSync('p07/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1));
