// seed11.mjs — 10 Dec 2026, Bill To run 62 section 11 (Reverse and invoice again): exact $100 invoices (branch tax-exempt, no shop supplies, one fixed line),
// partial payments ($40 from the payer), deposits taken before invoicing ($30 / $10), a self-billed invoice paid in full, and payers on different credit terms
// (S11-2: Net 30 vs Net 60 + "PO is required"). Fort Worth. Idempotent: seed11.json. Not here: S11-6 / S11-10 (credit for a returned part — parts needed).
import { session, customer, asset, workOrder, billTo, view, setCustomer, fixedLine, completeLines, invoiceExact, payFull, deposit, EXEMPT } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const FN = 'seed11.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const C = async (name, extra = {}, exempt = true) => { if (S[name]) return S[name]; const r = await customer(a, name); if (r.status !== 201) throw new Error('customer ' + name + ' ' + r.status); const o = { id: r.id };
  o.set = (await setCustomer(a, r.id, name, { shop_supplies_charge: 0, ...extra }, exempt ? EXEMPT : null)).status; S[name] = o; save(); return o; };
// a payment of an exact amount from the invoice's account (payFull's call with a smaller amount)
async function payPart(id, amt) { const w = await view(a, id); const acct = w.customer_account_id; const un = await a.call(`/api/customer-account/list-unpaid-transaction?accountId=${acct}&openOnly=true`); const rows = un.j?.response?.collection || un.j?.data?.response?.collection || un.j?.data?.collection || [];
  const row = rows.find((x) => x.reference_id === w.invoice_id) || rows[0]; if (!row) return { status: 0, err: 'no unpaid row' };
  const r = await a.call('/api/customer-account/create-customer-payment', { account_id: acct, payment_date: new Date().toISOString().slice(0, 19).replace('T', ' '), payment_method: 'CASH', reference_number: 'ZZPAY', description: 'ZZAUTOTEST Bill To part payment', transactions: [{ ...row, transaction_payment_amount: amt }], primary_id: row.id, new_credit: 0, new_deposit: 0, applied_credits: [], applied_deposits: [], ibs_batch_id: null, payment_amount: amt });
  return { status: r.status, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; }
const J = async (k, cust, { pay, amt = '100.00', dep, part, paid, invoice = true } = {}) => { if (S[k]?.done) return S[k]; const c = S[cust]; const as = await asset(a, c.id, k + ' Unit'); const w = await workOrder(a, c.id, as.vehicle_id, as.contact_id); const o = { id: w.id };
  if (pay) o.bt = await billTo(a, w.id, S[pay].id); o.line = await fixedLine(a, w.id, amt); if (dep) { o.ap = (await a.call('/api/work-orders/change-status', { id: w.id, status: 'approved' })).status; o.dep = await deposit(a, w.id, dep); }
  if (invoice) { o.c = await completeLines(a, w.id); o.inv = await invoiceExact(a, w.id, amt); if (part) o.part = await payPart(w.id, part); if (paid) o.paid = await payFull(a, w.id); }
  const v = await view(a, w.id); Object.assign(o, { number: v.display_number, status: v.status, bill_to: v.bill_to_company_name, balance: v.invoice_balance, done: true }); S[k] = o; save(); console.log(k, JSON.stringify(o).slice(0, 260)); return o; };
const R = async (k, f) => { try { await f(); } catch (e) { console.log(k, 'ERR', String(e).slice(0, 300)); } };
await R('S11-1', async () => { await C('BT-S11-1 Solo'); await C('BT-S11-1 Branch'); await C('BT-S11-1 Payer'); await J('S11-1-1', 'BT-S11-1 Solo'); await J('S11-1-2', 'BT-S11-1 Branch', { pay: 'BT-S11-1 Payer' }); });
await R('S11-2', async () => { await C('BT-S11-2 Branch'); await C('BT-S11-2 Payer', { credit_term: 'Net 30' }); await C('BT-S11-2 New Payer', { credit_term: 'Net 60', require_po: true }); await J('S11-2', 'BT-S11-2 Branch', { pay: 'BT-S11-2 Payer' }); });
await R('S11-7', async () => { await C('BT-S11-7 Solo'); await J('S11-7', 'BT-S11-7 Solo', { paid: true }); });
await R('S11-3', async () => { await C('BT-S11-3 Branch'); await C('BT-S11-3 Payer'); await J('S11-3', 'BT-S11-3 Branch', { pay: 'BT-S11-3 Payer', part: 40 }); });
await R('S11-4', async () => { await C('BT-S11-4 Branch'); await C('BT-S11-4 Wrong Payer'); await C('BT-S11-4 Right Payer'); await J('S11-4', 'BT-S11-4 Branch', { pay: 'BT-S11-4 Wrong Payer', dep: 10, invoice: false }); });
await R('S11-5', async () => { await C('BT-S11-5 Branch'); await C('BT-S11-5 Payer'); await J('S11-5', 'BT-S11-5 Branch', { pay: 'BT-S11-5 Payer', dep: 30 }); });
await R('S11-8', async () => { await C('BT-S11-8 Branch'); await C('BT-S11-8 Payer'); await J('S11-8', 'BT-S11-8 Branch', { pay: 'BT-S11-8 Payer', part: 40 }); });
await R('S11-9', async () => { await C('BT-S11-9 Branch'); await C('BT-S11-9 Payer'); await J('S11-9', 'BT-S11-9 Branch', { pay: 'BT-S11-9 Payer', part: 40 }); });
await R('S11-11', async () => { await C('BT-S11-11 Branch'); await C('BT-S11-11 Payer'); await J('S11-11', 'BT-S11-11 Branch', { pay: 'BT-S11-11 Payer', dep: 30 }); });
await R('S11-12', async () => { await C('BT-S11-12 Branch'); await C('BT-S11-12 Payer'); await J('S11-12', 'BT-S11-12 Branch', { pay: 'BT-S11-12 Payer', dep: 30, part: 20 }); });
await R('S11-14', async () => { await C('BT-S11-14 Branch'); await C('BT-S11-14 Payer'); await J('S11-14', 'BT-S11-14 Branch', { pay: 'BT-S11-14 Payer', dep: 30 }); });
console.log('done'); process.exit(0);
