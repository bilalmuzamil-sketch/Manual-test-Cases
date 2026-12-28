// api.ts — Bill To e2e: create test records through the SAME calls the app's screens make (the hand-run scripts' btapi.mjs, ported).
// Every call goes through the signed-in browser context (cookies + x-location-id of the shop picked at sign-in). Records are named "BT-…"
// plus a run stamp so each run makes its own data and never depends on what an earlier run left (the QA site's data drifts, L0836).
import type { Session } from './boot.js';
import { APIH, relogin } from './boot.js';
import { record as paceRecord } from './pace.js';

export const STAMP = process.env.BT_STAMP || String(Date.now() % 100000);   // one stamp per run; names stay unique
export const nm = (base: string) => `${base} ${STAMP}`;

export async function call(s: Session, path: string, body?: unknown, method?: string, loc?: string): Promise<{ status: number; j: any }> {
  const m = method || (body === undefined ? 'GET' : 'POST');
  if (process.env.ST_NOSHIP && /ship-to/.test(path)) return { status: 200, j: { data: { id: '00000000-0000-4000-8000-000000000001', collection: [] } } };   // rehearsal on a site without Ship To (25 Dec 2026)
  const headers: Record<string, string> = { Accept: 'application/json', 'x-location-id': loc || process.env.BT_WORKPLACE_ID || '' };
  if (body !== undefined) headers['Content-Type'] = 'application/json';
  // 17 Dec 2026 (hand-over proof h2, 10000728): one Staging read never answered (work-orders/view, 60 s). A READ (GET) that times out or gets a
  // 502/503/504 is asked again, at most twice; a WRITE is never repeated (it may have landed — the test would then make a second record).
  let r: Awaited<ReturnType<typeof s.ctx.request.fetch>>;
  for (let i = 0; ; i++) {
    try {
      const t0 = Date.now();
      r = await s.ctx.request.fetch(`https://${APIH}${path}`, { method: m, headers, data: body === undefined ? undefined : JSON.stringify(body), ignoreHTTPSErrors: true, timeout: m === 'GET' ? 30_000 : 60_000 });
      paceRecord(Date.now() - t0);
      if (m === 'GET' && i < 2 && [502, 503, 504].includes(r.status())) { console.log(`GET ${path}: HTTP ${r.status()} — asking again (${i + 2}/3)`); continue; }
      break;
    } catch (e) { if (m !== 'GET' || i >= 2 || !/Timeout/i.test(String(e))) throw e; console.log(`GET ${path}: no answer in 30 s — asking again (${i + 2}/3)`); }
  }
  // 28 Dec 2026 (Ship To hand-over proof h1, 10005626): after a test that worked as another user, the first call of the next test answered 401 although the
  // permission check before it was right (the session cookie was set twice when switching back). 401 means nothing was done, so any call may be repeated:
  // sign in again in the same browser, once. Not while another user is switched on (the repeat would then run as the admin).
  if (r.status() === 401 && !(s as any).switched && !(s as any).relogging) { (s as any).relogging = true; (globalThis as any).__signInLost = true; try { console.log(`sign-in guard: ${m} ${path} answered 401 — signing in again in the same browser and asking once more`); await relogin(s.ctx); r = await s.ctx.request.fetch(`https://${APIH}${path}`, { method: m, headers, data: body === undefined ? undefined : JSON.stringify(body), ignoreHTTPSErrors: true, timeout: 60_000 }); } finally { (s as any).relogging = false; } }
  const t = await r.text(); let j: any = null; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); }
  return { status: r.status(), j };
}
const ok = (r: { status: number; j: any }, what: string) => { if (r.status >= 300) throw new Error(`${what}: HTTP ${r.status} ${JSON.stringify(r.j).slice(0, 300)}`); return r; };

