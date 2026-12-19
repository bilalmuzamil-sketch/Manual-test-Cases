// seed_final.mjs — 19 Dec 2026 FINAL PASS copy of seed_stg.mjs (names BT-F19-…, records seed_final.json; sed-made, logic unchanged). Original: seed_stg.mjs — 17 Dec 2026, Bill To run 62 QuickBooks tests (section 16) on STAGING at "Staging Heavy Duty - 9919" (linked to the QuickBooks sandbox
// company "STAGING Canada"). The Staging twin of run62/seed16.mjs + qbfix.mjs (QA site, 10 Dec), with the lessons of that run built in:
//  • every customer is tax Exempt with no shop supplies, so every amount is exact and invoices made behind the screen match (L0804 recipe);
//  • a "linked" customer = one whose own throwaway self-billed invoice reached QuickBooks (the sync made + linked the QuickBooks customer of its name);
//    the FIRST send that must create a QuickBooks customer fails once with "System Failure Error: {0}." (L0805, SV-14103) — waitSent presses Export
//    (the report's retry call) again, up to 4 times, and only then believes the link;
//  • "name twin" (L0804): born twin "<P> Twin Fleet" linked → renamed in ShopView to "<P> Owner" (QuickBooks follows) → renamed back IN QUICKBOOKS to
//    "<P> Twin Fleet" (qbread renameCustomer, by the QuickBooks id read from the options sync) → a NEW, unlinked ShopView "<P> Twin Fleet".
// Phases: PHASE=1 (API: customers, links, Owner renames) · PHASE=2 (QuickBooks browser: twin renames back + new QuickBooks "BT-F19-2 Payer") ·
// PHASE=3 (API: new twins + the tests' own jobs, the invoiced/paid ones made here). Records seed_final.json (ids/numbers only, nothing secret).
// 🔴 One admin quick-login at a time (L0884): never run next to the browser runner. QuickBooks pictures → /tmp/claude-0/finalqb/seedqb (never committed).
import { session, customer, asset, workOrder, billTo, makeComplete, setCustomer, view, partSale, contact, EXEMPT, fixedLine, completeLines, invoiceExact, payFull } from './btapi_stg.mjs';
import fs from 'fs';
const FN = new URL('./seed_final.json', import.meta.url).pathname; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const PHASE = process.env.PHASE || '1'; const sleep = (ms) => new Promise((r) => setTimeout(r, ms)); const log = (...x) => console.log(new Date().toISOString().slice(11, 19), ...x);
const LONG = 'BT-F19-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest';
const TWINS = [['BT-F19-3', 'BT-F19-3 Twin Fleet'], ['BT-F19-7', LONG], ['BT-F19-8', 'BT-F19-8 Twin Fleet'], ['BT-F19-9', 'BT-F19-9 Twin Fleet'], ['BT-F19-10', 'BT-F19-10 Twin Fleet'], ['BT-F19-11', 'BT-F19-11 Twin Fleet']];
const LINKED = ['BT-F19-1 Payer', 'BT-F19-4 Payer', 'BT-F19-4 New Payer', 'BT-F19-6 Solo'];
const PLAIN = ['BT-F19-1 Fleet', 'BT-F19-2 Fleet', 'BT-F19-2 Payer', 'BT-F19-3 Fleet', 'BT-F19-4 Fleet', 'BT-F19-7 Fleet', 'BT-F19-8 Fleet', 'BT-F19-9 Fleet', 'BT-F19-10 Fleet', 'BT-F19-11 Fleet'];

if (PHASE === '2') { // ---- QuickBooks side (no ShopView sign-in) ----
  const { qb } = await import('../../qbread.mjs'); const OUT = '/tmp/claude-0/finalqb/seedqb'; fs.mkdirSync(OUT, { recursive: true });
  const Q = await qb(OUT, 'STAGING Canada', process.env.QBWHICH || 'stg-1217'); const st = await Q.start(); log('QuickBooks', st.cid, st.url.replace(/\?.*/, ''));
  if (st.cid !== '9341456794918254' || /accounts\.intuit|sign-in/i.test(st.url)) throw new Error('not in STAGING Canada / signed out — stop');
  S.qbfix = S.qbfix || {};
  for (const [P, twinName] of TWINS) { const o = S[`${P} Owner`]; if (!o?.qb?.id) { log(P, 'no QuickBooks id for the Owner - skipped'); continue; } if (S.qbfix[P]?.shown) continue;
    try { const r = await Q.renameCustomer(o.qb.id, twinName); S.qbfix[P] = { id: o.qb.id, name: twinName, shown: r.shown, at: new Date().toISOString() }; } catch (e) { S.qbfix[P] = { id: o.qb.id, err: String(e).slice(0, 200) }; } save(); log(P, JSON.stringify(S.qbfix[P])); }
  if (!S.qbfix['BT-F19-2 Payer']?.id) { try { S.qbfix['BT-F19-2 Payer'] = await Q.newCustomer('BT-F19-2 Payer'); } catch (e) { S.qbfix['BT-F19-2 Payer'] = { err: String(e).slice(0, 200) }; } save(); log('new QB BT-F19-2 Payer', JSON.stringify(S.qbfix['BT-F19-2 Payer'])); }
  await Q.close(); process.exit(0);
}

