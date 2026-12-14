// seedV33.mjs — 14 Dec 2026, Bill To PRD v33 portal tests run on today's portal (QA lead: "Run the five portal tests on today's portal anyway").
// V1 (587673, S16-R3): new payer "BT-S16-10 Payer <sfx>" with NO contacts; work order for "BT-S16-3 Fleet" (its "BT-S16-3 Fleet Contact" is a registered
//   portal contact) billed to it, completed; INVOICE=1 then creates the invoice (the screen's call) and records the time for the mailbox check.
// V2 (587674, S16-R2a): work order for "BT-S16-3 Fleet" billed to "BT-S16-3 Payer" (registered "BT-S16-3 Payer Contact"), $20.00 CHECK deposit with
//   reference "CHK-1611" + memo "ZZ deposit memo 1611" (CreateDepositDialog body), completed and invoiced.
// V3 (587675/587676, S16-E2/E1): "BT-S16-12 Fleet/Payer/New Payer <sfx>", work order Approved billed to the Payer, no deposit.
// App's own calls (btapi.mjs), Fort Worth. Idempotent: seedV33.json.
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, approve, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seedV33.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const P = JSON.parse(fs.readFileSync('seedP.json', 'utf8')); const sfx = S.sfx || (S.sfx = String(Date.now() % 10000)); save();
const C = async (k, name) => { if (!S[k]) { const r = await customer(a, name); S[k] = { name, id: r.id, st: r.status }; save(); } return S[k]; };
const W = async (k, custId, unit, payerId) => { if (S[k]?.id) return S[k]; const as = await asset(a, custId, unit); const id = (await workOrder(a, custId, as.vehicle_id, as.contact_id)).id; const o = { id }; if (payerId) o.bt = await billTo(a, id, payerId); S[k] = o; save(); return o; };
const only = (process.env.ONLY || 'V1,V2,V3').split(',');
if (only.includes('V1')) { const p = await C('V1payer', `BT-S16-10 Payer ${sfx}`); const w = await W('V1', P['BT-S16-3 Fleet'].id, 'BT-S16-10 Unit', p.id); if (!w.cp) { w.cp = await makeComplete(a, w.id); save(); }
  if (process.env.INVOICE && !w.inv) { w.invAt = new Date().toISOString(); w.inv = await invoiceWO(a, w.id); save(); } const v = await view(a, w.id); Object.assign(w, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name }); save(); }
if (only.includes('V2')) { const w = await W('V2', P['BT-S16-3 Fleet'].id, 'BT-S16-11 Unit', P['BT-S16-3 Payer'].id);
  if (!w.dep) { const r = await a.call('/api/deposits', { workOrderId: w.id, amount: 20, paymentMethod: 'CHECK', depositDate: new Date().toISOString(), referenceNumber: 'CHK-1611', memo: 'ZZ deposit memo 1611' }); w.dep = { status: r.status, id: r.j?.data?.id || r.j?.data?.deposit_id }; save(); }
  if (!w.cp) { w.cp = await makeComplete(a, w.id); save(); } if (!w.inv) { w.inv = await invoiceWO(a, w.id); save(); } const v = await view(a, w.id); Object.assign(w, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name }); save(); }
if (only.includes('V3')) { const f = await C('V3fleet', `BT-S16-12 Fleet ${sfx}`); const p = await C('V3payer', `BT-S16-12 Payer ${sfx}`); await C('V3new', `BT-S16-12 New Payer ${sfx}`);
  const w = await W('V3', f.id, 'BT-S16-12 Unit', p.id); if (!w.ap) { w.ap = await approve(a, w.id); save(); } const v = await view(a, w.id); Object.assign(w, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name }); save(); }
for (const K of only.filter((x) => /^V3[b-z]$/.test(x))) { const w = await W(K, S.V3fleet.id, 'BT-S16-12 Unit ' + K, S.V3payer.id); if (!w.ap) { w.ap = await approve(a, w.id); save(); } const v = await view(a, w.id); Object.assign(w, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name }); save(); } // 14 Dec: V3 got DEP-5098 from a probe (the simulated reader charges on "Send to Terminal")
console.log(JSON.stringify(S, null, 0).slice(0, 1500));
