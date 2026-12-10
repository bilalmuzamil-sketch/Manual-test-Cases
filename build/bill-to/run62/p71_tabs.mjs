// p71_tabs.mjs — 10 Dec 2026: customer page tab elements (296852 clicked the card's "Assets" counter); BT-REG-6 Fleet's Invoices / Work Orders tabs after a long wait (296857);
// where a customer's available credit shows (296855: Invoices tab, Payments tab, the New Payment window).
import { ui } from './btui.mjs'; import fs from 'fs'; const S = JSON.parse(fs.readFileSync('seedreg.json')); const u = await ui(); const { p, norm } = u; fs.mkdirSync('p71', { recursive: true }); const o = {};
await u.custPage(S['BT-REG-6 Fleet'].id); await p.waitForTimeout(3000); o.tabs = await p.locator('.q-tab').allInnerTexts(); o.tabCls = await p.locator('main .q-tab, main [role=tab]').count();
const tabClick = async (name) => { const t = (await p.locator('.q-tab').allInnerTexts()).map((x) => x.trim()); const i = t.findIndex((x) => new RegExp('^' + name + '( \\(\\d+\\))?$').test(x)); o['idx ' + name] = i; if (i >= 0) { await p.locator('.q-tab').nth(i).click(); await p.waitForTimeout(9000); } };
await tabClick('Invoices'); o.inv = { url: p.url(), rows: await p.locator('main tbody tr:visible').allInnerTexts() }; await p.screenshot({ path: 'p71/reg6-invoices.png' });
await tabClick('Work Orders'); o.wo = { url: p.url(), rows: await p.locator('main tbody tr:visible').allInnerTexts(), chips: norm(await p.locator('main').innerText()).slice(0, 300) }; await p.screenshot({ path: 'p71/reg6-wo.png' });
await u.custPage(S['BT-REG-1 Payer'].id); await tabClick('Assets'); o.payerAssets = await p.locator('main tbody tr:visible').allInnerTexts();
await u.custPage(S['BT-REG-4 Branch'].id); await tabClick('Invoices'); o.credInv = norm(await p.locator('main').innerText()).slice(0, 600); await tabClick('Payments'); o.credPay = norm(await p.locator('main').innerText()).slice(0, 600);
console.log(JSON.stringify(o, null, 1).slice(0, 5000)); process.exit(0);
