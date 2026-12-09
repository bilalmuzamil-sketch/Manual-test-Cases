// btapi.mjs — 9 Dec 2026, Bill To run 62: direct API session on qb1 (no browser) for seeding — dev quick-login with the one sv_sso_session
// (/tmp/qa-cookies/qb1-sso.txt), location Fort Worth Fleet Center (x-location-id). Same calls the app makes (customers/create, customers/change …).
import fs from 'fs';
export const API = process.env.APIH || 'sv12289api.qa.shopview.com'; export const APP = 'https://qb1.qa.shopview.com';
export const FW = 'f8a8b802-7780-4b16-bf10-343caeb616b2'; export const SD = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
export async function session(key = 'admin', loc = FW) {
  const sso = fs.readFileSync('/tmp/qa-cookies/qb1-sso.txt', 'utf8').trim().match(/sv_sso_session=([^;\s]+)/)[1];
  const r = await fetch(`https://${API}/api/quick-login`, { method: 'POST', redirect: 'manual', headers: { Cookie: 'sv_sso_session=' + sso, 'User-Agent': UA, Accept: 'application/json', 'Content-Type': 'application/json', Origin: APP }, body: JSON.stringify({ key }) });
  const ph = (r.headers.get('set-cookie') || '').match(/PHPSESSID=([^;]+)/)?.[1]; if (!ph) throw new Error('quick-login failed ' + r.status);
  const cookie = `sv_sso_session=${sso}; PHPSESSID=${ph}`;
  const call = async (path, body, method) => { const m = method || (body === undefined ? 'GET' : 'POST'); const x = await fetch(`https://${API}${path}`, { method: m, headers: { Cookie: cookie, 'User-Agent': UA, Accept: 'application/json', Origin: APP, 'x-location-id': loc, ...(body !== undefined ? { 'Content-Type': 'application/json' } : {}) }, body: body !== undefined ? JSON.stringify(body) : undefined }); const t = await x.text(); let j = null; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: x.status, j }; };
  await call('/api/iam/change-location', { workplace_id: loc, workplace_timezone: 'America/Edmonton' });
  return { call, cookie, ph, sso };
}
export const base = (name, extra = {}) => ({ name, telephone: null, address_1: '1 Test Street', city: 'Calgary', state_or_province: null, country_code: 'CA', sales_representatives: [{ side: 'primary', user_id: null }], require_po: false, shop_supplies_charge: null, min_shop_supplies_charge: null, max_shop_supplies_charge: null, pin_notes: false, notes: null, credit_term: 'COD', credit_limit: 0, ...extra });
// create a customer; returns { id (customer id used by /customers/<id> and change), company: company id (used as default_bill_to_company_id) , raw }
export async function customer(s, name, billToCompany = null, extra = {}) {
  const r = await s.call('/api/customers/create', base(name, extra)); const d = r.j?.data || {}; const out = { status: r.status, id: d.company_id, company: d.company_id };
  if (billToCompany) { const c = await s.call('/api/customers/change', { ...base(name, extra), id: out.id, default_bill_to_company_id: billToCompany, tax: { id: null, isEnabledLabor: false, isEnabledParts: false, isEnabledShopSupplies: false }, internal: false, default_internal_category_key: null }); out.billTo = c.status; if (c.status >= 300) out.billToErr = JSON.stringify(c.j).slice(0, 300); }
  return out;
}
// contact + asset (vehicle) + work order, the same calls the app makes (recipe: credit-terms/run66/invlib.mjs)
export async function asset(s, company_id, unit) {
  const ct = await s.call('/api/contacts/create', { company_id, first_name: 'ZZ', last_name: 'BillTo' }); const contact_id = ct.j?.data?.contact_id;
  const v = await s.call('/api/vehicles/create', { company_id, customer_id: contact_id, unit: unit || 'ZZ' + (Date.now() % 1e5), vin: 'ZZBT' + (Date.now() % 1e9), year: 2020, vehicle_maker_id: '0464fbc6-ee61-4546-8ad7-4f49626c07a3' }); /* make WESTERN STAR + year so the asset field can display it (an asset with no make shows blank once picked) */ return { contact_id, vehicle_id: v.j?.data?.vehicle_id || v.j?.data?.id, st: [ct.status, v.status] };
}
export async function workOrder(s, company_id, vehicle_id, contact_id, workplace = FW) {
  const w = await s.call('/api/work-orders/create', { company_id, vehicle_id, workplace_id: workplace, start_date: new Date().toISOString().slice(0, 10), is_vehicle_here: true, mileage: 1000 }); const id = w.j?.data?.work_order_id;
  if (id && contact_id) await s.call('/api/work-orders/change-contact', { work_order_id: id, vehicle_id, contact_id, update_vehicle: true });
  const view = id ? await s.call('/api/work-orders/view/' + id) : null; return { id, status: w.status, err: id ? undefined : JSON.stringify(w.j).slice(0, 200), number: view?.j?.data?.number || view?.j?.data?.work_order?.number, view: view?.j?.data };
}
// part sale (the app's call: POST /api/part-sales with the customer's contact as customer_id) and the Bill To change used by work orders AND part sales
export async function partSale(s, company_id, contact_id) { const r = await s.call('/api/part-sales', { customer_id: contact_id, contact_id: null, vehicle_id: null, mileage: null, engine_hours: null, licence_plate: null, vin: null, company_id }); const d0 = r.j?.data; const d = Array.isArray(d0) ? d0[0] || {} : d0 || {}; return { status: r.status, id: d.work_order_id || d.id || d.part_sale_id, raw: d.work_order_id || d.id ? undefined : JSON.stringify(r.j).slice(0, 300) }; }
export async function billTo(s, work_order_id, bill_to_company_id) { const r = await s.call('/api/work-orders/change-bill-to', { work_order_id, bill_to_company_id }); return r.status; }
export async function contact(s, company_id, last = 'BillTo') { const ct = await s.call('/api/contacts/create', { company_id, first_name: 'ZZ', last_name: last }); return ct.j?.data?.contact_id; }
// a named contact that can approve work (shows in the Authorizer list): is_authorizer = the "Approves Work" box
export async function namedContact(s, company_id, first, last) { const ct = await s.call('/api/contacts/create', { company_id, first_name: first, last_name: last, is_authorizer: true }); return { status: ct.status, id: ct.j?.data?.contact_id, err: ct.j?.data?.contact_id ? undefined : JSON.stringify(ct.j).slice(0, 200) }; }
// --- section 5+ seeding (9 Dec 2026, proven p07/p09): a priced canned line ($174.04 with tax and shop supplies at Fort Worth), Complete, invoice with the
// exact body the screen's Create Invoice sends (p07/inv.json), deposits as the Finance tab's Add Deposit sends them, full payment, reverse.
export const CANNED = '3a212080-8c00-4981-a46d-de91db43f3e7';
const GST = (amt) => ({ id: '819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b', name: 'GST', isEnabledLabor: true, isEnabledParts: true, isEnabledShopSupplies: true, isDefault: true, isDeletable: false, rates: [{ id: 'f98f5826-14d7-475e-8d1b-3fc10bf400bc', name: 'GST', percentage: 5, amount: amt }], rateTotal: 5, amountTotal: amt });
export async function view(s, id) { const v = (await s.call('/api/work-orders/view/' + id)).j?.data; return v?.work_order || v || {}; }
export async function makeComplete(s, id) { const o = {}; const ln = await s.call(`/api/work-orders/${id}/lines/create-from-canned-line`, { canned_line_id: CANNED, status: 'authorized' }); o.line = ln.status; const lid = ln.j?.data?.line_id;
  o.story = (await s.call('/api/work-orders/lines/change-story', { line_id: lid, tech_story: 'ZZAUTOTEST', work_order_id: id })).status; o.lc = (await s.call('/api/work-orders/lines/change-status', { line_id: lid, work_order_id: id, status: 'complete' })).status;
  o.wc = (await s.call('/api/work-orders/change-status', { id, status: 'complete' })).status; return o; }
