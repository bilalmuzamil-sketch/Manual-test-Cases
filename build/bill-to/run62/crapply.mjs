// crapply.mjs — 10 Dec 2026, Bill To 296767 precondition: use the $20.00 credit issued from S12289-20072 (S11-6-1b, CM on BT-S11-6 Payer) toward
// BT-S11-6 Payer's second invoice S12289-20068 ($50.00). Playbook 039: on the Payer's Invoices tab tick the CREDIT row AND the invoice row → New Payment
// → put 20.00 in the invoice's Payment box → Payment method → Make Payment. Pictures ev/zz-crapply/. Writes seedcr.json S11-6-2.applied (merge-save).
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const save = () => { const F = JSON.parse(fs.readFileSync('seedcr.json')); F['S11-6-2'] = S['S11-6-2']; fs.writeFileSync('seedcr.json', JSON.stringify(F, null, 1)); };
const u = await ui(); const { p, snap, norm } = u; u.test('zz-crapply', true); const dlg = () => p.locator('.q-dialog:visible').last(); const o = S['S11-6-2'].applied = {};
const posts = []; p.on('response', async (r) => { if (r.request().method() === 'POST' && /payment/i.test(r.url())) posts.push({ url: r.url().replace(/https:\/\/[^/]+/, ''), st: r.status(), body: (await r.text().catch(() => '')).slice(0, 300) }); });
await u.custPage(S['BT-S11-6 Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(5000);
o.rows = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
for (const re of [/CM12289/, /S12289-20068/]) { const r = p.locator('main tbody tr:visible').filter({ hasText: re }).first(); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }).catch(() => {}); await p.waitForTimeout(800); }
await snap('ticked', [], 'BT-S11-6 Payer Invoices tab - credit and S12289-20068 ticked');
await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click(); await p.waitForTimeout(3500); o.window = norm(await dlg().innerText()).slice(0, 600);
const row = dlg().locator('tr').filter({ hasText: 'S12289-20068' }).first(); const amt = row.locator('td input').last(); await amt.fill('20').catch(() => {}); await amt.press('Tab').catch(() => {}); await p.waitForTimeout(1000);
await dlg().locator('input[aria-label="Payment method"]').click({ force: true }); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Cash/i }).first().click().catch(() => {}); await p.waitForTimeout(800);
o.ready = norm(await dlg().innerText()).slice(0, 700); if (!/Fully consumed|CM12289/.test(o.ready)) { console.log('credit not listed - not paying', o.ready); process.exit(1); } await snap('window', [], 'New Customer Payment - credit $20.00 toward S12289-20068');
const mk = dlg().locator('button:enabled').filter({ hasText: /^\s*Make Payment\s*$/i }).last(); o.btn = await mk.count(); if (o.btn) { await mk.click(); await p.waitForTimeout(5000); }
await snap('after', [], 'After Make Payment'); o.posts = posts; save(); console.log(JSON.stringify(o).slice(0, 2500));
await u.close?.(); process.exit(0);
