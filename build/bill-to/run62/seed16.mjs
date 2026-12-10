// seed16.mjs — 10 Dec 2026, Bill To run 62 section 16 (QuickBooks sync) ShopView-side preparation, Fort Worth Fleet Center (linked to the QuickBooks
// sandbox company "QA 1 CA"). The "twin" precondition is made the way the cases describe it: create "<P> Twin Fleet", invoice one self-billed work order for
// it so the sync creates and LINKS a QuickBooks customer of that name, rename the ShopView customer to "<P> Owner" (the link follows the record), then
// create a new, unlinked "<P> Twin Fleet". A "linked" payer = a customer whose own throwaway invoice was synced. The test's own work orders are left
// Complete (the test invoices them on screen). The QuickBooks side cannot be seen without the QA lead's Intuit session; the Unexported report
// (GET /api/bookkeeping/unexported-items) shows a sync that failed. Records seed16.json. Usage: ONLY=296808,… node seed16.mjs
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, setCustomer, view, partSale, contact } from './btapi.mjs'; import fs from 'fs';
const FN = 'seed16.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i)); const a = await session();
const cust = async (k, name) => { if (!S[k]) { const r = await customer(a, name); if (!r.id) throw new Error('customer ' + name + ' ' + r.status); S[k] = { id: r.id, name }; save(); } return S[k].id; };
const job = async (k, custKey, payerKey, invoice) => { if (S[k]?.done) return S[k]; const as = await asset(a, S[custKey].id, k + ' Unit'); const id = (await workOrder(a, S[custKey].id, as.vehicle_id, as.contact_id)).id;
  if (payerKey) await billTo(a, id, S[payerKey].id); await makeComplete(a, id); const o = { id }; if (invoice) o.inv = await invoiceWO(a, id);
  const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id, total: w.total ?? w.total_price, done: true }); S[k] = o; save(); return o; };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
// QuickBooks customer names as ShopView last read them (options sync refreshed first) — the only QuickBooks-side read possible without the Intuit session
const qbCustomers = async () => { await a.call('/api/bookkeeping/integration/options-sync', {}); for (let i = 0; i < 12; i++) { await sleep(5000); const st = (await a.call('/api/bookkeeping/integration/options-sync')).j?.data?.status; if (st !== 'queued' && st !== 'running') break; }
  return ((await a.call('/api/bookkeeping/integration')).j?.data?.options?.customers || []); };
