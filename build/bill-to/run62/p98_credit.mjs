// p98_credit.mjs — 10 Dec 2026: the work order Finance tab "Issue Credit" window (BT-S18-5): untick "Parts are being returned" and list its fields. Read only (Cancel).
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm } = u; const S = JSON.parse(fs.readFileSync('seedA.json')); const o = {}; const dlg = () => p.locator('.q-dialog:visible').last();
await u.openJob(`/workorders/${S['BT-S18-5'].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4500);
await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Issue Credit\s*$/ }).first().click(); await p.waitForTimeout(3000);
o.before = norm(await dlg().innerText()); await dlg().getByText('Parts are being returned').click(); await p.waitForTimeout(2000); o.after = norm(await dlg().innerText());
o.inputs = await dlg().locator('input, textarea').evaluateAll((els) => els.map((e) => [e.type, e.getAttribute('aria-label'), e.closest('label')?.innerText.replace(/\s+/g, ' ').slice(0, 60), e.value]));
await p.screenshot({ path: 'p96/credit.png' }); await dlg().locator('button').filter({ hasText: /^\s*Cancel\s*$/ }).click(); console.log(JSON.stringify(o, null, 1)); process.exit(0);
