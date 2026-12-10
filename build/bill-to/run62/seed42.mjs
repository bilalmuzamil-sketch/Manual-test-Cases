// seed42.mjs — 10 Dec 2026, Bill To 296631 (Chris Ward, question 42): make the "old data" shape Chris describes — a work order that is COMPLETE while
// its invoice is Paid (as before Create Invoice marked work orders Invoiced): BT-S3-10 Shop's job on "BT-S3-10 Unit", Bill To "BT-S3-10 Payer",
// completed, invoiced, paid in full, then set back to Complete with the work order status call. Records seed42.json. Usage: node seed42.mjs
import { session, workOrder, billTo, makeComplete, invoiceWO, payFull, view, contact } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const B = JSON.parse(fs.readFileSync('seed03b.json')); const o = { at: new Date().toISOString() };
const ct = await contact(a, B['BT-S3-10 Shop'].id); const w = await workOrder(a, B['BT-S3-10 Shop'].id, B['S3-10'].vehicle, ct); o.id = w.id;
o.bt = await billTo(a, o.id, B['BT-S3-10 Payer'].id); o.c = await makeComplete(a, o.id); o.inv = await invoiceWO(a, o.id); o.pay = await payFull(a, o.id);
let v = await view(a, o.id); o.afterPay = { status: v.status, number: v.display_number, bill: v.bill_to_company_name, inv: v.invoice_id };
const cs = await a.call('/api/work-orders/change-status', { id: o.id, status: 'complete' }); o.toComplete = { status: cs.status, body: JSON.stringify(cs.j).slice(0, 300) };
v = await view(a, o.id); o.now = { status: v.status, inv: v.invoice_id, invStatus: v.invoice_status, bal: v.invoice_balance, bill: v.bill_to_company_name };
fs.writeFileSync('seed42.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); process.exit(0);
