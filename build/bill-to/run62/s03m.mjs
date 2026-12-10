// s03m.mjs — 10 Dec 2026, Bill To 296642. Precondition: asset BT-S3-21 Unit (owner BT-S3-21 Branch, Bill Invoices To = BT-S3-21 Payer) enrolled in
// "ZZ BT Schedule" (service "ZZ BT Service", every 1 month; p36_sched3.mjs) — done 10 Dec 05:50. Make it DUE: service row ⋮ → "Edit for this unit" →
// last service date 10/01/2026 → Save (p49: the row menu holds Mark complete · Create work order · Pause · Edit for this unit · Remove).
// Test: Maintenance tab (service due) → row ⋮ → "Create work order" → the new work order → Customer card "Bill To". Pictures ev/296642/, facts.json.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p, snap, norm, menuItems } = u; const dlg = () => p.locator('.q-dialog:visible').last(); const o = {};
const F = (k, v) => { o[k] = v; fs.writeFileSync('ev/296642/facts.json', JSON.stringify(o, null, 1)); };
const assetUrl = `/customers/vehicle/${S['S3-21'].vehicle}/maintenance?companyId=${S['BT-S3-21 Branch'].id}`;
const row = () => p.locator('main tr, main .q-item').filter({ hasText: 'ZZ BT Service' }).last();
const rowMenu = async (item) => { await row().locator('i, button').filter({ hasText: /more_vert/ }).last().click(); await p.waitForTimeout(1500); await p.locator('.q-menu:visible .q-item').filter({ hasText: item }).first().click(); await p.waitForTimeout(3000); };
u.test(296642);
try {
  await u.s.go(assetUrl); await p.waitForTimeout(6000); F('rowBefore', norm(await row().innerText()));
  // 10 Dec 2026: "Edit for this unit" has no last-service date (first try); "Mark complete" records a service done ON A DATE — done on 10/01/2026 with
  // an every-1-month interval makes the service due 11/01/2026, i.e. overdue today.
  if (/Jan 9, 2027/.test(o.rowBefore)) { await rowMenu(/Mark complete/); F('completeWindow', norm(await dlg().innerText()).slice(0, 800)); await p.screenshot({ path: 'ev/296642/pre-complete.png' });
    const dt = dlg().locator('input').filter({ hasNot: p.locator('[type=checkbox]') }); F('inputs', await dlg().locator('input').evaluateAll((es) => es.map((e) => [e.type, e.getAttribute('aria-label'), e.value])));
    const d0 = dlg().locator('label').filter({ hasText: /date|Date|completed|Completed/ }).locator('input').first(); if (await d0.count()) { await d0.click(); await d0.fill('10/01/2026'); await d0.press('Tab'); await p.waitForTimeout(800); }
    F('completeFilled', norm(await dlg().innerText()).slice(0, 800)); await dlg().locator('button:enabled').filter({ hasText: /^\s*(Mark complete|Complete|Save|Confirm)\s*$/i }).last().click().catch((e) => F('completeErr', String(e).slice(0, 120))); await p.waitForTimeout(4000);
    for (let i = 0; i < 2 && await dlg().count(); i++) await p.keyboard.press('Escape');
    await u.s.go(assetUrl); await p.waitForTimeout(6000); }
  F('rowDue', norm(await row().innerText())); await snap('maintenance', [{ loc: row(), text: 'ZZ BT Service - ' + (o.rowDue.match(/(Overdue|Due[^A-Z]*)/i)?.[0] || 'due') }], 'Asset BT-S3-21 Unit - Maintenance tab');
  await row().locator('i, button').filter({ hasText: /more_vert/ }).last().click(); await p.waitForTimeout(1500); F('menu', await menuItems());
  await snap('row-menu', [{ loc: p.locator('.q-menu:visible .q-item').filter({ hasText: /Create work order/ }).first(), text: 'Create work order' }], 'The service row menu');
  await p.locator('.q-menu:visible .q-item').filter({ hasText: /Create work order/ }).first().click(); await p.waitForTimeout(5000);
  for (let i = 0; i < 4 && await dlg().count(); i++) { F('dlg' + i, norm(await dlg().innerText()).slice(0, 700)); await snap('window' + i, [{ loc: dlg(), text: 'Create work order window' }], 'After "Create work order"');
    const b = dlg().locator('button:enabled').filter({ hasText: /^\s*(Create|Create Work Order|Create work order|Save|Next|Confirm|OK|Yes)\s*$/i }).last(); if (await b.count()) { await b.click(); await p.waitForTimeout(7000); } else break; }
  F('url', p.url()); for (let i = 0; i < 2; i++) { const nl = dlg(); if (await nl.count()) { F('afterDlg' + i, norm(await nl.innerText()).slice(0, 300)); await p.keyboard.press('Escape'); await p.waitForTimeout(1000); } }
  F('1', norm(await p.locator('main').innerText().catch(() => '')).slice(0, 700));
  await snap('new-wo', [{ loc: p.locator('main').getByText('BT-S3-21 Branch').first(), text: 'New work order for BT-S3-21 Branch' }], 'The new work order');
  const bt = p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); F('2', norm(await bt.innerText().catch(() => '')));
  await snap('card', [{ loc: bt, text: 'Bill To - ' + o['2'] }], 'The new work order - Customer card');
} catch (e) { F('ERR', String(e).slice(0, 400)); await snap('error', [], 'error'); }
console.log(JSON.stringify(o, null, 1).slice(0, 3500)); await u.close?.(); process.exit(0);
