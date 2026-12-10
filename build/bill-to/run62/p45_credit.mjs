// p45_credit.mjs — 10 Dec 2026, Bill To 296767/296770/296752/296757: what the "Issue Credit" window asks for (customer Invoices tab button, and the
// invoice's ⋮ → Issue Credit on the Finance tab). Read-only: dumps labels/options/buttons and closes with Escape.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed11.json')); const u = await ui(); const { p, norm, menuItems } = u; const o = {};
const dump = async (tag) => { const d = p.locator('.q-dialog:visible').last(); o[tag] = { text: norm(await d.innerText().catch(() => '')).slice(0, 700), labels: await d.locator('label').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim().slice(0, 40))).catch(() => []), buttons: await d.locator('button').evaluateAll((es) => es.map((e) => e.innerText.trim())).catch(() => []) }; await p.screenshot({ path: `p45-${tag}.png` }); };
await u.custPage(S['BT-S11-8 Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(4000);
await p.locator('button:visible').filter({ hasText: /Issue Credit/i }).first().click({ timeout: 8000 }).catch((e) => { o.e1 = String(e).slice(0, 150); }); await p.waitForTimeout(3000); await dump('tab');
for (let i = 0; i < 3; i++) await p.keyboard.press('Escape'); await p.waitForTimeout(1000);
await u.openJob(`/workorders/${S['S11-8'].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Issue Credit/ }).first().click().catch((e) => { o.e2 = String(e).slice(0, 150); }); await p.waitForTimeout(3000); await dump('fin');
fs.writeFileSync('p45.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape'); process.exit(0);
