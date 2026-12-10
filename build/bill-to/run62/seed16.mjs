// seed16.mjs — 10 Dec 2026, Bill To run 62 section 16 (QuickBooks sync) ShopView-side preparation, Fort Worth Fleet Center (linked to the QuickBooks
// sandbox company "QA 1 CA"). The "twin" precondition is made the way the cases describe it: create "<P> Twin Fleet", invoice one self-billed work order for
// it so the sync creates and LINKS a QuickBooks customer of that name, rename the ShopView customer to "<P> Owner" (the link follows the record), then
// create a new, unlinked "<P> Twin Fleet". A "linked" payer = a customer whose own throwaway invoice was synced. The test's own work orders are left
// Complete (the test invoices them on screen). The QuickBooks side cannot be seen without the QA lead's Intuit session; the Unexported report
// (GET /api/bookkeeping/unexported-items) shows a sync that failed. Records seed16.json. Usage: ONLY=296808,… node seed16.mjs
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, setCustomer, view, partSale, contact, EXEMPT, fixedLine, completeLines, invoiceExact, payFull, reverseInvoice } from './btapi.mjs'; import fs from 'fs';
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
// exact-amount jobs (296815/296816/296817, recipe L0627): both the work customer and the Bill To are tax Exempt with no shop supplies; one "Fixed Line Total" line
const exempt = async (k) => { if (!S[k].exempt) { S[k].exempt = (await setCustomer(a, S[k].id, S[k].name, { shop_supplies_charge: 0 }, EXEMPT)).status; save(); } };
const fixedJob = async (k, custKey, payerKey, amt, invoice) => { if (S[k]?.done) return S[k]; const as = await asset(a, S[custKey].id, k + ' Unit'); const id = (await workOrder(a, S[custKey].id, as.vehicle_id, as.contact_id)).id;
  const o = { id }; if (payerKey) o.bt = await billTo(a, id, S[payerKey].id); o.line = await fixedLine(a, id, amt); o.cp = await completeLines(a, id); if (invoice) o.inv = await invoiceExact(a, id, amt);
  const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id, total: w.total ?? w.total_price, balance: w.invoice_balance, acct: w.customer_account_id, done: true }); S[k] = o; save(); return o; };
if (run('ex9')) { for (const k of ['BT-S17-9 Fleet', 'BT-S17-9 Twin']) await exempt(k); await fixedJob('BT-S17-9', 'BT-S17-9 Fleet', 'BT-S17-9 Twin', '100', false); }
if (run('ex10')) { for (const k of ['BT-S17-10 Fleet', 'BT-S17-10 Twin']) await exempt(k); await fixedJob('BT-S17-10-1', 'BT-S17-10 Fleet', 'BT-S17-10 Twin', '100', true); await fixedJob('BT-S17-10-2', 'BT-S17-10 Twin', null, '80', true); }
if (run('ex11')) { for (const k of ['BT-S17-11 Fleet', 'BT-S17-11 Twin']) await exempt(k); const o = await fixedJob('BT-S17-11', 'BT-S17-11 Fleet', 'BT-S17-11 Twin', '100', true); if (!o.pay) { o.pay = await payFull(a, o.id); save(); } }
if (run(296807)) { await cust('BT-S17-2 Fleet', 'BT-S17-2 Fleet'); await cust('BT-S17-2 Payer', 'BT-S17-2 Payer'); await job('BT-S17-2-1', 'BT-S17-2 Fleet', 'BT-S17-2 Payer', false); await job('BT-S17-2-2', 'BT-S17-2 Payer', null, false); }
// 10 Dec 2026 TWIN FIX. Renaming a linked ShopView customer ALSO renames its QuickBooks customer (seen: 100000901 "BT-S17-3 Owner", 100000252 "BT-S17-3 Owner old"),
// so the cases' recipe left no QuickBooks customer with the twin's name, and the first invoices made a NEW QuickBooks "<P> Twin Fleet" for the twin itself.
// Fix, part 1 (ShopView): the spoiled twin is renamed "<P> Twin Fleet old" (its QuickBooks customer follows), a fresh unlinked "<P> Twin Fleet" is made, the
// test jobs are moved to it (an invoice not yet in QuickBooks is reversed first). Part 2 (QuickBooks, qbfix.mjs): the Owner's QuickBooks customer is renamed
// "<P> Twin Fleet" IN QUICKBOOKS. Part 3 (twinfix2): the jobs that must already be invoiced are invoiced after that.
if (run('twinfix') && !S.twinfix) { const o = {};
  for (const P of ['BT-S17-3', 'BT-S17-10', 'BT-S17-11']) { const old = S[`${P} Twin`]; const ex = P !== 'BT-S17-3';
    o[P + ' old'] = (await setCustomer(a, old.id, `${P} Twin Fleet old`, ex ? { shop_supplies_charge: 0 } : {}, ex ? EXEMPT : null)).status; S[`${P} Twin old`] = { ...old, name: `${P} Twin Fleet old` }; delete S[`${P} Twin`]; save();
    await cust(`${P} Twin`, `${P} Twin Fleet`); if (ex) await exempt(`${P} Twin`); }
  const w3 = await view(a, S['BT-S17-3'].id); if (w3.invoice_id) o.rev3 = await reverseInvoice(a, w3.invoice_id); o.bt3 = await billTo(a, S['BT-S17-3'].id, S['BT-S17-3 Twin'].id);
  const w101 = await view(a, S['BT-S17-10-1'].id); if (w101.invoice_id) o.rev101 = await reverseInvoice(a, w101.invoice_id); o.bt101 = await billTo(a, S['BT-S17-10-1'].id, S['BT-S17-10 Twin'].id);
  S['BT-S17-10-2 old'] = S['BT-S17-10-2']; delete S['BT-S17-10-2']; S['BT-S17-11 old'] = S['BT-S17-11']; delete S['BT-S17-11'];
  for (const k of ['BT-S17-3', 'BT-S17-10-1']) { const w = await view(a, S[k].id); Object.assign(S[k], { status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id }); }
  S.twinfix = o; save(); }
