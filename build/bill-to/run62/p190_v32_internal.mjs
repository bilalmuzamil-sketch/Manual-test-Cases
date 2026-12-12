// p190_v32_internal.mjs — 12 Dec 2026, Bill To PRD v32 S6-R3 (new sentence): "While a deposit is held, Change Customer is also refused when the new
// customer is internal, even if the Bill To stays the same". Seeds on qb1: BT-S6-30 Old (with a hand-picked Bill To BT-S6-30 Payer and a $10.00 deposit),
// BT-S6-30 Internal (internal customer, saved with the Edit Customer body recorded in p53/out.json), BT-S6-30 Other (regular, the positive control on a
// second work order). Then on screen: Change Customer to the internal customer (expect refusal) and, as control, to the regular one (expect it goes through).
import { session, customer, asset, workOrder, approve, billTo, deposit, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const T = String(Date.now() % 10000); const o = { T }; const F = (k, v) => { o[k] = v; fs.writeFileSync('p190/out.json', JSON.stringify(o, null, 1)); console.log(k, JSON.stringify(v).slice(0, 300)); }; fs.mkdirSync('p190', { recursive: true });
const N = { old: `BT-S6-30 Old ${T}`, payer: `BT-S6-30 Payer ${T}`, internal: `BT-S6-30 Internal ${T}`, other: `BT-S6-30 Other ${T}` };
const c = {}; for (const [k, n] of Object.entries(N)) c[k] = await customer(a, n); F('customers', c);
for (const k of ['payer', 'internal', 'other']) { const ct = await a.call('/api/contacts/create', { company_id: c[k].id, first_name: 'ZZ', last_name: k }); F('contact-' + k, ct.status); }
const P = JSON.parse(fs.readFileSync('p53/out.json')); const tpl = JSON.parse(P.custReqs.find((r) => /customers\/change/.test(r.url)).body);
const ri = await a.call('/api/customers/change', { ...tpl, id: c.internal.id, name: N.internal }); const gi = await a.call(`/api/customers/${c.internal.id}`); F('internal', [ri.status, JSON.stringify(gi.j).match(/"internal":[a-z]+/)?.[0]]);
const wos = []; for (let i = 1; i <= 2; i++) { const as = await asset(a, c.old.id, `S6-30-${i}`); const w = await workOrder(a, c.old.id, as.vehicle_id, as.contact_id); const id = w.id || w.work_order_id || w; const ap = await approve(a, id); const bt = await billTo(a, id, c.payer.id); const dp = await deposit(a, id, 10); const v = await view(a, id); wos.push({ id, number: v.display_number }); F('wo' + i, { id, number: v.display_number, ap, bt, dp: dp.status, cust: v.company_name, bill: v.bill_to_company_name, status: v.status }); }
const u = await ui(); const { p, snap, norm, dlg } = u; u.test('v32-int'); const toasts = []; p.on('console', () => {});
const chBtn = () => p.locator('[data-test-id=customer_card_change_action]').first();
async function tryChange(wo, name, tag) { await u.openJob(`/workorders/${wo.id}`); await p.waitForTimeout(3000);
  await p.locator('.q-card.card-action-wrapper').filter({ has: chBtn() }).first().hover(); await p.waitForTimeout(900); await chBtn().click(); await p.waitForTimeout(2500); const d = dlg().last();
  const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await p.waitForTimeout(1200); await cf.locator('input').fill(''); await p.keyboard.press('Control+A'); await p.keyboard.press('Backspace'); await cf.locator('input').pressSequentially(name, { delay: 40 }); await p.waitForTimeout(2500);
  const opts = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map(norm); await p.locator('.q-menu:visible .q-item').filter({ hasText: name }).first().click(); await p.waitForTimeout(1500);
  const af = d.locator('label').filter({ hasText: /Asset/ }).first(); if (await af.count()) { await af.click(); await p.waitForTimeout(1500); const op = p.locator('.q-menu:visible .q-item').first(); if (await op.count()) { await op.click(); await p.waitForTimeout(1000); } else await p.keyboard.press('Escape'); }
  await snap(tag + '-picked', [{ loc: d, text: `Change Customer: ${name} picked` }], `Change Customer window, "${name}" picked`);
  await d.getByRole('button', { name: /update customer/i }).last().click(); await p.waitForTimeout(800);
  const t1 = (await p.locator('.q-notification').allInnerTexts()).map(norm); await p.waitForTimeout(1700); const t2 = (await p.locator('.q-notification').allInnerTexts()).map(norm);
  const conf = await dlg().filter({ hasText: /Confirm|sure|Continue/i }).count();
  await snap(tag + '-after', [{ loc: p.locator('.q-notification').first(), text: (t2[0] || t1[0] || 'no message').slice(0, 90) }], `After Update Customer (${name})`);
  const v = await view(a, wo.id); return { options: opts.slice(0, 6), toast: [...new Set([...t1, ...t2])], confirmDialog: conf, after: { cust: v.company_name, bill: v.bill_to_company_name, status: v.status } }; }
try { F('internal-change', await tryChange(wos[0], N.internal, 'internal')); await p.keyboard.press('Escape'); F('control-change', await tryChange(wos[1], N.other, 'control')); }
catch (e) { F('ERR', String(e).slice(0, 300)); await snap('error', [], 'error'); }
await u.close(); process.exit(0);
