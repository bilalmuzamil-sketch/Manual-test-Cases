// p69_tabs.mjs — 10 Dec 2026: the IBS Batch Transactions page's tabs before/after clicking "Sent" (s19i could not get back to "Ready To Send").
import { ui } from './btui.mjs'; import fs from 'fs'; const u = await ui(); const { p, norm } = u; fs.mkdirSync('p69', { recursive: true }); const o = {};
await u.s.go('/reports/batch-transactions'); await p.waitForTimeout(6000); o.tabs0 = await p.locator('.q-tab').allInnerTexts(); o.url0 = p.url();
await p.locator('.q-tab').filter({ hasText: 'Sent' }).first().click(); await p.waitForTimeout(4000); o.url1 = p.url(); o.tabs1 = await p.locator('.q-tab').allInnerTexts(); o.text1 = norm(await p.locator('main').innerText()).slice(0, 400); await p.screenshot({ path: 'p69/sent.png' });
console.log(JSON.stringify(o, null, 1)); process.exit(0);
