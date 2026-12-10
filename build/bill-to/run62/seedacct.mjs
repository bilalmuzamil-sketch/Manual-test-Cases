// seedacct.mjs — 10 Dec 2026, Bill To run 62 section 17 (AccountingHub, switched on for the organization by the developer 10 Dec 13:03 UTC) records at Fort Worth
// Fleet Center: exact-amount jobs (work customer and Bill To tax Exempt + no shop supplies, one fixed line, L0627). Jobs whose set-up says "invoiced and already in
// AccountingHub" are invoiced ONLY with INVOICE=1 after AccountingHub's Go Live. Records seedA.json. Usage: [INVOICE=1] node seedacct.mjs
import { session, customer, asset, workOrder, billTo, setCustomer, EXEMPT, fixedLine, completeLines, invoiceExact, view, deposit } from './btapi.mjs'; import fs from 'fs';
const FN = 'seedA.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1)); const a = await session();
const cust = async (name) => { if (!S[name]) { const r = await customer(a, name); S[name] = { id: r.id, name }; S[name].exempt = (await setCustomer(a, r.id, name, { shop_supplies_charge: 0 }, EXEMPT)).status; save(); } return S[name]; };
const job = async (k, c, payer, amt) => { if (S[k]?.done) return S[k]; const as = await asset(a, S[c].id, k + ' Unit'); const id = (await workOrder(a, S[c].id, as.vehicle_id, as.contact_id)).id; const o = { id };
  if (payer) o.bt = await billTo(a, id, S[payer].id); o.line = await fixedLine(a, id, amt); o.cp = await completeLines(a, id); const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, done: true }); S[k] = o; save(); return o; };
for (const n of ['BT-S18-4 Solo', 'BT-S18-1 Fleet', 'BT-S18-1 Payer', 'BT-S18-2 Fleet', 'BT-S18-2 Payer', 'BT-S18-2 New Payer', 'BT-S18-3 Fleet', 'BT-S18-3 Payer', 'BT-S18-5 Fleet', 'BT-S18-5 Payer']) await cust(n);
await job('BT-S18-4', 'BT-S18-4 Solo', null, '90'); await job('BT-S18-1', 'BT-S18-1 Fleet', 'BT-S18-1 Payer', '210'); await job('BT-S18-2', 'BT-S18-2 Fleet', 'BT-S18-2 Payer', '210');
await job('BT-S18-3', 'BT-S18-3 Fleet', 'BT-S18-3 Payer', '210'); await job('BT-S18-5', 'BT-S18-5 Fleet', 'BT-S18-5 Payer', '100');
if (process.env.INVOICE) { for (const k of ['BT-S18-2', 'BT-S18-5']) if (!S[k].inv) { S[k].inv = await invoiceExact(a, S[k].id, k === 'BT-S18-2' ? '210' : '100'); save(); }
  if (!S['BT-S18-3'].dep) { S['BT-S18-3'].dep = await deposit(a, S['BT-S18-3'].id, 50); save(); } }
for (const k of ['BT-S18-4', 'BT-S18-1', 'BT-S18-2', 'BT-S18-3', 'BT-S18-5']) { const w = await view(a, S[k].id); S[k].status = w.status; S[k].invoice_id = w.invoice_id; } save();
console.log(JSON.stringify(Object.fromEntries(['BT-S18-4', 'BT-S18-1', 'BT-S18-2', 'BT-S18-3', 'BT-S18-5'].map((k) => [k, [S[k].number, S[k].status, S[k].bill_to]])))); process.exit(0);
