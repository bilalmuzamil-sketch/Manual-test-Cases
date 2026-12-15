// one-off seed (15 Dec 2026): fresh "BT-S16-4" work order for the SV-14105 retest — kept in run62/seedP.json under BT-S16-4r
import { session, asset, workOrder, billTo, approve, view } from '/home/user/Manual-test-Cases/build/bill-to/run62/btapi.mjs'; import fs from 'fs';
const FN = '/home/user/Manual-test-Cases/build/bill-to/run62/seedP.json'; const S = JSON.parse(fs.readFileSync(FN, 'utf8')); const k = process.argv[2] || 'BT-S16-4r';
if (!S[k]) { const a = await session(); const as = await asset(a, S['BT-S16-4 Fleet'].id, 'BT-S16-4 Unit ' + k.slice(-2)); const id = (await workOrder(a, S['BT-S16-4 Fleet'].id, as.vehicle_id, as.contact_id)).id;
  const bt = await billTo(a, id, S['BT-S16-4 Payer'].id); const ap = await approve(a, id); const v = await view(a, id); S[k] = { id, number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, bt, ap }; fs.writeFileSync(FN, JSON.stringify(S, null, 1)); }
console.log(JSON.stringify(S[k]));