// wait until an invoice has left the Unexported report (= sent) and a QuickBooks customer of the expected name exists (10 Dec trap: renaming BEFORE the send
// made QuickBooks create the customer under the NEW name)
async function waitSent(number, qbName) { for (let i = 0; i < 12; i++) { const L = (await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || []; const x = L.find((y) => y.number === number);
    if (x) { if (i === 0) await a.call(`/api/bookkeeping/unexported-items/${x.id}/retry`, {}); await sleep(10000); continue; }
    const qc = (await qbCustomers()).find((c) => c.name === qbName); if (qc) return { sent: true, qb: qc }; await sleep(10000); }
  return { sent: false }; }
// link a customer to a QuickBooks customer of its own name: invoice one throwaway self-billed work order for it, and wait until it is sent
const link = async (k) => { const o = await job(k + ' link-wo', k, null, true); if (!S[k].qb) { const w = await waitSent(o.number, S[k].name); S[k].qb = w.qb || null; S[k].linkSent = w.sent; save(); } return S[k]; };
// twin: "<P> Twin Fleet" linked, renamed "<P> Owner", then a fresh unlinked "<P> Twin Fleet"
async function twin(P, twinName = `${P} Twin Fleet`) { const kOwner = `${P} Owner`; if (!S[kOwner]) { await cust(kOwner + ' (born twin)', twinName); S[kOwner] = { ...S[kOwner + ' (born twin)'] }; save(); }
  await link(kOwner); if (!S[kOwner].linkSent) throw new Error(`${P}: the throwaway invoice was not sent to QuickBooks - not renaming (would link the wrong name)`); if (!S[kOwner].renamed) { const r = await setCustomer(a, S[kOwner].id, kOwner); S[kOwner].renamed = r?.status ?? r; S[kOwner].name = kOwner; save(); }
  await cust(`${P} Twin`, twinName); return { owner: S[kOwner], twin: S[`${P} Twin`] }; }
const unexported = async () => { const r = await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100'); const L = r.j?.data?.items || r.j?.data?.collection || r.j?.data || []; return { status: r.status, rows: Array.isArray(L) ? L.map((x) => ({ type: x.type || x.entity_type, number: x.number || x.document_number || x.entity_number, customer: x.customer_name || x.customer, reason: x.reason || x.message || x.error })) : JSON.stringify(r.j).slice(0, 400) }; };
// 10 Dec repair of the S17-3 pilot (renamed before the send, so QuickBooks named the customer "BT-S17-3 Owner"): the still-unlinked "BT-S17-3 Twin Fleet" becomes
// the new born twin — linked, then renamed "BT-S17-3 Owner" (the old Owner is renamed "BT-S17-3 Owner old"); a fresh unlinked twin is made and work order BT-S17-3 is billed to it.
if (run('repair3') && !S.repair3) { const old = S['BT-S17-3 Owner']; await setCustomer(a, old.id, 'BT-S17-3 Owner old'); S['BT-S17-3 Owner old'] = { ...old, name: 'BT-S17-3 Owner old' };
  S['BT-S17-3 Owner'] = { ...S['BT-S17-3 Twin'] }; delete S['BT-S17-3 Twin']; save(); await twin('BT-S17-3'); const r = await billTo(a, S['BT-S17-3'].id, S['BT-S17-3 Twin'].id); const w = await view(a, S['BT-S17-3'].id); S['BT-S17-3'].bill_to = w.bill_to_company_name; S.repair3 = { billTo: r?.status ?? r }; save(); }
if (run(296808)) { await cust('BT-S17-3 Fleet', 'BT-S17-3 Fleet'); await twin('BT-S17-3'); await job('BT-S17-3', 'BT-S17-3 Fleet', 'BT-S17-3 Twin', false); }
if (run(296806)) { await cust('BT-S17-1 Fleet', 'BT-S17-1 Fleet'); await cust('BT-S17-1 Payer', 'BT-S17-1 Payer'); await link('BT-S17-1 Payer'); await job('BT-S17-1', 'BT-S17-1 Fleet', 'BT-S17-1 Payer', false); }
if (run('296806ps') && !S['BT-S17-1 PS']?.done) { const ct = await contact(a, S['BT-S17-1 Fleet'].id); const id = (await partSale(a, S['BT-S17-1 Fleet'].id, ct)).id; const o = { id, bt: await billTo(a, id, S['BT-S17-1 Payer'].id), cp: await makeComplete(a, id) };
  const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, done: true }); S['BT-S17-1 PS'] = o; save(); }
if (run(296809)) { await cust('BT-S17-4 Fleet', 'BT-S17-4 Fleet'); for (const n of ['BT-S17-4 Payer', 'BT-S17-4 New Payer']) { await cust(n, n); await link(n); }
  const o = await job('BT-S17-4', 'BT-S17-4 Fleet', 'BT-S17-4 Payer', true); if (!o.sent) { const w = await waitSent(o.number, 'BT-S17-4 Payer'); S['BT-S17-4'].sent = w.sent; save(); } }
if (run(296811)) { await cust('BT-S17-6 Solo', 'BT-S17-6 Solo'); await link('BT-S17-6 Solo'); await job('BT-S17-6', 'BT-S17-6 Solo', null, false); }
if (run(296814)) { await cust('BT-S17-7 Fleet', 'BT-S17-7 Fleet'); await twin('BT-S17-7', 'BT-S17-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest'); await job('BT-S17-7', 'BT-S17-7 Fleet', 'BT-S17-7 Twin', false); }
for (const [i, P] of [[296815, 'BT-S17-9'], [296816, 'BT-S17-10'], [296817, 'BT-S17-11']]) if (run(i)) { await cust(`${P} Fleet`, `${P} Fleet`); await twin(P); }
if (run('probe')) { await new Promise((r) => setTimeout(r, 45000)); }
const U = await unexported(); S.lastUnexported = { at: new Date().toISOString(), ...U, rows: Array.isArray(U.rows) ? U.rows.filter((x) => /BT-S17/.test(JSON.stringify(x))) : U.rows }; save();
console.log(JSON.stringify({ seeded: Object.keys(S).filter((k) => k.startsWith('BT-S17')), unexported: S.lastUnexported }, null, 1).slice(0, 3000)); process.exit(0);