const a = await session();
const qbCustomers = async () => { await a.call('/api/bookkeeping/integration/options-sync', {}); for (let i = 0; i < 24; i++) { await sleep(5000); const st = (await a.call('/api/bookkeeping/integration')).j?.data?.optionsSync?.status; if (st === 'idle' || st === 'complete' || st === 'failed') break; }
  return ((await a.call('/api/bookkeeping/integration')).j?.data?.options?.customers || []); };
const uxRows = async (num) => ((await a.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || []).filter((y) => y.number === num || (y.errorMessage || '').includes(num));
// sent = the invoice left the Unexported report AND QuickBooks has a customer of that name. A "System Failure" row is exported again (≤4 times, L0805).
async function waitSent(number, qbName, tries = 30) { const seen = []; let retried = 0;
  for (let i = 0; i < tries; i++) { const rows = (await uxRows(number)).filter((y) => y.number === number);
    if (rows.length) { const r = rows[0]; if (!seen.includes(r.errorMessage)) seen.push(r.errorMessage); if (/System Failure/i.test(r.errorMessage || '') && retried < 4) { retried++; log(number, 'retry (System Failure)', (await a.call(`/api/bookkeeping/unexported-items/${r.id}/retry`, {})).status); } else if (!/System Failure/i.test(r.errorMessage || '') && i > 3) return { sent: false, reason: r.errorMessage, seen }; await sleep(20000); continue; }
    if (i === 0) { await sleep(20000); continue; } // give the sync a moment before believing an empty report
    const qc = (await qbCustomers()).find((c) => c.name === qbName); if (qc) return { sent: true, qb: { id: String(qc.id), name: qc.name }, retried, seen }; await sleep(15000); }
  return { sent: false, seen }; }
const cust = async (k, name) => { if (!S[k]) { const r = await customer(a, name); if (!r.id) throw new Error('customer ' + name + ' ' + r.status); S[k] = { id: r.id, name }; save(); }
  if (!S[k].exempt) { const x = await setCustomer(a, S[k].id, S[k].name, { shop_supplies_charge: 0 }, EXEMPT); S[k].exempt = x.status; if (x.status >= 300) throw new Error('exempt ' + name + ' ' + x.err); save(); } return S[k]; };
// a job: work order (or part sale) for custKey, billed to payerKey (or itself); 'canned' = the priced canned line (screen-invoiced tests), or a fixed amount
async function job(k, custKey, payerKey, { amt = null, invoice = false, ps = false } = {}) { if (S[k]?.done) return S[k]; const o = {};
  if (ps) { const ct = await contact(a, S[custKey].id); o.id = (await partSale(a, S[custKey].id, ct)).id; } else { const as = await asset(a, S[custKey].id, k + ' Unit'); o.id = (await workOrder(a, S[custKey].id, as.vehicle_id, as.contact_id)).id; }
  if (!o.id) throw new Error('job ' + k); if (payerKey) o.bt = await billTo(a, o.id, S[payerKey].id);
  if (amt) { o.line = await fixedLine(a, o.id, amt); o.cp = await completeLines(a, o.id); } else o.cp = await makeComplete(a, o.id);
  if (invoice) o.inv = await invoiceExact(a, o.id, amt || '150'); const w = await view(a, o.id);
  Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id, total: w.total_cost ?? w.total, balance: w.invoice_balance, done: true }); S[k] = o; save(); log(k, o.number, o.status, 'bill to', o.bill_to, 'total', o.total); return o; }
