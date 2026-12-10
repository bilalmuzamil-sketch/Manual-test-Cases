// p97_acct_detail.mjs — 10 Dec 2026: AccountingHub customer page + invoice page layout (search "BT-S18-2 Payer", open; open invoice S-20309), and the
// Finance tab ⋮ menu of invoiced work order BT-S18-5 (where the credit action is). Read only. Pictures → p96/ (git-ignored).
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm } = u; const o = {}; const S = JSON.parse(fs.readFileSync('seedA.json'));
await u.s.go('/accounting/sales/customers'); await p.waitForTimeout(8000); await p.locator('main input:visible').first().fill('BT-S18-2 Payer'); await p.waitForTimeout(5000);
await p.locator('main tbody tr').filter({ hasText: 'BT-S18-2 Payer' }).first().click(); await p.waitForTimeout(8000); o.cust = { url: p.url(), text: norm(await p.locator('main').innerText()).slice(0, 2500) }; await p.screenshot({ path: 'p96/c1.png' });
o.custTabs = (await p.locator('main [role=tab], main .q-tab').allInnerTexts()).map(norm);
await u.s.go('/accounting/sales/invoices'); await p.waitForTimeout(8000); await p.locator('main tbody tr').filter({ hasText: '20309' }).first().click(); await p.waitForTimeout(8000);
o.inv = { url: p.url(), text: norm(await p.locator('main').innerText()).slice(0, 2500) }; await p.screenshot({ path: 'p96/i1.png' });
await u.openJob(`/workorders/${S['BT-S18-5'].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500);
await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1500); o.menu = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map(norm); await p.screenshot({ path: 'p96/m1.png' });
await p.keyboard.press('Escape'); const mv = p.locator('main i:visible').filter({ hasText: /^more_vert$/ }); o.mvCount = await mv.count();
if (o.mvCount > 1) { await mv.first().click(); await p.waitForTimeout(1500); o.menu0 = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map(norm); }
console.log(JSON.stringify(o, null, 1)); process.exit(0);
