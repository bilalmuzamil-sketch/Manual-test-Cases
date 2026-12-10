// s03m.mjs — 10 Dec 2026, Bill To 296642: precondition — enrol asset BT-S3-21 Unit (owner BT-S3-21 Branch, Bill Invoices To = BT-S3-21 Payer) in
// "ZZ BT Schedule" (service "ZZ BT Service", every 1 month; p36_sched3.mjs). Test — the asset's Maintenance tab → make a work order from the due
// service → the new work order's Customer card Bill To. Records every button on the Maintenance tab. Pictures ev/296642/, facts.json.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p, snap, norm, menuItems } = u; const dlg = () => p.locator('.q-dialog:visible').last(); const o = {};
const F = (k, v) => { o[k] = v; fs.writeFileSync('ev/296642/facts.json', JSON.stringify(o, null, 1)); };
u.test(296642); const assetUrl = `/customers/vehicle/${S['S3-21'].vehicle}/maintenance?companyId=${S['BT-S3-21 Branch'].id}`;
try {
  await u.s.go(assetUrl); await p.waitForTimeout(6000);
  const en = p.locator('button:visible').filter({ hasText: /Enroll in Schedule/ }).first();
  if (await en.count()) { await en.click(); await p.waitForTimeout(3000); await dlg().locator('[data-test-id=select_maintenance_enrolment_schedule]').first().click({ force: true }).catch(() => {}); await p.waitForTimeout(1500);
    F('schedOpts', (await menuItems()).slice(0, 10)); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'ZZ BT Schedule' }).first().click().catch(() => {}); await p.waitForTimeout(1500);
    F('enrollWindow', norm(await dlg().innerText()).slice(0, 800)); await dlg().locator('button:enabled').filter({ hasText: /^\s*Enroll\s*$/ }).last().click().catch((e) => F('enrollErr', String(e).slice(0, 150))); await p.waitForTimeout(5000); }
  await u.s.go(assetUrl); await p.waitForTimeout(6000); F('maint', norm(await p.locator('main').innerText()).slice(0, 1500)); F('buttons', await p.locator('main button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)));
  const mk = p.locator('main button:visible, main a:visible').filter({ hasText: /work order/i }).first(); F('makeBtn', norm(await mk.innerText().catch(() => '')));
  await snap('maintenance', [{ loc: p.locator('main').getByText('ZZ BT Service').first(), text: 'ZZ BT Service - due' }, { loc: mk, text: 'Make a work order from it' }], 'Asset BT-S3-21 Unit - Maintenance tab');
  if (await mk.count()) { const before = p.url(); await mk.click(); await p.waitForTimeout(5000);
    for (let i = 0; i < 4 && await dlg().count(); i++) { F('dlg' + i, norm(await dlg().innerText()).slice(0, 600)); await snap('dialog' + i, [{ loc: dlg(), text: 'Window' }], 'After clicking ' + o.makeBtn); const b = dlg().locator('button:enabled').filter({ hasText: /^\s*(Create|Create Work Order|Save|Next|Confirm|OK|Yes)\s*$/i }).last(); if (await b.count()) { await b.click(); await p.waitForTimeout(6000); } else break; }
    F('url', p.url()); await p.waitForTimeout(3000); const main = norm(await p.locator('main').innerText().catch(() => '')); F('1', main.slice(0, 800));
    await snap('new-wo', [{ loc: p.locator('main').getByText('BT-S3-21 Branch').first(), text: 'New work order for BT-S3-21 Branch' }], 'The new work order');
    const bt = p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); F('2', norm(await bt.innerText().catch(() => '')));
    await snap('card', [{ loc: bt, text: 'Bill To' }], 'The new work order - Customer card'); }
} catch (e) { F('ERR', String(e).slice(0, 400)); await snap('error', [], 'error'); }
console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await u.close?.(); process.exit(0);
