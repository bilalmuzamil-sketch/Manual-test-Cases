// p43_delcust.mjs — 10 Dec 2026, Bill To 296771 (section 12): reach the window that opens after "Delete" in the Confirmation (s12a saw only the
// Confirmation). BT-S12-1 Payer is another customer's default, so the delete must be refused (PRD S12-R1). Nothing is deleted; Escape at the end.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed12.json')); const u = await ui(); const { p, norm } = u; const o = { net: [] };
p.on('response', async (r) => { if (r.request().method() !== 'GET' && /api/.test(r.url()) && !/collect|sentry|touch/.test(r.url())) o.net.push({ m: r.request().method(), url: r.url().replace(/https:\/\/[^/]+/, ''), st: r.status(), txt: (await r.text().catch(() => '')).slice(0, 300) }); });
await u.custPage(S['BT-S12-1 Payer'].id); await p.waitForTimeout(2000); await p.locator('main .q-card').first().locator('i, button').filter({ hasText: /edit_note|edit/ }).first().click(); await p.waitForTimeout(3000);
const ask = p.getByText('Are you sure you want to delete this company?'); const editDel = p.locator('.q-dialog:visible').filter({ hasText: 'Edit Customer' }).locator('button').filter({ hasText: /^\s*Delete\s*$/ }).first();
for (let t = 0; t < 4 && !(await ask.isVisible().catch(() => false)); t++) { await editDel.click(); await ask.waitFor({ state: 'visible', timeout: 5000 }).catch(() => {}); o['try' + t] = await ask.isVisible().catch(() => false); }
const card = p.locator('.q-card, .q-dialog__inner').filter({ has: ask }).last(); o.cardBtns = await card.locator('button').evaluateAll((es) => es.map((e) => e.innerText.trim()));
await card.locator('button').filter({ hasText: /^\s*Delete\s*$/i }).last().click(); const dc = p.getByText('Delete Customer', { exact: true }); await dc.waitFor({ state: 'visible', timeout: 10000 }).catch(() => {});
await p.waitForTimeout(1500); o.after = { dialogs: (await p.locator('.q-dialog:visible').allInnerTexts()).map((t) => norm(t).slice(0, 300)), toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm) };
await p.screenshot({ path: 'p43-after.png' }); fs.writeFileSync('p43.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape'); process.exit(0);
