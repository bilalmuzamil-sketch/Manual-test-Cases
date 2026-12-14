// seedT.mjs — 14 Dec 2026, Bill To PRD v33 S7-R3 test (pricing tier follows the customer, never the Bill To): customers "BT-S7-3 Work" (stays on the
// Default tier) and "BT-S7-3 Payer" (to be put on tier "BT-S7-3 Tier ZZAUTOTEST", General Matrix 10% markup vs Default 300% for $0–$10 cost),
// plus an Open work order for BT-S7-3 Work billed to itself. Built with the app's own calls (btapi.mjs). Idempotent: seedT.json.
import { session, customer, asset, workOrder, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seedT.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const sfx = S.sfx || (S.sfx = String(Date.now() % 10000)); save();
for (const n of ['Work', 'Payer']) { const k = `BT-S7-3 ${n} ${sfx}`; if (!S[n]) { const r = await customer(a, k); S[n] = { name: k, id: r.id, st: r.status }; save(); } }
if (!S.wo) { const as = await asset(a, S.Work.id, 'BT-S7-3 Unit'); const w = await workOrder(a, S.Work.id, as.vehicle_id, as.contact_id); const v = await view(a, w.id); S.wo = { id: w.id, number: v.display_number, bill_to: v.bill_to_company_name }; save(); }
if (!S.payerWo) { const as = await asset(a, S.Payer.id, 'BT-S7-3 Payer Unit'); const w = await workOrder(a, S.Payer.id, as.vehicle_id, as.contact_id); const v = await view(a, w.id); S.payerWo = { id: w.id, number: v.display_number }; save(); }
console.log(JSON.stringify(S));