export const customerBody = (name: string, extra: Record<string, unknown> = {}) => ({ name, telephone: null, address_1: '1 Test Street', city: 'Calgary', state_or_province: null, country_code: 'CA',
  sales_representatives: [{ side: 'primary', user_id: null }], require_po: false, shop_supplies_charge: null, min_shop_supplies_charge: null, max_shop_supplies_charge: null, pin_notes: false, notes: null,
  credit_term: 'COD', credit_limit: 0, ...extra });

/** New customer; with `billTo` its saved default Bill To ("Bill Invoices To") is set to that customer. Returns the customer (company) id. */
export async function customer(s: Session, name: string, billTo: string | null = null, extra: Record<string, unknown> = {}): Promise<string> {
  const r = ok(await call(s, '/api/customers/create', customerBody(name, extra)), 'create customer ' + name); const id = r.j?.data?.company_id;
  if (billTo) ok(await call(s, '/api/customers/change', { ...customerBody(name, extra), id, default_bill_to_company_id: billTo, tax: { id: null, isEnabledLabor: false, isEnabledParts: false, isEnabledShopSupplies: false }, internal: false, default_internal_category_key: null }), 'set Bill Invoices To on ' + name);
  return id;
}
export async function setCustomer(s: Session, id: string, name: string, extra: Record<string, unknown> = {}, tax: Record<string, unknown> | null = null) {
  // 16 Dec 2026: internal / default_internal_category_key default to off but a caller's `extra` now wins — the old order forced internal:false
  // AFTER extra, so tests/23 "internal" customers were never internal (their work orders had internal_category null). Callers that pass neither key are unchanged.
  return ok(await call(s, '/api/customers/change', { ...customerBody(name, extra), id, tax: tax || { id: null, isEnabledLabor: false, isEnabledParts: false, isEnabledShopSupplies: false }, internal: false, default_internal_category_key: null,
    ...('internal' in extra ? { internal: extra.internal } : {}), ...('default_internal_category_key' in extra ? { default_internal_category_key: extra.default_internal_category_key } : {}) }), 'change customer ' + name);
}
export async function contact(s: Session, company_id: string, first = 'ZZ', last = 'BillTo', extra: Record<string, unknown> = {}): Promise<string> {
  return ok(await call(s, '/api/contacts/create', { company_id, first_name: first, last_name: last, ...extra }), 'create contact').j?.data?.contact_id;
}
/** A contact + an asset (WESTERN STAR 2020) for the customer. */
export async function asset(s: Session, company_id: string, unit: string): Promise<{ contact_id: string; vehicle_id: string }> {
  const contact_id = await contact(s, company_id);
  const v = ok(await call(s, '/api/vehicles/create', { company_id, customer_id: contact_id, unit, vin: 'ZZBT' + (Date.now() % 1e9), year: 2020, vehicle_maker_id: '0464fbc6-ee61-4546-8ad7-4f49626c07a3' }), 'create asset');
  return { contact_id, vehicle_id: v.j?.data?.vehicle_id || v.j?.data?.id };
}
export async function workOrder(s: Session, company_id: string, unit: string): Promise<{ id: string; number: string }> {
  const a = await asset(s, company_id, unit);
  const w = ok(await call(s, '/api/work-orders/create', { company_id, vehicle_id: a.vehicle_id, workplace_id: process.env.BT_WORKPLACE_ID, start_date: new Date().toISOString().slice(0, 10), is_vehicle_here: true, mileage: 1000 }), 'create work order');
  const id = w.j?.data?.work_order_id; await call(s, '/api/work-orders/change-contact', { work_order_id: id, vehicle_id: a.vehicle_id, contact_id: a.contact_id, update_vehicle: true });
  return { id, number: (await view(s, id)).display_number };
}
export async function view(s: Session, id: string): Promise<any> { const v = (await call(s, '/api/work-orders/view/' + id)).j?.data; return v?.work_order || v || {}; }
export async function billTo(s: Session, work_order_id: string, bill_to_company_id: string) { return ok(await call(s, '/api/work-orders/change-bill-to', { work_order_id, bill_to_company_id }), 'change Bill To'); }

