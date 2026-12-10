// p96_acct_pages.mjs — 10 Dec 2026: read AccountingHub pages on qb1 by ROUTES (comma list); text + picture each → p96/<n>.png (git-ignored). Read only.
import { ui } from './btui.mjs';
const u = await ui(); const { p, norm } = u; const o = {}; let n = 0;
for (const r of (process.env.ROUTES || '/accounting/sales/invoices,/accounting/sales/customers,/accounting/reports/ar-aging-summary?as_of=2026-12-10').split(',')) {
  await u.s.go(r); await p.waitForTimeout(9000); n++; o[r] = norm(await p.locator('main').first().innerText().catch(() => p.locator('body').innerText())).slice(0, 2500);
  await p.screenshot({ path: `p96/${n}.png`, fullPage: false }); }
console.log(JSON.stringify(o, null, 1)); process.exit(0);
