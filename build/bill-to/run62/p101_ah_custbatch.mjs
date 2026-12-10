// p101_ah_custbatch.mjs — 10 Dec 2026: does AccountingHub's own customer page (Sales > Customers > BT-S8-8 Payer) have an Invoices tab with tick boxes and
// "Print N selected" (the route the batch tests 296724/296730 describe)? Read only — ticks two rows, reads buttons, prints nothing. Pictures → p96/ (git-ignored).
import { ui } from './btui.mjs';
const u = await ui(); const { p, norm } = u; const o = {}; const name = process.env.NAME || 'BT-S8-8 Payer';
await u.s.go('/accounting/sales/customers'); await p.waitForTimeout(8000); await p.locator('main input:visible').first().fill(name); await p.waitForTimeout(5000);
o.found = await p.locator('main tbody tr').filter({ hasText: name }).count();
await p.locator('main tbody tr').filter({ hasText: name }).first().click(); await p.waitForTimeout(8000); o.url = p.url();
o.tabs = (await p.locator('main [role=tab]:visible, main .q-tab:visible').allInnerTexts()).map(norm);
o.text0 = norm(await p.locator('main').innerText()).slice(0, 900); await p.screenshot({ path: 'p96/c1.png' });
const it = p.locator('main [role=tab], main .q-tab').filter({ hasText: /Invoices/ }).first(); if (await it.count()) { await it.click(); await p.waitForTimeout(5000); }
o.rows = (await p.locator('main tbody tr:visible').allInnerTexts()).map(norm).slice(0, 10); const cb = p.locator('main tbody tr .q-checkbox:visible'); o.cb = await cb.count();
for (let i = 0; i < Math.min(2, o.cb); i++) { await cb.nth(i).click(); await p.waitForTimeout(800); }
o.buttons = (await p.locator('main button:visible').allInnerTexts()).map(norm).filter(Boolean).slice(0, 30); await p.screenshot({ path: 'p96/c2.png' });
console.log(JSON.stringify(o, null, 1)); process.exit(0);
