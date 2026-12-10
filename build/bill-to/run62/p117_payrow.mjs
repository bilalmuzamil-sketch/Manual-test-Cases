// p117_payrow.mjs — 10 Dec 2026, Bill To 396670 step 10: open "BT-S10-11 Payer Two"'s Payments tab, expand the $100.00 payment row and read which
// invoice it paid (S12289-20009). Picture appended to ev/396670 (u.keep: no wipe). Usage: node p117_payrow.mjs
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed10.json')); const u = await ui(); const { p, snap, norm } = u; u.test('396670-payrow');
await u.custPage(S['BT-S10-11 Payer Two'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Payments/ }).first().click(); await p.waitForTimeout(5000);
const ex = p.locator('main tbody tr:visible i').filter({ hasText: /^expand_more$/ }); const n = await ex.count(); if (n) { await ex.first().click(); await p.waitForTimeout(3000); }
const rows = (await p.locator('main tbody tr:visible').allInnerTexts()).map(norm); const hit = p.locator('main tbody tr:visible').filter({ hasText: 'S12289-20009' });
console.log(JSON.stringify({ n, rows: rows.slice(0, 6), hit: await hit.count() }));
await snap('payrow', [{ loc: (await hit.count()) ? hit.first() : p.locator('main tbody tr:visible').first(), text: (await hit.count()) ? '$100.00 payment applied to S12289-20009' : 'expanded row' }], 'Step 10: Payments tab of BT-S10-11 Payer Two, payment row opened');
process.exit(0);