export async function approve(s, id) { const ln = await s.call(`/api/work-orders/${id}/lines/create-from-canned-line`, { canned_line_id: CANNED, status: 'authorized' }); const st = await s.call('/api/work-orders/change-status', { id, status: 'approved' }); return [ln.status, st.status]; }
export async function invoiceWO(s, id) { const w = await view(s, id); const now = new Date().toISOString().replace(/\.\d+Z$/, '+00:00');
  const r = await s.call('/api/invoices/create', { invoice_number: w.display_number, due_date: now, discount: 0, cost: '165.75', customer_id: w.customer_id, company_id: w.company_id, work_order_id: id, work_place_id: FW, work_order_part_cost: '0.00', work_order_labour_cost: '150.00', time_estimate: '0.00', include_declined: false, created_on: now, tax: GST(8.29) });
  return { status: r.status, invoice_id: r.j?.data?.invoice_id, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; }
export async function deposit(s, id, amount) { const w = await view(s, id); const r = await s.call('/api/deposits', { workOrderId: id, amount, paymentMethod: 'CASH', depositDate: new Date().toISOString(), memo: 'Deposit for Work Order ' + w.display_number }); return { status: r.status, id: r.j?.data?.id || r.j?.data?.deposit_id, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; }
export async function payFull(s, id) { const w = await view(s, id); const acct = w.customer_account_id; const un = await s.call(`/api/customer-account/list-unpaid-transaction?accountId=${acct}&openOnly=true`); const rows = un.j?.response?.collection || un.j?.data?.response?.collection || un.j?.data?.collection || [];
  const row = rows.find((x) => x.reference_id === w.invoice_id) || rows[0]; if (!row) return { status: 0, err: 'no unpaid row ' + JSON.stringify(un.j).slice(0, 200) }; const amt = Number(row.balance ?? w.invoice_balance);
  const r = await s.call('/api/customer-account/create-customer-payment', { account_id: acct, payment_date: new Date().toISOString().slice(0, 19).replace('T', ' '), payment_method: 'CASH', reference_number: 'ZZPAY', description: 'ZZAUTOTEST Bill To payment', transactions: [{ ...row, transaction_payment_amount: amt }], primary_id: row.id, new_credit: 0, new_deposit: 0, applied_credits: [], applied_deposits: [], ibs_batch_id: null, payment_amount: amt });
  return { status: r.status, amt, err: r.status >= 300 ? JSON.stringify(r.j).slice(0, 300) : undefined }; }
export async function reverseInvoice(s, invoice_id) { return (await s.call('/api/invoices/reverse-invoice', { id: invoice_id })).status; }