// ---- jobs beyond a bare work order (ported from run62/btapi.mjs, each one proven on the QA site 9–10 Dec 2026) ----
// Org-specific ids: a priced canned line and the GST / Exempt tax rows of Iron Ridge (QA site). On another organisation set the BT_* overrides.
export const CANNED = process.env.BT_CANNED_LINE || '3a212080-8c00-4981-a46d-de91db43f3e7';
const GST_ID = process.env.BT_TAX_GST || '819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b', GST_RATE = process.env.BT_TAX_GST_RATE || 'f98f5826-14d7-475e-8d1b-3fc10bf400bc';
export const EXEMPT = { id: process.env.BT_TAX_EXEMPT || '0c47b1fb-38bb-4788-8719-6900c365e34c', isEnabledLabor: false, isEnabledParts: false, isEnabledShopSupplies: false };
const GST = (amt: number) => ({ id: GST_ID, name: 'GST', isEnabledLabor: true, isEnabledParts: true, isEnabledShopSupplies: true, isDefault: true, isDeletable: false, rates: [{ id: GST_RATE, name: 'GST', percentage: 5, amount: amt }], rateTotal: 5, amountTotal: amt });
const nowIso = () => new Date().toISOString().replace(/\.\d+Z$/, '+00:00');

/** A part sale for the customer (the app's call: POST /api/part-sales with one of the customer's contacts). Returns its id. */
export async function partSale(s: Session, company_id: string, contactId?: string): Promise<{ id: string; number: string }> {
  const contact_id = contactId || await contact(s, company_id);
  const r = ok(await call(s, '/api/part-sales', { customer_id: contact_id, contact_id: null, vehicle_id: null, mileage: null, engine_hours: null, licence_plate: null, vin: null, company_id }), 'create part sale');
  const d0 = r.j?.data; const d = Array.isArray(d0) ? d0[0] || {} : d0 || {}; const id = d.work_order_id || d.id || d.part_sale_id;
  return { id, number: (await view(s, id)).display_number };
}
/** A contact that "Approves Work" (shows in the Authorizer list). */
export async function authorizer(s: Session, company_id: string, first: string, last: string): Promise<string> {
  return ok(await call(s, '/api/contacts/create', { company_id, first_name: first, last_name: last, is_authorizer: true }), 'create authorizer').j?.data?.contact_id;
}
/** Add the priced canned line, authorised. */
export async function addLine(s: Session, id: string) { return ok(await call(s, `/api/work-orders/${id}/lines/create-from-canned-line`, { canned_line_id: CANNED, status: 'authorized' }), 'add line').j?.data?.line_id; }
export async function approve(s: Session, id: string) { await addLine(s, id); return ok(await call(s, '/api/work-orders/change-status', { id, status: 'approved' }), 'approve'); }
/** Canned line → story → line Complete → work order Complete. */
export async function makeComplete(s: Session, id: string) {
  const lid = await addLine(s, id);
  await call(s, '/api/work-orders/lines/change-story', { line_id: lid, tech_story: process.env.BT_STORY || 'ZZAUTOTEST', work_order_id: id });
  await call(s, '/api/work-orders/lines/change-status', { line_id: lid, work_order_id: id, status: 'complete' });
  // 15 Dec 2026: a work order can already carry another line (e.g. one the asset brings) — every line must be complete first
  // ("Cannot complete work order with incomplete lines."), so the rest are completed too
  return completeLines(s, id);
}
/** Invoice a Complete work order with the body the screen's Create Invoice sends (the canned line: $150 labour, GST). */
export async function invoiceWO(s: Session, id: string): Promise<string> {
  const w = await view(s, id); const t = nowIso();
  const r = ok(await call(s, '/api/invoices/create', { invoice_number: w.display_number, due_date: t, discount: 0, cost: '165.75', customer_id: w.customer_id, company_id: w.company_id, work_order_id: id, work_place_id: process.env.BT_WORKPLACE_ID, work_order_part_cost: '0.00', work_order_labour_cost: '150.00', time_estimate: '0.00', include_declined: false, created_on: t, tax: GST(8.29) }), 'invoice');
  return r.j?.data?.invoice_id;
}
export async function deposit(s: Session, id: string, amount: number) {
  const w = await view(s, id);
  return ok(await call(s, '/api/deposits', { workOrderId: id, amount, paymentMethod: 'CASH', depositDate: new Date().toISOString(), memo: 'Deposit for Work Order ' + w.display_number }), 'deposit').j?.data;
}
/** Pay the job's invoice in full (or `amount` of it) from the payer's account (Receive Payment's call). */
export async function payFull(s: Session, id: string, amount?: number) {
  const w = await view(s, id); const acct = w.customer_account_id;
  const un = await call(s, `/api/customer-account/list-unpaid-transaction?accountId=${acct}&openOnly=true`);
  const rows: any[] = un.j?.response?.collection || un.j?.data?.response?.collection || un.j?.data?.collection || [];
  const row = rows.find((x) => x.reference_id === w.invoice_id) || rows[0]; if (!row) throw new Error('no unpaid row for ' + w.display_number);
  const amt = amount ?? Number(row.balance ?? w.invoice_balance);
  return ok(await call(s, '/api/customer-account/create-customer-payment', { account_id: acct, payment_date: new Date().toISOString().slice(0, 19).replace('T', ' '), payment_method: 'CASH', reference_number: 'ZZPAY', description: 'ZZAUTOTEST Bill To payment', transactions: [{ ...row, transaction_payment_amount: amt }], primary_id: row.id, new_credit: 0, new_deposit: 0, applied_credits: [], applied_deposits: [], ibs_batch_id: null, payment_amount: amt }), 'pay');
}
export async function reverseInvoice(s: Session, invoice_id: string) { return ok(await call(s, '/api/invoices/reverse-invoice', { id: invoice_id }), 'reverse'); }
/** A "Fixed Line Total" line of an exact amount. */
export async function fixedLine(s: Session, id: string, amt: string, status = 'authorized') {
  return ok(await call(s, '/api/work-orders/lines/create', { work_order_id: id, line_name: 'ZZAUTOTEST fixed ' + amt, description: 'ZZAUTOTEST fixed ' + amt, time_estimate: '0', tech_time: '0', status, is_authorized_to_repair: true, is_diagnosis: false, is_parts_required_are_authorized: false, is_warranty: false, tech_story: '', fixed_line_total: amt, fixed_line_labor_price: amt, fixed_line_parts_price: '0', assigned_techs: [], another: false }), 'fixed line');
}
// 28 Dec 2026 (Ship To hand-over run 1, 10005728): once in ~600 set-ups the lines were not all complete yet when the work order was completed ("Cannot complete
// work order with incomplete lines"): the answers of the line calls were not looked at. Read the lines again and complete what is left, up to three rounds.
export async function completeLines(s: Session, id: string): Promise<{ status: number; j: any }> {
  for (let round = 0; ; round++) { try { return await completeOnce(s, id); } catch (e) { if (round >= 2 || !/incomplete lines/i.test(String(e))) throw e; console.log(`complete ${id}: a line was not complete yet — reading the lines again (${round + 2}/3)`); await new Promise((f) => setTimeout(f, 2500)); } }
}
async function completeOnce(s: Session, id: string): Promise<{ status: number; j: any }> {
  const L: any[] = (await call(s, '/api/work-orders/lines/' + id)).j?.data?.collection || [];
  for (const l of L) { await call(s, '/api/work-orders/lines/change-story', { line_id: l.line_id, tech_story: process.env.BT_STORY || 'ZZAUTOTEST', work_order_id: id }); await call(s, '/api/work-orders/lines/change-status', { line_id: l.line_id, work_order_id: id, status: 'complete' }); }
  // 18 Dec 2026 (hand-over proof headed2-07, 10000734): the connection was reset while this answer was on its way (HTTP 502 "read
  // ECONNRESET" from the cloud relay; without a relay the same reset is thrown as a network error). A status change can be read back,
  // so after a reset or a 502/503/504 the work order is read: Complete ⇒ it landed; otherwise the change is asked once more.
  let r: { status: number; j: any };
  for (let i = 0; ; i++) {
    try { r = await call(s, '/api/work-orders/change-status', { id, status: 'complete' }); }
    catch (e) { if (i >= 1 || !/ECONNRESET|socket hang up|ECONNREFUSED|EPIPE|Timeout/i.test(String(e))) throw e; r = { status: 599, j: String(e).slice(0, 200) }; }
    if (i >= 1 || ![502, 503, 504, 599].includes(r.status)) break;
    console.log(`complete ${id}: HTTP ${r.status} — reading the work order back before asking again`);
    if (/complete/i.test(String((await view(s, id)).status))) return { status: 200, j: { readBack: 'Complete' } };
  }
  // 16 Dec 2026 (Staging): completing the last line can complete the work order by itself; the explicit call then answers 400
  // "Complete work order cannot change its status again." — accept it only when the work order really reads Complete.
  if (r.status === 400 && /cannot change its status again/i.test(JSON.stringify(r.j)) && /complete/i.test(String((await view(s, id)).status))) return r;
  return ok(r, 'complete');
}
/** Invoice of an EXACT amount (customer tax Exempt + no shop supplies — setCustomer(s, id, name, { shop_supplies_charge: 0 }) with EXEMPT). */
export async function invoiceExact(s: Session, id: string, amt: string): Promise<string> {
  const w = await view(s, id); const t = nowIso();
  return ok(await call(s, '/api/invoices/create', { invoice_number: w.display_number, due_date: t, discount: 0, cost: amt, customer_id: w.customer_id, company_id: w.company_id, work_order_id: id, work_place_id: process.env.BT_WORKPLACE_ID, work_order_part_cost: '0.00', work_order_labour_cost: amt, time_estimate: '0.00', include_declined: false, created_on: t, tax: { id: EXEMPT.id, name: 'Exempt', rates: [], rateTotal: 0, amountTotal: 0 } }), 'invoice exact').j?.data?.invoice_id;
}

