// jobs.ts — makes the work orders / part sales a precondition sentence describes: customer, Ship To, one part line, labor, Bill To, state (Approved, Complete, invoiced, paid …).
import * as H from './st.js';
import * as A from '../../bill-to/e2e/fixtures/api.js';
import * as Parts from '../../bill-to/e2e/fixtures/parts.js';
import { addPart } from '../../bill-to/e2e/fixtures/parts.js';
import { settleAfterCreateInvoice, clickCreateInvoice, counterSale } from '../../bill-to/e2e/fixtures/ui.js';
import { X, pre, shipOn, custId } from './engine.js';
const Q = '["“]([^"”]+)["”]'; const ok = (r: any, w: string) => { if (r.status >= 300) throw new Error(`${w}: ${r.status} ${JSON.stringify(r.j).slice(0, 250)}`); return r; };
let labourType = '';
async function lt(s: any) { if (labourType) return labourType; const d = (await H.call(s, '/api/labour-types')).j?.data; const a = Array.isArray(d) ? d : d?.collection ?? []; labourType = a[0]?.id || 'a2296198-4fdd-4e99-8829-a3bef455939a'; return labourType; }
/** An ordinary line (no labor time) carrying one part at a fixed sell price. */
export async function partLine(x: X, id: string, price: number, name = 'Part line', o: { labor?: number; status?: string } = {}) {
  const n0 = ((await H.call(x.s, '/api/work-orders/lines/' + id)).j?.data?.collection || []).map((l: any) => l.line_id);
  const body: any = { assigned_techs: [], description: '', line_name: name, tech_assigned_id: null, is_diagnosis: false, is_authorized_to_repair: true, is_parts_required_are_authorized: false, logged_techs: [], deletable: false, time_estimate: '0', tech_time: '0', work_order_id: id, status: o.status || 'authorized', another: false, labour_type_id: await lt(x.s) };
  if (o.labor) Object.assign(body, { fixed_line_total: (o.labor + price).toFixed(2), fixed_line_labor_price: o.labor.toFixed(2), fixed_line_parts_price: price.toFixed(2) });
  const r = ok(await H.call(x.s, '/api/work-orders/lines/create', body), 'line'); const line = r.j?.data?.line_id || ((await H.call(x.s, '/api/work-orders/lines/' + id)).j?.data?.collection || []).map((l: any) => l.line_id).find((l: string) => !n0.includes(l));
  if (price) await addPart(x.s, id, line, price); return line as string; }
