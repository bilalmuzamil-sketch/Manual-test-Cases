// crfix.mjs — 10 Dec 2026, Bill To 296767 precondition repair: crapply.mjs paid S12289-20068 $20.00 in CASH (the credit tick did not hold; playbook 039
// trap 2). (1) Reverse that payment (Payments tab → delete icon → Reason → Reverse). (2) Probe the credit tick: tick the credit row, read every row's
// checkbox state, tick the invoice row, read again, open New Payment and record what the window lists. Does NOT pay. Pictures ev/zz-crfix/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, snap, norm } = u; u.test('zz-crfix', true); const dlg = () => p.locator('.q-dialog:visible').last(); const o = {};
const tab = async (t) => { await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await p.waitForTimeout(4500); };
const rows = () => p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => (e.querySelector('[aria-checked]')?.getAttribute('aria-checked') || '-') + ' | ' + e.innerText.replace(/\s+/g, ' ').trim().slice(0, 90)));
await u.custPage(S['BT-S11-6 Payer'].id);
if (!process.env.SKIP_REV) { await tab('Payments'); o.payBefore = await rows(); const pr = p.locator('main tbody tr:visible').filter({ hasText: '$20.00' }).first();
  await pr.locator('i, button').filter({ hasText: /delete/ }).last().click(); await p.waitForTimeout(2000);
  if (await dlg().count()) { o.confirm = norm(await dlg().innerText()).slice(0, 200); const rs = dlg().locator('label').filter({ hasText: /Reason/ }).first().locator('input, textarea'); if (await rs.count()) await rs.fill('ZZAUTOTEST paid in cash by mistake'); await dlg().locator('button').filter({ hasText: /^\s*(Reverse|Delete|Yes|Confirm)\s*$/i }).last().click(); await p.waitForTimeout(5000); }
  await tab('Payments'); o.payAfter = await rows(); await snap('payments', [], 'Payments after reversing the cash payment'); }
await tab('Invoices'); o.inv0 = await rows();
const cr = p.locator('main tbody tr:visible').filter({ hasText: /CM12289/ }).first(); o.crCells = await cr.locator('td').evaluateAll((es) => es.slice(0, 3).map((e) => e.innerHTML.slice(0, 200)));
await cr.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }).catch((e) => { o.crErr = String(e).slice(0, 120); }); await p.waitForTimeout(1000); o.inv1 = await rows(); await snap('credit-ticked', [], 'Credit row ticked');
const iv = p.locator('main tbody tr:visible').filter({ hasText: 'S12289-20068' }).first(); await iv.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }).catch(() => {}); await p.waitForTimeout(1000); o.inv2 = await rows(); await snap('both-ticked', [], 'Credit and invoice ticked');
o.buttons = await p.locator('main button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click().catch(() => {}); await p.waitForTimeout(3500); o.window = norm(await dlg().innerText().catch(() => '')).slice(0, 700); await snap('window', [], 'New Customer Payment');
fs.writeFileSync('crfix.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3500)); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape');
await u.close?.(); process.exit(0);