if (run('twinfix2') && !S.twinfix2) { const o = {}; const w = await view(a, S['BT-S17-10-1'].id); if (!w.invoice_id) o.inv101 = await invoiceExact(a, S['BT-S17-10-1'].id, '100');
  await fixedJob('BT-S17-10-2', 'BT-S17-10 Twin', null, '80', true); const j = await fixedJob('BT-S17-11', 'BT-S17-11 Fleet', 'BT-S17-11 Twin', '100', true); await sleep(45000); if (!j.pay) { j.pay = await payFull(a, j.id); save(); }
  const v = await view(a, S['BT-S17-10-1'].id); Object.assign(S['BT-S17-10-1'], { status: v.status, invoice_id: v.invoice_id, bill_to: v.bill_to_company_name }); S.twinfix2 = o; save(); }
// 10 Dec 2026 re-runs after the s16 row-matching slip (Mark As Exported hit the waiting PAYMENT row of S12289-20285): 296815 goes back to Complete (its invoice
// reversed, its held row cleared); 296817 gets a fresh $100 job billed to the twin, invoiced and paid, the spoiled invoice row is cleared.
const clearRows = async (num) => { const L = (await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || []; const o = [];
  for (const x of L) if (x.number === num || (x.errorMessage || '').includes(num)) o.push([x.type, (await a.call(`/api/bookkeeping/unexported-items/${x.id}/mark-done`, {})).status]); return o; };
if (run('fix815')) { const w = await view(a, S['BT-S17-9'].id); const o = {}; if (w.invoice_id) { o.balance = w.invoice_balance; o.rev = await reverseInvoice(a, w.invoice_id); } if (!w.invoice_id || o.rev < 300) o.cleared = await clearRows(S['BT-S17-9'].number); /* 10 Dec: a PAID invoice cannot be reversed (400) - then leave its rows; use new815 */
  const v = await view(a, S['BT-S17-9'].id); Object.assign(S['BT-S17-9'], { status: v.status, invoice_id: v.invoice_id }); S.fix815 = o; save(); console.log('fix815', JSON.stringify(o), v.status); }
if (run('fix817') && !S.fix817) { const o = { cleared: await clearRows(S['BT-S17-11'].number) }; S['BT-S17-11 old2'] = S['BT-S17-11']; delete S['BT-S17-11'];
  const j = await fixedJob('BT-S17-11', 'BT-S17-11 Fleet', 'BT-S17-11 Twin', '100', true); await sleep(45000); j.pay = await payFull(a, j.id); S.fix817 = o; save(); console.log('fix817', JSON.stringify(o), j.number, JSON.stringify(j.pay)); }
// a fresh $100 job for 296815 when the old one was already paid (the old one is kept as 'BT-S17-9 old')
if (run('new815')) { S['BT-S17-9 old'] = S['BT-S17-9']; delete S['BT-S17-9']; const j = await fixedJob('BT-S17-9', 'BT-S17-9 Fleet', 'BT-S17-9 Twin', '100', false); console.log('new815', j.number, j.status, j.bill_to, j.balance); }
// 296812 (10 Dec): the twin made with the cases' steps (ShopView side); the Owner's QuickBooks customer is then renamed back to "BT-S17-8 Twin Fleet" IN QuickBooks (qbfix.mjs IDS=)
if (run(296812)) { await cust('BT-S17-8 Fleet', 'BT-S17-8 Fleet'); const t = await twin('BT-S17-8'); await exempt('BT-S17-8 Twin');
  await job('BT-S17-8-1', 'BT-S17-8 Fleet', 'BT-S17-8 Twin', false); await fixedJob('BT-S17-8-2', 'BT-S17-8 Twin', null, '80', false); console.log('s812', JSON.stringify({ owner: S['BT-S17-8 Owner'], twin: t.twin, j1: S['BT-S17-8-1'].number, j2: S['BT-S17-8-2'].number })); }
if (run('qbnames')) { S.qbnames = (await qbCustomers()).filter((c) => /BT-S17/.test(c.name)); save(); console.log(JSON.stringify(S.qbnames)); }
if (run('probe')) { await new Promise((r) => setTimeout(r, 45000)); }
const U = await unexported(); S.lastUnexported = { at: new Date().toISOString(), ...U, rows: Array.isArray(U.rows) ? U.rows.filter((x) => /BT-S17/.test(JSON.stringify(x))) : U.rows }; save();
console.log(JSON.stringify({ seeded: Object.keys(S).filter((k) => k.startsWith('BT-S17')), unexported: S.lastUnexported }, null, 1).slice(0, 3000)); process.exit(0);
