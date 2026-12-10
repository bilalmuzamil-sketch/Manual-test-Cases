// p100_ah_batch.mjs — 10 Dec 2026: AccountingHub Invoices list on qb1 — how to filter by customer, tick rows and find "Print N selected" (batch invoice,
// tests 296724/296730/396674). Read only (opens the filter, ticks two rows, reads the buttons; prints nothing). Pictures → p96/ (git-ignored).
import { ui } from './btui.mjs';
const u = await ui(); const { p, norm } = u; const o = {};
await u.s.go('/accounting/sales/invoices'); await p.waitForTimeout(9000);
o.buttons0 = (await p.locator('main button:visible').allInnerTexts()).map(norm).filter(Boolean).slice(0, 30);
const cf = p.locator('main').getByText(/^Customer$/).first(); await cf.click().catch(() => {}); await p.waitForTimeout(2500);
o.menu = norm(await p.locator('.q-menu:visible, [role=dialog]:visible, [role=listbox]:visible').first().innerText().catch(() => '')).slice(0, 600); o.inputs = await p.locator('.q-menu:visible input, [role=dialog]:visible input').count();
await p.screenshot({ path: 'p96/b1.png' });
const inp = p.locator('.q-menu:visible input, [role=dialog]:visible input').first(); if (await inp.count()) { await inp.fill('BT-S8-8 Payer'); await p.waitForTimeout(3000); o.menu2 = norm(await p.locator('.q-menu:visible').first().innerText().catch(() => '')).slice(0, 400);
  await p.locator('.q-menu:visible .q-item, .q-menu:visible [role=option]').filter({ hasText: 'BT-S8-8 Payer' }).first().click().catch((e) => { o.pickErr = String(e).slice(0, 100); }); await p.keyboard.press('Escape'); await p.waitForTimeout(5000); }
o.rows = (await p.locator('main tbody tr').allInnerTexts()).map(norm).slice(0, 8); await p.screenshot({ path: 'p96/b2.png' });
const cb = p.locator('main tbody tr .q-checkbox:visible'); o.cb = await cb.count();
for (let i = 0; i < Math.min(2, o.cb); i++) { await cb.nth(i).click(); await p.waitForTimeout(800); }
o.buttons1 = (await p.locator('main button:visible').allInnerTexts()).map(norm).filter(Boolean).slice(0, 30); await p.screenshot({ path: 'p96/b3.png' });
console.log(JSON.stringify(o, null, 1)); process.exit(0);
