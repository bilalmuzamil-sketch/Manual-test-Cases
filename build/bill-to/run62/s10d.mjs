// s10d.mjs — 10 Dec 2026, Bill To 296759 (design: long names in the Invoices tab cells + the payment toast). Records seed10.json S10-9-1 / S10-9-2.
// Tab 1: the no-space payer's Invoices tab (Open only on) at 1536 px; Open only off/on; tick S10-9-1's invoice; New Payment. Tab 2: S10-9-1's Finance tab:
// Reverse → Bill To "BT-S10-9 Other Payer" → Create Invoice. Tab 1: Cash → Make Payment → the toast (step 11 expects M3, which the screen cannot reach —
// sheet question 37; the toast that does show is pictured for its layout). Pictures ev/296759/, facts.json.
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seed10.json')); const u = await ui(); const { p, snap, norm } = u; const o = {};
const NS = 'BT-S10-9 NorthernPlainsHeavyTruckandTrailerRepairServicesWest', SC = 'BT-S10-9 A&B "Fleet" O\'Neil < 2 > Sons'; const k1 = S['S10-9-1'], k2 = S['S10-9-2'];
const F = (k, v) => { o[k] = v; fs.writeFileSync('ev/296759/facts.json', JSON.stringify(o, null, 1)); };
const st = async (id) => { const v = await view(a, id); return { status: v.status, balance: v.invoice_balance, bill_to: v.bill_to_company_name }; };
const rows = () => p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
const heads = () => p.locator('main thead th:visible').evaluateAll((es) => es.map((e) => { const r = e.getBoundingClientRect(); return [e.innerText.trim(), Math.round(r.x), Math.round(r.right)]; }));
const overflow = () => p.locator('main tbody td:visible').evaluateAll((es) => es.filter((e) => e.scrollWidth > e.clientWidth + 1 || [...e.querySelectorAll('*')].some((c) => c.getBoundingClientRect().right > e.getBoundingClientRect().right + 1)).map((e) => e.innerText.trim().slice(0, 60)));
const openOnly = () => p.locator('main').getByText('Open only').first();
u.test(296759);
try {
  F('pre', { k1: await st(k1.id), k2: await st(k2.id) });
  await u.custPage(S[NS].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(4500);
  await p.setViewportSize({ width: 1536, height: 900 }); await p.waitForTimeout(2500);
  F('1', { rows: await rows(), heads: await heads(), overflow: await overflow(), pageScrollX: await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth) });
  const c1 = p.locator('main tbody tr:visible').filter({ hasText: k1.number }).first().locator('td').filter({ hasText: 'Northern Plains' }).first();
  await snap('1536', [{ loc: p.locator('main thead').first(), text: 'Every column header visible' }, { loc: c1, text: 'Long name inside its Customer cell' }], 'No-space payer - Invoices tab, 1536 px, Open only on');
  const sw = p.locator('main .q-toggle').filter({ hasText: 'Open only' }).first(); await (await sw.count() ? sw : openOnly()).click(); await p.waitForTimeout(4000);
  F('2', { rows: await rows(), heads: await heads(), overflow: await overflow() }); const c2 = p.locator('main tbody tr:visible').filter({ hasText: k2.number }).first().locator('td').filter({ hasText: 'Sons' }).first();
  await snap('open-off', [{ loc: c2, text: 'A&B "Fleet" O\'Neil < 2 > Sons - as typed, inside its cell' }, { loc: p.locator('main thead').first(), text: 'Headers in place' }], 'Open only off');
  await (await sw.count() ? sw : openOnly()).click(); await p.waitForTimeout(4000); F('3', { rows: await rows(), heads: await heads() }); await snap('open-on', [{ loc: p.locator('main thead').first(), text: 'Customer column still shows, headers in place' }], 'Open only on again');
  const r = p.locator('main tbody tr:visible').filter({ hasText: k1.number }).first(); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(1000); F('4', 'ticked'); await snap('tick', [{ loc: r, text: 'Ticked' }], 'Invoice ticked');
  await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last(); F('5', norm(await d.innerText()).slice(0, 400)); await snap('window', [{ loc: d, text: 'New Customer Payment - ' + k1.number }], 'New Customer Payment');
  const q = await p.context().newPage(); await q.setViewportSize({ width: 1440, height: 900 }); const shot = async (tag) => q.screenshot({ path: `ev/296759/Tab2-${tag}.png` });
  await q.goto(`https://qb1.qa.shopview.com/workorders/${k1.id}`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(7000); for (let i = 0; i < 2 && await q.locator('.q-dialog:visible').count(); i++) { await q.keyboard.press('Escape'); await q.waitForTimeout(600); }
  await q.locator('.q-tab', { hasText: 'Finance' }).first().click(); await q.waitForTimeout(5000);
  await q.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await q.waitForTimeout(1200); await q.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }).first().click(); await q.waitForTimeout(2500); await shot('6-confirm');
  await q.locator('.q-dialog:visible').last().locator('button').filter({ hasText: /^\s*Reverse\s*$/ }).last().click().catch(() => {}); await q.waitForTimeout(5000); F('6', await st(k1.id)); await shot('6-reversed');
  const BT = q.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); F('7', { text: norm(await BT.innerText()), locked: await BT.locator('input').first().isDisabled().catch(() => null) }); await shot('7-card');
  await BT.click(); await q.waitForTimeout(2000); await BT.locator('input').fill('BT-S10-9 Other Payer'); await q.waitForTimeout(2500); await q.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S10-9 Other Payer' }).first().click(); await q.waitForTimeout(3000);
  F('8', norm(await BT.innerText())); await shot('8-picked'); await q.locator('button:visible', { hasText: 'Create Invoice' }).first().click(); await q.waitForTimeout(6000); for (let i = 0; i < 3 && await q.locator('.q-dialog:visible').count(); i++) { await q.keyboard.press('Escape'); await q.waitForTimeout(800); }
  F('9', await st(k1.id)); await shot('9-invoiced'); await p.bringToFront();
  await d.locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(() => {}); await p.waitForTimeout(800); F('10', 'Cash');
  await d.locator('button').filter({ hasText: /^\s*Make Payment\s*$/i }).last().click(); await p.waitForTimeout(900); const toasts = (await p.locator('.q-notification').allInnerTexts()).map(norm);
  const tb = await p.locator('.q-notification').evaluateAll((es) => es.map((e) => { const r = e.getBoundingClientRect(); const over = [...e.querySelectorAll('*')].some((c) => c.getBoundingClientRect().right > r.right + 1); return { right: Math.round(r.right), vw: innerWidth, over }; }));
  F('11', { toasts, boxes: tb }); await snap('toast', [{ loc: p.locator('.q-notification').first(), kind: 'bad', text: 'Not the expected message - see the result' }], 'After Make Payment');
} catch (e) { F('ERR', String(e).slice(0, 400)); await snap('error', [], 'error'); }
console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await u.close?.(); process.exit(0);
