// seed42c.mjs — 10 Dec 2026, Bill To 296631: two more routes to Chris Ward's "old data" (Complete work order with a Paid invoice):
// (1) the app's simple-complete call on seed42's paid work order; (2) a new BT-S3-10 Shop job, Bill To the payer, invoiced while still Approved,
// paid, then completed. Records seed42.json (route2). Usage: node seed42c.mjs
import { session, workOrder, billTo, approve, invoiceWO, payFull, view, contact } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const o = JSON.parse(fs.readFileSync('seed42.json')); const B = JSON.parse(fs.readFileSync('seed03b.json'));
const r1 = await a.call(`/api/work-orders/${o.id}/simple-complete`, {}); o.route1 = { status: r1.status, body: JSON.stringify(r1.j).slice(0, 250), now: (await view(a, o.id)).status };
const ct = await contact(a, B['BT-S3-10 Shop'].id); const w = await workOrder(a, B['BT-S3-10 Shop'].id, B['S3-10'].vehicle, ct); const r2 = { id: w.id };
r2.bt = await billTo(a, w.id, B['BT-S3-10 Payer'].id); r2.ap = await approve(a, w.id); r2.inv = await invoiceWO(a, w.id); r2.afterInv = (await view(a, w.id)).status;
if (r2.inv.status < 300) { r2.pay = await payFull(a, w.id); r2.afterPay = (await view(a, w.id)).status; }
const L = (await a.call('/api/work-orders/lines/' + w.id)).j?.data?.collection || [];
for (const l of L) r2.lc = (await a.call('/api/work-orders/lines/change-status', { line_id: l.id || l.line_id, work_order_id: w.id, status: 'complete' })).status;
const c = await a.call('/api/work-orders/change-status', { id: w.id, status: 'complete' }); r2.toComplete = { status: c.status, body: JSON.stringify(c.j).slice(0, 200) };
const v = await view(a, w.id); r2.now = { status: v.status, number: v.display_number, inv: v.invoice_id, invStatus: v.invoice_status, bill: v.bill_to_company_name }; o.route2 = r2;
fs.writeFileSync('seed42.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify({ route1: o.route1, route2: r2 }, null, 1)); process.exit(0);
