// seedD90.mjs — 10 Dec 2026, test 396674 (batch invoice keeps province + postal code on one line): at Fort Worth Fleet Center, "BT-D-90 Customer" with the long
// British Columbia address and asset "BT-D-90 Unit", "BT-D-90 Payer" with the long California address, work order BT-D-90 with Bill To = payer, complete,
// invoiced and unpaid (all through the app's own calls, Rule 14). Idempotent: seedD90.json. The batch print itself is done on screen (s19.mjs ONLY=396674).
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, view } from './btapi.mjs'; import fs from 'fs';
const FN = 'seedD90.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const CUST = { address_1: '8237 Brittney Divide Industrial Park Access Road', city: 'Port Peterchester Heights North', state_or_province: 'British Columbia', postal_code: 'P5H 7C4', country_code: 'CA' };
const PAY = { address_1: '4100 South Lake Tahoe Boulevard Building C', city: 'South Lake Tahoe Junction Crossing', state_or_province: 'California', postal_code: '96150-1234', country_code: 'US' };
const a = await session();
for (const [nm, ad] of [['BT-D-90 Customer', CUST], ['BT-D-90 Payer', PAY]]) { if (!S[nm]) { const c = await customer(a, nm, null, ad); S[nm] = { id: c.id, st: c.status }; save(); } const g = await a.call('/api/customers/' + S[nm].id); S[nm].addr = JSON.stringify(g.j).match(/"address_1":"[^"]*"|"city":"[^"]*"|"state_or_province":"[^"]*"|"postal_code":"[^"]*"|"country_code":"[^"]*"/g); save(); }
if (!S['BT-D-90']?.done) { const o = {}; const as = await asset(a, S['BT-D-90 Customer'].id, 'BT-D-90 Unit'); o.id = (await workOrder(a, S['BT-D-90 Customer'].id, as.vehicle_id, as.contact_id)).id; save();
  o.bt = await billTo(a, o.id, S['BT-D-90 Payer'].id); o.st = await makeComplete(a, o.id); o.inv = await invoiceWO(a, o.id); const w = await view(a, o.id);
  Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id || w.invoice?.id, done: true }); S['BT-D-90'] = o; save(); }
console.log(JSON.stringify(S, null, 1).slice(0, 1800)); process.exit(0);