/** A customer created while working at ANOTHER location of the organisation (switch location, create, switch back — read back). */
export async function customerAtOtherLocation(s: Session, name: string): Promise<string> {
  const d = (await call(s, '/api/staff/my-workplaces')).j?.data; const list: any[] = Array.isArray(d) ? d : (d?.workplaces || d?.collection || []);
  const home = list.find((w) => String(w.id) === process.env.BT_WORKPLACE_ID); const other = list.find((w) => String(w.id) !== process.env.BT_WORKPLACE_ID);
  if (!other) throw new Error('this organisation has only one location; the test needs a second one');
  const go = (w: any) => call(s, '/api/iam/change-location', { workplace_id: w.id, workplace_timezone: w.timezone || 'America/Edmonton' }, 'POST', String(w.id));
  ok(await go(other), 'switch to ' + other.name);
  try { return ok(await call(s, '/api/customers/create', customerBody(name), 'POST', String(other.id)), 'create customer at ' + other.name).j?.data?.company_id; }
  finally { ok(await go(home), 'switch back to ' + home?.name); }
}

/** Vehicle makes/models of the QA organisation's catalogue (vehicle-makers / vehicle-models ids), as the hand run used them. Override with BT_MM='{"Make":["makerId","modelId"]}'. */
export const MM: Record<string, [string, string | null]> = { International: ['669ff8b4-ee60-4edd-94a3-8070323fe0d1', '94888172-fc44-4884-8bfe-ea928a654184'], Hyundai: ['e265b7f2-e4f7-4498-a277-8ecd2404442f', '79d6ee0b-5ed4-465c-99fa-4742aa5bd941'], ...(process.env.BT_MM ? JSON.parse(process.env.BT_MM) : {}) };
/** An asset with Year / Make / Model (create ignores make/model; vehicles/change sets them — playbook). */
export async function assetYmm(s: Session, company_id: string, unit: string, ymm?: [number, string]) {
  const a = await asset(s, company_id, unit); const [mk, md] = ymm ? MM[ymm[1]] : ['0464fbc6-ee61-4546-8ad7-4f49626c07a3', null];
  ok(await call(s, '/api/vehicles/change', { vehicle_id: a.vehicle_id, company_id, customer_id: a.contact_id, unit, year: ymm ? ymm[0] : 2020, vehicle_maker_id: mk, vehicle_model_id: md, vin: 'ZZBT' + (Date.now() % 1e9) }), 'set year/make/model');
  return a;
}
export async function workOrderOn(s: Session, company_id: string, a: { contact_id: string; vehicle_id: string }): Promise<{ id: string; number: string }> {
  const w = ok(await call(s, '/api/work-orders/create', { company_id, vehicle_id: a.vehicle_id, workplace_id: process.env.BT_WORKPLACE_ID, start_date: new Date().toISOString().slice(0, 10), is_vehicle_here: true, mileage: 1000 }), 'create work order');
  const id = w.j?.data?.work_order_id; await call(s, '/api/work-orders/change-contact', { work_order_id: id, vehicle_id: a.vehicle_id, contact_id: a.contact_id, update_vehicle: true });
  return { id, number: (await view(s, id)).display_number };
}
/** A part sale with a vehicle attached. */
export async function partSaleWithVehicle(s: Session, company_id: string, a: { contact_id: string; vehicle_id: string }): Promise<{ id: string }> {
  const r = ok(await call(s, '/api/part-sales', { customer_id: a.contact_id, contact_id: null, vehicle_id: a.vehicle_id, mileage: null, engine_hours: null, licence_plate: null, vin: null, company_id }), 'create part sale with vehicle');
  const d0 = r.j?.data; const d = Array.isArray(d0) ? d0[0] || {} : d0 || {}; return { id: d.work_order_id || d.id || d.part_sale_id };
}
/** The organisation's document design ('modern' | 'legacy'); setDesign switches it and returns the earlier value. */
export async function design(s: Session): Promise<string> { return (await call(s, '/api/organizations/invoice-settings/view')).j?.data?.documentDesign; }
export async function setDesign(s: Session, d: 'modern' | 'legacy'): Promise<string> { const was = await design(s); if (was !== d) ok(await call(s, '/api/organizations/invoice-settings/change-design', { documentDesign: d }), 'design ' + d); return was; }

