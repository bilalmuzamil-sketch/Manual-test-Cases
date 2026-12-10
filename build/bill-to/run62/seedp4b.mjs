// seedp4b.mjs — 10 Dec 2026: a second fresh Approved work order for "BT-S16-4 Fleet" billed to "BT-S16-4 Payer" with no deposit (296804 reproduced a second
// time before any ticket, genuine_gate C5). Record seedP.json 'BT-S16-4b'. Same calls as seedP (btapi approve).
import { session, asset, workOrder, billTo, approve, view } from './btapi.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedP.json')); const a = await session(); const k = process.env.K || 'BT-S16-4b';
if (!S[k]?.done) { const as = await asset(a, S['BT-S16-4 Fleet'].id, k + ' Unit'); const id = (await workOrder(a, S['BT-S16-4 Fleet'].id, as.vehicle_id, as.contact_id)).id; const o = { id };
  o.bt = await billTo(a, id, S['BT-S16-4 Payer'].id); o.ap = await approve(a, id); const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, done: true }); S[k] = o; fs.writeFileSync('seedP.json', JSON.stringify(S, null, 1)); }
console.log(JSON.stringify(S[k])); process.exit(0);
