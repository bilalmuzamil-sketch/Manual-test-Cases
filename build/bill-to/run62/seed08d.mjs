// seed08d.mjs — 10 Dec 2026, 309184 (BT-S8-22, modern) / 309185 (BT-S8-23, legacy): at the new locations "BT-S8-22 Coast" / "BT-S8-23 Coast" (p62_loc.mjs, custom Remit To
// "Port Peterchester Heights North", British Columbia, V8W 1N6): customer with the long BC address, payer with the long California address, asset, work order made with a
// session ON that location (x-location-id, L-seed08c), Bill To = payer, lines complete. Invoicing is done on screen (s08c_inv.mjs). Idempotent: seed08d.json.
import { session, customer, setCustomer, asset, workOrder, billTo, makeComplete, view } from './btapi.mjs'; import fs from 'fs';
const FN = 'seed08d.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const LOCS = Object.fromEntries(['22', '23'].map((n) => [n, JSON.parse(fs.readFileSync(`p62/BT-S8-${n}-Coast.json`)).readBack.id]));
const CUST = { address_1: '8237 Brittney Divide Industrial Park Access Road', city: 'Port Peterchester Heights North', state_or_province: 'British Columbia', postal_code: 'P5H 7C4', country_code: 'CA' };
const PAY = { address_1: '4100 South Lake Tahoe Boulevard Building C', city: 'South Lake Tahoe Junction Crossing', state_or_province: 'California', postal_code: '96150-1234', country_code: 'US' };
for (const n of ['22', '23']) { const k = `BT-S8-${n}`; if (S[k]?.done) { console.log(k, 'done', S[k].number); continue; } const a = await session('admin', LOCS[n]); const o = { loc: LOCS[n] };
  for (const [nm, ad] of [[`${k} Customer`, CUST], [`${k} Payer`, PAY]]) { if (!S[nm]) { const c = await customer(a, nm, null, ad); S[nm] = { id: c.id, st: c.status }; save(); } const g = await a.call('/api/customers/' + S[nm].id); S[nm].addr = JSON.stringify(g.j).match(/"address_1":"[^"]*"|"city":"[^"]*"|"state_or_province":"[^"]*"|"postal_code":"[^"]*"/g); }
  const as = await asset(a, S[`${k} Customer`].id, `${k} Unit`); o.id = (await workOrder(a, S[`${k} Customer`].id, as.vehicle_id, as.contact_id, LOCS[n])).id; o.bt = await billTo(a, o.id, S[`${k} Payer`].id); o.st = await makeComplete(a, o.id);
  const w = await view(a, o.id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, wp: w.workplace_id, done: true }); S[k] = o; save(); console.log(k, o.number, o.status, o.bill_to, o.wp === LOCS[n] ? 'at Coast' : 'WRONG LOC ' + o.wp); }
console.log(JSON.stringify({ c22: S['BT-S8-22 Customer']?.addr, p22: S['BT-S8-22 Payer']?.addr })); process.exit(0);