/** Other workplaces of the organisation (not the one the session works at). */
export async function otherWorkplace(s: Session): Promise<{ id: string; name: string; timezone?: string }> {
  const d = (await call(s, '/api/staff/my-workplaces')).j?.data; const list: any[] = Array.isArray(d) ? d : (d?.workplaces || d?.collection || []);
  const w = list.find((x) => String(x.id) !== process.env.BT_WORKPLACE_ID); if (!w) throw new Error('the organisation has only one location'); return { id: String(w.id), name: String(w.name), timezone: w.timezone };
}
/** A work order on an existing asset, at a given workplace (default: the session's). */
export async function workOrderAt(s: Session, company_id: string, a: { contact_id: string; vehicle_id: string }, workplace?: string): Promise<{ id: string; number: string }> {
  const wp = workplace || process.env.BT_WORKPLACE_ID;
  const w = ok(await call(s, '/api/work-orders/create', { company_id, vehicle_id: a.vehicle_id, workplace_id: wp, start_date: new Date().toISOString().slice(0, 10), is_vehicle_here: true, mileage: 1000 }, 'POST', wp), 'create work order');
  const id = w.j?.data?.work_order_id; await call(s, '/api/work-orders/change-contact', { work_order_id: id, vehicle_id: a.vehicle_id, contact_id: a.contact_id, update_vehicle: true }, 'POST', wp);
  return { id, number: (await call(s, '/api/work-orders/view/' + id, undefined, 'GET', wp)).j?.data?.work_order?.display_number || (await view(s, id)).display_number };
}
/** Move an asset to a new owner the app's own way (p52_switch.mjs): the new owner "adds" the existing VIN → vehicles/create with that VIN.
 *  Returns the new owner's contact for the asset. */
