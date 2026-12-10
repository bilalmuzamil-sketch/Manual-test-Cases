// p93_acct_look.mjs — 10 Dec 2026: what AccountingHub shows on qb1 now that the developer switched it on (13:03 UTC) — ShopHub menu → AccountingHub; onboarding
// screens read only, NOTHING pressed (Go Live waits until the QuickBooks tests are done). Pictures → p93/ (git-ignored).
import { ui } from './btui.mjs';
const u = await ui(); const { p, norm } = u; const o = {};
await u.s.go(process.env.ROUTE || '/workorders'); await p.waitForTimeout(9000); if (!process.env.ROUTE) { await p.getByText('ShopHub').first().click().catch(() => {}); await p.waitForTimeout(1500); }
o.menu = (await p.locator('.q-menu:visible .q-item, .q-menu:visible a').allInnerTexts().catch(() => [])).map(norm); await p.screenshot({ path: 'p93/1-shophub.png' });
if (!process.env.ROUTE) { const ah = p.locator('.q-menu:visible').getByText(/AccountingHub|Accounting/).first(); if (await ah.count()) { await ah.click(); await p.waitForTimeout(10000); } }
o.url = p.url(); o.text = norm(await p.locator('body').innerText()).slice(0, 1500); o.buttons = (await p.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean).slice(0, 40); await p.screenshot({ path: 'p93/' + (process.env.ROUTE || '/x').replace(/W+/g, '_') + '.png' });
console.log(JSON.stringify(o, null, 1)); await u.close?.(); process.exit(0);