// link: a throwaway self-billed $150 invoice for the customer, sent to QuickBooks (makes + links the QuickBooks customer of its name)
async function link(k) { if (S[k].qb) return S[k]; const o = await job(k + ' link-wo', k, null, { amt: '150', invoice: true }); const w = await waitSent(o.number, S[k].name); S[k].link = w; if (w.sent) S[k].qb = w.qb; save(); log('link', k, JSON.stringify(w)); return S[k]; }

if (PHASE === '1') {
  for (const n of [...PLAIN, ...LINKED]) await cust(n, n);
  for (const [P, twinName] of TWINS) await cust(`${P} Owner`, twinName); // born twins (renamed "<P> Owner" once linked)
  const LK = [...LINKED, ...TWINS.map(([P]) => `${P} Owner`)]; for (const k of LK) await job(k + ' link-wo', k, null, { amt: '150', invoice: true }); // all throwaway invoices first
  for (let sweep = 0; sweep < 2; sweep++) { await sleep(60000); for (const k of LK) for (const r of (await uxRows(S[k + ' link-wo'].number)).filter((y) => /System Failure/i.test(y.errorMessage || ''))) log('sweep retry', r.number, (await a.call(`/api/bookkeeping/unexported-items/${r.id}/retry`, {})).status); }
  for (const n of LINKED) await link(n);
  for (const [P] of TWINS) { const k = `${P} Owner`; await link(k); if (!S[k].qb) { log(P, 'born twin NOT linked - not renaming'); continue; }
    if (!S[k].renamed) { const r = await setCustomer(a, S[k].id, k, { shop_supplies_charge: 0 }, EXEMPT); S[k].renamed = r.status; S[k].bornName = S[k].name; S[k].name = k; save(); log('renamed', P, r.status); } }
  await sleep(45000); const C = await qbCustomers(); S.qbAfterPhase1 = C.filter((c) => /BT-F19/.test(c.name)).map((c) => ({ id: String(c.id), name: c.name })); save();
  log(JSON.stringify(S.qbAfterPhase1));
}
if (PHASE === '3') {
  for (const [P, twinName] of TWINS) await cust(`${P} Twin`, twinName); // the new, unlinked ShopView twins
  await job('BT-F19-1', 'BT-F19-1 Fleet', 'BT-F19-1 Payer'); await job('BT-F19-1 PS', 'BT-F19-1 Fleet', 'BT-F19-1 Payer', { ps: true });
  await job('BT-F19-2-1', 'BT-F19-2 Fleet', 'BT-F19-2 Payer'); await job('BT-F19-2-2', 'BT-F19-2 Payer', null);
  await job('BT-F19-3', 'BT-F19-3 Fleet', 'BT-F19-3 Twin');
  const j4 = await job('BT-F19-4', 'BT-F19-4 Fleet', 'BT-F19-4 Payer', { amt: '150', invoice: true }); if (!S['BT-F19-4'].sent) { const w = await waitSent(j4.number, 'BT-F19-4 Payer'); S['BT-F19-4'].sent = w.sent; S['BT-F19-4'].sendInfo = w; save(); log('S17-4 sent', JSON.stringify(w)); }
  await job('BT-F19-6', 'BT-F19-6 Solo', null);
  await job('BT-F19-7', 'BT-F19-7 Fleet', 'BT-F19-7 Twin');
  await job('BT-F19-8-1', 'BT-F19-8 Fleet', 'BT-F19-8 Twin'); await job('BT-F19-8-2', 'BT-F19-8 Twin', null, { amt: '80' });
  await job('BT-F19-9', 'BT-F19-9 Fleet', 'BT-F19-9 Twin', { amt: '100' });
  await job('BT-F19-10-1', 'BT-F19-10 Fleet', 'BT-F19-10 Twin', { amt: '100', invoice: true }); await job('BT-F19-10-2', 'BT-F19-10 Twin', null, { amt: '80', invoice: true });
  const j11 = await job('BT-F19-11', 'BT-F19-11 Fleet', 'BT-F19-11 Twin', { amt: '100', invoice: true }); if (!S['BT-F19-11'].pay) { await sleep(30000); S['BT-F19-11'].pay = await payFull(a, j11.id); save(); log('S17-11 paid', JSON.stringify(S['BT-F19-11'].pay)); }
  await sleep(90000); const o = {}; for (const k of ['BT-F19-10-1', 'BT-F19-10-2', 'BT-F19-11']) o[k] = (await uxRows(S[k].number)).map((y) => [y.type, y.number, y.customer, y.errorMessage]); S.afterPhase3 = o; save(); log(JSON.stringify(o, null, 1));
}
process.exit(0);
