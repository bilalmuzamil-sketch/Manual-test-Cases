// s07e.mjs — 9 Dec 2026, Bill To run 62: rerun of 296691 / 296692 ("PO is required"). s07b stopped because "Create Invoice" is DISABLED while
// Customer PO is empty (it tried to click it). Here: read the disabled button + its tooltip, then type the PO (296691) / invoice the other work order (296692).
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed07.json')); const a = await session(); const u = await ui(); const { p, snap } = u;
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
const ci = () => p.locator('button:visible', { hasText: 'Create Invoice' }).first(); const po = () => p.locator('main input[placeholder*="Customer PO" i]:visible, main input[aria-label*="Customer PO" i]:visible').first();
const fin = async () => { await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); };
const open = async (k) => { await u.openJob(`/workorders/${S[k].id}`); await p.waitForTimeout(1500); };
const ciState = async () => ({ count: await ci().count(), disabled: await ci().evaluate((e) => e.disabled || e.getAttribute('aria-disabled') === 'true').catch(() => null), po: await po().inputValue().catch(() => null) });
const hover = async () => { const bb = await ci().boundingBox(); if (bb) { await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(1200); } return norm(await p.locator('.q-tooltip:visible').first().innerText().catch(() => '')); };
const create = async () => { await ci().click(); await p.waitForTimeout(2500); const toasts = await p.locator('.q-notification:visible').allInnerTexts().catch(() => []); return toasts.map(norm); };
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean);
async function T(item, fn) { if (ONLY.length && !ONLY.includes(String(item))) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } console.log(item, 'done'); }
await T(296691, async () => {
  await open('S7-6'); F(296691, 1, norm(await p.locator('main .q-card').nth(1).innerText().catch(() => '')).slice(0, 80)); await snap('open', [{ loc: p.locator('main .q-card').nth(1), text: 'BT-S7-6 Branch' }], 'Work order BT-S7-6');
  await fin(); F(296691, 2, await ciState()); const tip = await hover(); F(296691, 3, { tip, ...(await ciState()), status: (await view(a, S['S7-6'].id)).status });
  await snap('refused', [{ loc: po(), text: 'Customer PO empty' }, { loc: ci(), text: 'Create Invoice disabled' }, { loc: p.locator('.q-tooltip:visible').first(), text: 'Tooltip' }], 'Finance tab, Customer PO empty');
  await po().click(); await po().fill('BT-S7-6 PO 1001'); await p.keyboard.press('Tab'); await p.waitForTimeout(3000); F(296691, 4, await ciState()); await snap('po', [{ loc: po(), text: 'BT-S7-6 PO 1001' }, { loc: ci(), text: 'Create Invoice' }], 'Customer PO typed');
  const t = await create(); await p.waitForTimeout(2500); const w = await view(a, S['S7-6'].id); F(296691, 5, { toasts: t, status: w.status, invoice: !!w.invoice_id, po: w.customer_po || w.po_number || null });
  await p.goto(p.url()); await p.waitForTimeout(6000); await fin(); await snap('invoiced', [{ loc: p.locator('main').getByText(/Invoice:/).first(), text: 'Invoice created' }], 'Finance tab after Create Invoice'); });
await T(296692, async () => {
  await open('S7-7-2'); await snap('wo2', [{ loc: p.locator('main .q-card').nth(1), text: 'BT-S7-7 Branch (bills itself)' }], 'Work order BT-S7-7-2');
  await fin(); F(296692, 2, await ciState()); const tip = await hover(); F(296692, 3, { tip, ...(await ciState()), status: (await view(a, S['S7-7-2'].id)).status });
  await snap('refused', [{ loc: po(), text: 'Customer PO empty' }, { loc: ci(), text: 'Create Invoice disabled' }, { loc: p.locator('.q-tooltip:visible').first(), text: 'Tooltip' }], 'Work order BT-S7-7-2, Finance tab');
  await open('S7-7-1'); await snap('wo1', [{ loc: p.locator('main .q-card').nth(1), text: 'BT-S7-7 Branch, billed to BT-S7-7 Payer' }], 'Work order BT-S7-7-1');
  await fin(); F(296692, 5, await ciState()); await snap('finance1', [{ loc: po(), text: 'Customer PO empty' }, { loc: ci(), text: 'Create Invoice enabled' }], 'Work order BT-S7-7-1, Finance tab');
  const t = await create(); await p.waitForTimeout(2500); const w = await view(a, S['S7-7-1'].id); F(296692, 6, { toasts: t, status: w.status, invoice: !!w.invoice_id });
  await p.goto(p.url()); await p.waitForTimeout(6000); await fin(); await snap('invoiced', [{ loc: p.locator('main').getByText(/Invoice:/).first(), text: 'Invoice created, Customer PO empty' }], 'Finance tab after Create Invoice'); });
await u.close?.(); process.exit(0);