export async function moveAsset(s: Session, from: string, to: string, a: { vehicle_id: string }, unit: string): Promise<string> {
  const L = await call(s, `/api/customers/${from}/vehicles?per_page=50`); const v = (L.j?.data?.vehicles || L.j?.data?.collection || []).find((x: any) => x.id === a.vehicle_id || x.unit === unit);
  const ct = await contact(s, to);
  ok(await call(s, '/api/vehicles/create', { company_id: to, customer_id: ct, engine_hours: '', maker_name: 'WESTERN STAR', mileage: '', notes: null, pin_notes: false, unit, vehicle_id: null, vehicle_maker_id: '0464fbc6-ee61-4546-8ad7-4f49626c07a3', vehicle_type_id: null, vin: v?.vin, shouldChangeAll: false }), 'move asset to new owner');
  return ct;
}

/** 16 Dec 2026 (Staging): some customers are STORED with leading spaces ("  ZZBREAK …"). ShopView sorts the Bill To list by the stored name, so they come
 *  first, while the screen shows the name trimmed — an A-to-Z check on screen text then fails for our own reason. This returns the trimmed names whose stored
 *  name starts with whitespace, read from the same call the list makes, so a check can leave them out of its order comparison (they are still listed). */
export async function paddedNames(s: any): Promise<Set<string>> {
  const r = await call(s, '/api/customers/bill-to-options?search=');
  const rows: any[] = Array.isArray(r.j?.data) ? r.j.data : (r.j?.data?.collection ?? []);
  return new Set(rows.map((x) => String(x.name ?? x.label ?? '')).filter((n) => /^\s/.test(n)).map((n) => n.replace(/\s+/g, ' ').trim()));
}
/** How many rows the unfiltered Bill To list holds and how many distinct names among them (Staging has customers with identical names). */
export async function billToOptionCounts(s: any, search = ''): Promise<{ rows: number; distinct: number }> {
  const r = await call(s, '/api/customers/bill-to-options?search=' + encodeURIComponent(search));
  const rows: any[] = Array.isArray(r.j?.data) ? r.j.data : (r.j?.data?.collection ?? []);
  return { rows: rows.length, distinct: new Set(rows.map((x) => String(x.name ?? x.label ?? '').replace(/\s+/g, ' ').trim())).size };
}

/** 16 Dec 2026 (Staging): the name the Remit Payment To box prints for the test location — its custom Remit To address's name when it has one,
 *  else the name of the location it remits to (QA site Fort Worth: "ZZ Remit Fort Worth"; Staging Heavy Duty remits to Staging Lethbridge). */
export async function remitName(s: any): Promise<string> {
  const r = await call(s, '/api/workplaces?per_page=100'); const L: any[] = r.j?.data?.collection ?? r.j?.data ?? [];
  const home = L.find((w) => String(w.id) === process.env.BT_WORKPLACE_ID); if (!home) return 'ZZ Remit';
  const a = home.remitToAddress; if (a && (a.name || a.company_name)) return String(a.name || a.company_name).trim().split(/\s+/).slice(0, 2).join(' ');
  const to = L.find((w) => String(w.id) === String(home.remit_to)); return to ? String(to.name).trim().split(/\s+/).slice(0, 2).join(' ') : 'ZZ Remit';
}
