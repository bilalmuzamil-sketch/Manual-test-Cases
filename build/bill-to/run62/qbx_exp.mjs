// qbx_exp.mjs — 10 Dec 2026, Bill To section 16 root-cause experiment for the "System Failure Error: {0}." on the Unexported report (Rule 140 before any judgement):
// E1 = a work order billed to a NEW payer that has no QuickBooks customer yet (QuickBooks must create one). E2 = the same, but self-billed (control).
// Records qbx_exp.json. Usage: node qbx_exp.mjs | ONLY_SELF=1 OUT=qbx_exp2.json node qbx_exp.mjs (the self-billed control only, a 2nd time)
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, view } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const T = new Date().toISOString().slice(11, 16).replace(':', ''); const R = { tag: T }; const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const mk = async (n) => (await customer(a, n)).id;
const job = async (cid, payer) => { const as = await asset(a, cid, 'ZZQBX Unit'); const id = (await workOrder(a, cid, as.vehicle_id, as.contact_id)).id; if (payer) await billTo(a, id, payer); await makeComplete(a, id); const inv = await invoiceWO(a, id); const v = await view(a, id); return { id, inv: inv.status, number: v.display_number, bill_to: v.bill_to_company_name }; };
const f1 = await mk(`ZZQBX${T} Fleet`), p1 = await mk(`ZZQBX${T} Payer`), s2 = await mk(`ZZQBX${T} Self`);
if (!process.env.ONLY_SELF) R.E1 = await job(f1, p1); R.E2 = await job(s2, null); fs.writeFileSync('qbx_exp.json', JSON.stringify(R, null, 1));
await sleep(90000); const L = (await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || [];
for (const k of ['E1', 'E2'].filter((k) => R[k])) { const x = L.find((y) => y.number === R[k].number); R[k].held = x ? x.errorMessage : null; }
await a.call('/api/bookkeeping/integration/options-sync', {}); await sleep(30000); const C = (await a.call('/api/bookkeeping/integration')).j?.data?.options?.customers || [];
R.qbCustomers = C.filter((c) => (c.name || '').includes('ZZQBX' + T)); fs.writeFileSync(process.env.OUT || 'qbx_exp.json', JSON.stringify(R, null, 1)); console.log(JSON.stringify(R, null, 1)); process.exit(0);
