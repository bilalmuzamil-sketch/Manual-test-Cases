// p191_deplabels.mjs — 12 Dec 2026: read the field labels of the "Add Deposit" window on a work order's Finance tab (qb1), for the new S16-R2a test's
// set-up line (reference number and memo). Read-only: the window is closed with Escape, nothing saved.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm, dlg } = u; const o = {}; const id = JSON.parse(fs.readFileSync('p190/out.json')).wo2.id;
await u.openJob(`/workorders/${id}`); await p.waitForTimeout(3000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4000);
await p.locator('button:visible', { hasText: /Add Deposit/i }).first().click(); await p.waitForTimeout(2500); const d = dlg().last();
o.title = norm(await d.locator('.text-h6, .q-card__section').first().innerText().catch(() => ''));
o.labels = (await d.locator('.q-field__label, label').allInnerTexts()).map(norm).filter(Boolean);
o.methods = []; const pm = d.locator('.q-field').filter({ hasText: /Payment Method|Method/i }).first(); if (await pm.count()) { await pm.click(); await p.waitForTimeout(1200); o.methods = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map(norm); await p.keyboard.press('Escape'); }
o.buttons = (await d.locator('button').allInnerTexts()).map(norm).filter(Boolean); await p.screenshot({ path: 'p190/add-deposit.png' });
await p.keyboard.press('Escape'); console.log(JSON.stringify(o, null, 1)); await u.close(); process.exit(0);
