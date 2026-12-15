// api.ts — Bill To e2e: create test records through the SAME calls the app's screens make (the hand-run scripts' btapi.mjs, ported).
// Every call goes through the signed-in browser context (cookies + x-location-id of the shop picked at sign-in). Records are named "BT-…"
// plus a run stamp so each run makes its own data and never depends on what an earlier run left (the QA site's data drifts, L0836).
import type { Session } from './boot.js';
import { APIH } from './boot.js';

export const STAMP = process.env.BT_STAMP || String(Date.now() % 100000);   // one stamp per run; names stay unique
export const nm = (base: string) => `${base} ${STAMP}`;

export async function call(s: Session, path: string, body?: unknown, method?: string): Promise<{ status: number; j: any }> {
  const m = method || (body === undefined ? 'GET' : 'POST');
  const headers: Record<string, string> = { Accept: 'application/json', 'x-location-id': process.env.BT_WORKPLACE_ID || '' };
  if (body !== undefined) headers['Content-Type'] = 'application/json';
  const r = await s.ctx.request.fetch(`https://${APIH}${path}`, { method: m, headers, data: body === undefined ? undefined : JSON.stringify(body), ignoreHTTPSErrors: true });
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
export async function setCustomer(s: Session, id: string, name: string, extra: Record<string, unknown> = {}) {
  return ok(await call(s, '/api/customers/change', { ...customerBody(name, extra), id, tax: { id: null, isEnabledLabor: false, isEnabledParts: false, isEnabledShopSupplies: false }, internal: false, default_internal_category_key: null }), 'change customer ' + name);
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
