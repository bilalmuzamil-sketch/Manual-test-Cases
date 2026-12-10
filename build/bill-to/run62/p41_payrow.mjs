// p41_payrow.mjs — 10 Dec 2026, Bill To 296766 step 5: open the $0.00 payment row on BT-S11-5 Payer's Payments tab to show it is the payment that applied
// the $30.00 deposit to work order BT-S11-5's invoice. Read-only. Picture: ev/296766/Screenshot-P1-payment-open.png
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed11.json')); const u = await ui(); const { p, norm } = u;
await u.custPage(S['BT-S11-5 Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Payments/ }).first().click(); await p.waitForTimeout(4000);
const row = p.locator('main tbody tr').first(); const before = await p.locator('main tbody tr').count();
await p.mouse.click(334, 272); await p.waitForTimeout(3000);
const after = await p.locator('main tbody tr').count(); const txt = await p.locator('main').innerText();
await p.screenshot({ path: 'ev/296766/Screenshot-P1-payment-open.png' }); const bb = await p.locator('main tbody').first().boundingBox();
console.log(JSON.stringify({ before, after, txt: norm(txt).slice(0, 600), box: bb && [bb.x * 2, bb.y * 2, bb.width * 2, bb.height * 2].map(Math.round) })); process.exit(0);
