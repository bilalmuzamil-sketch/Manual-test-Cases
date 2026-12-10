// p103_sv_custinv.mjs — 10 Dec 2026: the ShopView customer page (Customers > BT-S8-8 Payer) Invoices tab now that AccountingHub is live on qb1 —
// does it list the invoices with tick boxes and a Print button (the route of 296724/296730)? Read only. Pictures → p96/ (git-ignored).
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed08.json')); const u = await ui(); const { p, norm } = u; const o = {}; const key = process.env.KEY || 'BT-S8-8 Payer';
await u.custPage(S[key].id); await p.waitForTimeout(3000); o.url = p.url();
o.tabs = (await p.locator('.q-tab:visible, [role=tab]:visible').allInnerTexts()).map(norm);
await p.locator('.q-tab, [role=tab], a').filter({ hasText: /^\s*Invoices\s*(\(\d+\))?\s*$/ }).first().click().catch((e) => { o.tabErr = String(e).slice(0, 120); }); await p.waitForTimeout(8000); o.url2 = p.url();
o.text = norm(await p.locator('main').innerText()).slice(0, 1200); o.rows = (await p.locator('main tbody tr:visible').allInnerTexts()).map(norm).slice(0, 8);
o.cb = await p.locator('main tbody tr .q-checkbox:visible').count(); o.buttons = (await p.locator('main button:visible').allInnerTexts()).map(norm).filter(Boolean).slice(0, 30); await p.screenshot({ path: 'p96/d1.png' });
console.log(JSON.stringify(o, null, 1)); process.exit(0);
