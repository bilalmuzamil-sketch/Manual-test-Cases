// t09_assign.mjs — 14 Dec 2026, S7-R3 tier test: put "BT-S7-3 Payer" on tier "BT-S7-3 Tier ZZAUTOTEST" through its customer page (Edit Customer → tier field),
// reading the customer card's Pricing section first. GO=1 saves.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedT.json')); const u = await ui(); const p = u.p; u.test('assign');
await u.custPage(S.Payer.id); const body = await p.locator('main').first().innerText(); const i = body.search(/Pricing|Tier/); console.log('CUST', body.slice(Math.max(0, i - 200), i + 500));
await u.snap('cust');
const ed = p.locator('main button, main .q-icon').filter({ hasText: /^edit_note$/ }).first(); console.log('edit btns', await p.locator('main button, main .q-icon').filter({ hasText: /^edit_note$/ }).count());
await ed.click(); await p.waitForTimeout(2500); const d = u.dlg(); const dt = await d.innerText(); const j = dt.search(/Tier/); console.log('DLG', j, dt.slice(Math.max(0, j - 300), j + 400));
console.log('LABELS', await d.locator('label').allInnerTexts().then(a => a.map(x => x.replace(/\s+/g, ' ')).filter(x => /tier|pric/i.test(x))));
await u.snap('edit');
if (process.env.GO) { const f = d.locator('label').filter({ hasText: /Work Order Tier/ }).first(); await f.click(); await p.waitForTimeout(1200); console.log('OPTS', await u.menuItems());
  await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S7-3 Tier' }).first().click(); await p.waitForTimeout(800);
  const f2 = d.locator('label').filter({ hasText: /Part Sales? Tier/ }).first(); if (await f2.count()) { console.log('PS tier', (await f2.innerText()).replace(/\s+/g,' ')); }
  await u.snap('picked'); await d.getByRole('button', { name: /^Save/ }).first().click(); await p.waitForTimeout(3500); console.log('AFTER', (await p.locator('.q-dialog:visible, .q-notification').allInnerTexts()).join(' || ').slice(0, 600));
  const c2 = p.locator('.q-dialog:visible .q-btn').filter({ hasText: /Save|Confirm|Continue|Yes/ }); if (await c2.count()) { await c2.last().click(); await p.waitForTimeout(3000); }
  await u.custPage(S.Payer.id); const b2 = await p.locator('main').first().innerText(); const k = b2.indexOf('Work Order Tier'); console.log('NOW', b2.slice(k, k + 80).replace(/\s+/g, ' ')); await u.snap('after'); }
process.exit(0);
