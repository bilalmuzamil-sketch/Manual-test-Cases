// p102_ah_filter.mjs — 10 Dec 2026: AccountingHub Invoices list Customer filter — read the menu's option elements after typing a name (to pick one). Read only.
import { ui } from './btui.mjs';
const u = await ui(); const { p, norm } = u; const o = {}; const name = process.env.NAME || 'BT-S8-8 Payer';
await u.s.go('/accounting/sales/invoices'); await p.waitForTimeout(9000);
await p.locator('main button').filter({ hasText: /^Customer/ }).first().click(); await p.waitForTimeout(2500);
const inp = p.locator('.q-menu:visible input').first(); await inp.fill(name); await p.waitForTimeout(3500);
o.html = (await p.locator('.q-menu:visible').first().innerHTML()).replace(/\s+/g, ' ').slice(0, 2500);
console.log(JSON.stringify(o, null, 1)); process.exit(0);
