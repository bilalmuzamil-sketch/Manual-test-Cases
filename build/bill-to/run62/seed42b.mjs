// seed42b.mjs — 10 Dec 2026, Bill To 296631: set the paid work order made by seed42.mjs back to COMPLETE (Chris Ward's "old data": Complete work order,
// invoice Paid), sending the same body the app's status flow sends (useWorkOrderStatusFlow: id, status, work_order_part_cost, work_order_labour_cost,
// work_order_lines = the lines list as loaded). Without the lines the server answers 409 "Someone else just changed this work order".
import { session, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const o = JSON.parse(fs.readFileSync('seed42.json')); const v = await view(a, o.id);
const L = (await a.call('/api/work-orders/lines/' + o.id)).j?.data?.collection || [];
const body = { id: o.id, status: process.env.ST || 'complete', work_order_part_cost: v.work_order_part_cost ?? v.workOrderPartCost ?? '0.00', work_order_labour_cost: v.work_order_labour_cost ?? v.workOrderLabourCost ?? '150.00', work_order_lines: L };
const r = await a.call('/api/work-orders/change-status', body); o.toComplete2 = { status: r.status, body: JSON.stringify(r.j).slice(0, 300), lines: L.length };
const w = await view(a, o.id); o.now2 = { status: w.status, inv: w.invoice_id, invStatus: w.invoice_status, bal: w.invoice_balance, bill: w.bill_to_company_name, number: w.display_number };
fs.writeFileSync('seed42.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify({ toComplete2: o.toComplete2, now2: o.now2 }, null, 1)); process.exit(0);
