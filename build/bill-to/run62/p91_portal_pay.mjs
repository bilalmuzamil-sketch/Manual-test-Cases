// p91_portal_pay.mjs — 10 Dec 2026: the sv12289 portal as "BT-S16-7 Payer Contact": the invoice list (checkboxes? a "pay several" action?) and what "Pay Now"
// opens on one invoice — WITHOUT paying. Pictures → p90/ (git-ignored). Read-only.
import { portal } from './portallib.mjs';
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); const mask = (t) => t.replace(/[\w.+-]+@shopview\.com/g, '<email>');
const P = await portal('BT-S16-7 Payer Contact'); const p = P.page; const o = {};
o.list = mask(norm(await p.locator('main').first().innerText()).slice(0, 1500)); o.checkboxes = await p.locator('[role=checkbox], input[type=checkbox]').count();
o.listButtons = (await p.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean); await p.screenshot({ path: 'p90/3-list7.png' });
if (o.checkboxes) { await p.locator('[role=checkbox], input[type=checkbox]').first().click(); await p.waitForTimeout(1500); o.afterTickButtons = (await p.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean); o.afterTick = mask(norm(await p.locator('main').first().innerText()).slice(0, 800)); await p.screenshot({ path: 'p90/4-ticked.png' }); }
console.log(JSON.stringify(o, null, 1)); await p.goto(p.url().split('/invoices')[0] + '/invoices'); await p.waitForTimeout(4000); await p.locator('tr').filter({ hasText: 'S12289-20289' }).first().click(); await p.waitForTimeout(5000);
await p.getByRole('button', { name: /Pay Now/i }).first().click(); await p.waitForTimeout(5000); o.payUrl = p.url(); o.pay = mask(norm(await p.locator('body').innerText()).slice(0, 1500)); await p.screenshot({ path: 'p90/5-paynow.png' });
console.log(JSON.stringify(o, null, 1)); await P.close(); process.exit(0);
