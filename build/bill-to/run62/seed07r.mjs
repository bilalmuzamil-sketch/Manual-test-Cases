// seed07r.mjs — 11 Dec 2026, Bill To 296716 re-run on build 8cd0422 (QA lead Q13 A): a fresh work order for "BT-S7-28 Old", Complete and ready to
// invoice, billing itself; seed07.json "S7-28" now points at it (the 9 Dec one, already invoiced, is kept as "S7-28-prev"). Usage: node seed07r.mjs
import { session, asset, workOrder, makeComplete, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seed07.json')); const id = S['BT-S7-28 Old'].id;
const as = await asset(a, id, 'S7-28 Unit R'); const w = await workOrder(a, id, as.vehicle_id, as.contact_id); const c = await makeComplete(a, w.id); const v = await view(a, w.id);
if (!S['S7-28-prev']) S['S7-28-prev'] = S['S7-28']; S['S7-28'] = { id: w.id, st: c, number: v.display_number, status: v.status, cust: v.company_name, bill_to: v.bill_to_company_name || null, done: true };
fs.writeFileSync('seed07.json', JSON.stringify(S, null, 1)); console.log(JSON.stringify(S['S7-28'])); process.exit(0);
