// seedportal.mjs — 10 Dec 2026, Bill To run 62 Customer Portal tests (296798–296805, 370913), run on sv12289.qa.shopview.com (same backend and database
// as qb1 — developer's Slack note; its Profile menu → "Customer Portal" opens the portal). Records are made behind the screen at Fort Worth Fleet Center with
// the calls the screens send (btapi.mjs). Exact amounts: work customer and Bill To tax Exempt + no shop supplies, one fixed line, invoice with the Exempt tax
// (L0627). Portal contacts: /api/contacts/create with has_portal_access (ContactDialog.vue) and a PLUS-ADDRESS of the QA lead's mailbox (base in
// /tmp/claude-0/mailbase, never written here; masked as <qa-lead>), so the invitation is read with the Gmail connector. Records seedP.json (emails masked).
// Usage: [ONLY=S16-1,…] node seedportal.mjs
import { session, customer, asset, workOrder, billTo, setCustomer, EXEMPT, fixedLine, completeLines, invoiceExact, view, approve } from './btapi.mjs'; import fs from 'fs';
const BASE = fs.readFileSync('/tmp/claude-0/mailbase', 'utf8').trim(); const [LOC, DOM] = BASE.split('@'); const plus = (t) => `${LOC}+${t}@${DOM}`; const mask = (x) => JSON.parse(JSON.stringify(x).split(LOC).join('<qa-lead>'));
const FN = 'seedP.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(mask(S), null, 1));
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (k) => !ONLY.length || ONLY.includes(k); const a = await session();
const cust = async (name, billToCompany = null) => { if (!S[name]) { const r = await customer(a, name, billToCompany); if (!r.id) throw new Error('customer ' + name + ' ' + JSON.stringify(r).slice(0, 200)); S[name] = { id: r.id, company: r.company, name }; save();
    S[name].exempt = (await setCustomer(a, r.id, name, { shop_supplies_charge: 0, ...(billToCompany ? { default_bill_to_company_id: billToCompany } : {}) }, EXEMPT)).status; save(); } return S[name]; };
const contact = async (custName, first, last, tag) => { const k = `${first} ${last}`; if (!S[k]) { const email = plus(tag); const r = await a.call('/api/contacts/create', { company_id: S[custName].id, first_name: first, last_name: last, email, is_authorizer: false, has_portal_access: true });
    S[k] = { status: r.status, id: r.j?.data?.contact_id, email, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; save(); } return S[k]; };
const job = async (k, custName, unit, payer, amt, invoice, approved = false) => { if (S[k]?.done) return S[k]; const as = await asset(a, S[custName].id, unit); const id = (await workOrder(a, S[custName].id, as.vehicle_id, as.contact_id)).id; const o = { id };
  if (payer) o.bt = await billTo(a, id, S[payer].id); if (approved) o.ap = await approve(a, id); else { o.line = await fixedLine(a, id, amt); o.cp = await completeLines(a, id); if (invoice) o.inv = await invoiceExact(a, id, amt); }
  const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id, balance: w.invoice_balance, done: true }); S[k] = o; save(); return o; };
const T = new Date().toISOString().slice(11, 16).replace(':', '');
if (run('S16-1')) { await cust('BT-S16-1 Fleet'); await cust('BT-S16-1 Payer'); await contact('BT-S16-1 Payer', 'BT-S16-1 Payer', 'Contact', `bt${T}s161payer`);
  await job('BT-S16-1-1', 'BT-S16-1 Fleet', 'BT-S16-1 Unit', 'BT-S16-1 Payer', '150', true); await job('BT-S16-1-2', 'BT-S16-1 Fleet', 'BT-S16-1 Other Unit', null, '55', true); }
if (run('S16-6')) { await cust('BT-S16-6 Solo'); await contact('BT-S16-6 Solo', 'BT-S16-6 Solo', 'Contact', `bt${T}s166solo`); await job('BT-S16-6', 'BT-S16-6 Solo', 'BT-S16-6 Unit', null, '90', true); }
if (run('S16-7')) { await cust('BT-S16-7 Fleet'); await cust('BT-S16-7 Payer'); await contact('BT-S16-7 Payer', 'BT-S16-7 Payer', 'Contact', `bt${T}s167payer`);
  await job('BT-S16-7-1', 'BT-S16-7 Fleet', 'BT-S16-7 Unit 1', 'BT-S16-7 Payer', '150', true); await job('BT-S16-7-2', 'BT-S16-7 Payer', 'BT-S16-7 Unit 2', null, '40', true); await job('BT-S16-7-3', 'BT-S16-7 Fleet', 'BT-S16-7 Unit 3', null, '70', true); }
if (run('S16-2')) { const L = 'BT-S16-2NorthernPlainsHeavyTruckandTrailerRepairServicesWest', C = "BT-S16-2 A&B O'Neil <Parts> & Sons"; await cust('BT-S16-2 Fleet'); await cust(L); await cust(C);
  await contact('BT-S16-2 Fleet', 'BT-S16-2 Fleet', 'Contact', `bt${T}s162fleet`); await job('BT-S16-2-1', 'BT-S16-2 Fleet', 'BT-S16-2 Unit 1', L, '150', true); await job('BT-S16-2-2', 'BT-S16-2 Fleet', 'BT-S16-2 Unit 2', C, '90', true); await job('BT-S16-2-3', 'BT-S16-2 Fleet', 'BT-S16-2 Unit 3', null, '60', true); }
if (run('S16-3')) { await cust('BT-S16-3 Fleet'); await cust('BT-S16-3 Payer'); await contact('BT-S16-3 Fleet', 'BT-S16-3 Fleet', 'Contact', `bt${T}s163fleet`); await contact('BT-S16-3 Payer', 'BT-S16-3 Payer', 'Contact', `bt${T}s163payer`);
  await job('BT-S16-3', 'BT-S16-3 Fleet', 'BT-S16-3 Unit', 'BT-S16-3 Payer', '120', false); }
if (run('S16-5')) { await cust('BT-S16-5 Fleet'); await cust('BT-S16-5 Payer'); await job('BT-S16-5', 'BT-S16-5 Fleet', 'BT-S16-5 Unit', 'BT-S16-5 Payer', null, false, true); }
if (run('S16-4')) { await cust('BT-S16-4 Fleet'); await cust('BT-S16-4 Payer'); await cust('BT-S16-4 New Payer'); await job('BT-S16-4', 'BT-S16-4 Fleet', 'BT-S16-4 Unit', 'BT-S16-4 Payer', null, false, true); }
for (const P of ['BT-S16-8', 'BT-S11-13']) if (run(P)) { await cust(`${P} Payer One`); await cust(`${P} Payer Two`); await cust(`${P} Branch One`, S[`${P} Payer One`].company); await cust(`${P} Branch Two`, S[`${P} Payer Two`].company);
  await job(P, `${P} Branch One`, `${P} Unit`, null, '100', false); }
console.log(JSON.stringify(mask(S), null, 1).slice(0, 4000)); process.exit(0);
