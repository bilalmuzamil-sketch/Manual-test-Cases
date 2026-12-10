// seedp3c.mjs — 10 Dec 2026: a fresh Complete work order for "BT-S16-3 Fleet" with NO Bill To ($80.00, one fixed line, tax-exempt customer) for the
// through-the-screen reproduction of the portal defects (the Bill To is then picked ON SCREEN and invoiced on screen by s18.mjs 'tkp-shop'). Record seedP.json 'BT-S16-3c'.
import { session, asset, workOrder, fixedLine, completeLines, view } from './btapi.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedP.json')); const a = await session(); const c = S['BT-S16-3 Fleet'].id;
if (!S['BT-S16-3c']?.done) { const as = await asset(a, c, 'BT-S16-3c Unit'); const id = (await workOrder(a, c, as.vehicle_id, as.contact_id)).id; const o = { id };
  o.line = await fixedLine(a, id, '80'); o.cp = await completeLines(a, id); const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, done: true }); S['BT-S16-3c'] = o;
  fs.writeFileSync('seedP.json', JSON.stringify(S, null, 1)); }
console.log(JSON.stringify(S['BT-S16-3c'])); process.exit(0);