export async function complete(x: X, id: string) { await A.completeLines(x.s, id); }
/** Create Invoice on the Finance tab as the admin, left unpaid (the payment window is never closed: that would remove the invoice). */
export async function invoiceUI(x: X, j: { id: string; ps: boolean }) { const p = x.s.page; await H.openJob(p, j.id, j.ps); await p.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await p.waitForTimeout(3500); await clickCreateInvoice(p); await settleAfterCreateInvoice(p); const v = await A.view(x.s, j.id); if (!v.invoice_id) throw new Error('not invoiced: ' + v.status); return v.invoice_id as string; }
export async function buildJob(x: X, t: string, co: string, alias: string, ps: boolean) {
  const unit = t.match(new RegExp(` on (?:asset )?${Q}`))?.[1]; const price = +(t.match(/part (?:is )?sold at \$([\d.]+)/)?.[1] || 0); const labor = +(t.match(/\$([\d.]+) of labor/)?.[1] || 0);
  const inv = /\binvoiced\b/.test(t) && !/not invoiced/.test(t), comp = /Complete and ready to invoice|ready to invoice/.test(t) || inv;
  const w = ps ? await A.partSale(x.s, co) : unit && x.assets[unit] ? await A.workOrderOn(x.s, co, { vehicle_id: x.assets[unit].id, contact_id: x.assets[unit].contact }) : await A.workOrder(x.s, co, 'U' + (Date.now() % 1e6));
  const j = (x.jobs[alias] = { ...w, ps, co }); const bt = t.match(new RegExp(`(?:billed to|with Bill To) ${Q}`)); if (bt) await A.billTo(x.s, w.id, await custId(x, bt[1])); else if (/bills itself/.test(t)) await A.billTo(x.s, w.id, co);
  await shipOn(x, w.id, t.replace(/, invoiced[^(]*/, ' ')); const two = t.match(new RegExp(`two (?:lines|parts), ${Q} and ${Q}`));
  if (ps && (price || comp || two)) { const pr: string[] = []; for (let i = 0; i < (two ? 2 : 1); i++) pr.push(await partSalePart(x, w.id, price || 100)); if (comp) ok(await H.call(x.s, `/api/work-orders/${w.id}/pick-inventory-parts`, { partRequestIds: pr }), 'pick'); }
  else if (two) { await partLine(x, w.id, price || 100, two[1]); await partLine(x, w.id, price || 100, two[2]); }
  else if (price || labor) await partLine(x, w.id, price, 'Part line', { labor }); else if (comp) await partLine(x, w.id, 100);
  if (/whose one line is Approved|in Approved status/.test(t)) { if (!price) await partLine(x, w.id, 100); ok(await H.call(x.s, '/api/work-orders/change-status', { id: w.id, status: 'approved' }), 'approve'); const L = (await H.call(x.s, '/api/work-orders/lines/' + w.id)).j?.data?.collection || []; for (const l of L) await H.call(x.s, '/api/work-orders/lines/change-story', { line_id: l.line_id, tech_story: 'Done as asked', work_order_id: w.id }); }
  if (/in Declined status/.test(t)) ok(await H.call(x.s, '/api/work-orders/change-status', { id: w.id, status: 'declined' }), 'decline');
  if (comp && !/complete/i.test(String((await A.view(x.s, w.id)).status))) await complete(x, w.id); if (inv) { await invoiceUI(x, j); if (/paid in full|, paid/.test(t)) await A.payFull(x.s, w.id); }
  return j; }
const alias = (t: string) => t.match(/\((?:work order|part sale) (ST-[\w-]+)\)/)?.[1];
pre(new RegExp(`^Have an? (?:second )?(?:Estimate |open |No Charge |In Progress |Estimate |Paid )?(work order|part sale) for (?:${Q}|the Counter Sale customer|that customer)`), async (x, m) => { const a = alias(m.input!); if (!a) throw new Error('no alias'); const co = m[2] ? await custId(x, m[2]) : /Counter Sale/.test(m.input!) ? (await counterSale(x.s)).id : x.custs[x.lastC].id; await buildJob(x, m.input!, co, a, m[1] === 'part sale'); });
pre(/^Work at a location whose own tax rate is 5%/, async (x) => { x.vars.loc = 'GST'; });
pre(/^Make sure ["“]Require Review Before Completion["”] is off/, async (x) => { const d = (await H.call(x.s, '/api/organizations/work-order-settings/view')).j?.data; x.notes.push('work order settings ' + JSON.stringify(d).slice(0, 200)); });
/** A part sale's part must be authorized on screen before it can be sold (Bill To playbook). */
export async function partSalePart(x: X, id: string, price: number) { const p = x.s.page; let L = (await H.call(x.s, '/api/work-orders/lines/' + id)).j?.data?.collection || []; if (!L.length) { await A.fixedLine(x.s, id, '0.00'); L = (await H.call(x.s, '/api/work-orders/lines/' + id)).j?.data?.collection || []; }
  await addPart(x.s, id, L[0].line_id, price, false); const pr = Parts.lastPartRequestId;
  await H.openJob(p, id, true); await p.getByRole('tab', { name: /^\s*Parts/ }).first().click(); await p.waitForTimeout(3000); await p.locator('main thead [role=checkbox], main thead .q-checkbox').first().click(); await p.waitForTimeout(800); await p.getByRole('button', { name: /^Authorize$/ }).first().click(); await p.waitForTimeout(3500); return pr; }
