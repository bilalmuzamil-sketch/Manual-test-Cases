// p44_paywin.mjs — 10 Dec 2026, Bill To 296753/296839: the "New Customer Payment" window's fields (s10a/s20a could not find Payment Method / amount).
// Opens BT-S10-4 Payer → Invoices → ticks two rows → New payment; dumps labels/inputs/buttons; opens the Payment Method list; closes WITHOUT paying.
// Also: the A/R Aging "Customer" filter — what opens when clicked. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed10.json')); const u = await ui(); const { p, norm, menuItems } = u; const o = {};
await u.custPage(S['BT-S10-4 Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(4000);
const rows = p.locator('main tbody tr:visible'); o.boxes = await rows.count(); for (let i = 0; i < Math.min(2, o.boxes); i++) { const r = rows.nth(i); await r.hover().catch(() => {}); await r.locator('.q-checkbox, [role=checkbox]').first().click({ force: true }); await p.waitForTimeout(600); }
await p.locator('button:visible').filter({ hasText: /New Payment/i }).first().click({ timeout: 8000 }).catch((e) => { o.npErr = String(e).slice(0, 200); }); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
o.labels = await d.locator('label').evaluateAll((es) => es.map((e) => ({ t: e.innerText.replace(/\s+/g, ' ').trim().slice(0, 40), cls: e.className.slice(0, 50), input: !!e.querySelector('input') })));
o.inputs = await d.locator('input').evaluateAll((es) => es.map((e) => ({ type: e.type, val: e.value, aria: e.getAttribute('aria-label'), ph: e.placeholder, vis: !!e.offsetWidth })));
o.buttons = await d.locator('button').evaluateAll((es) => es.map((e) => e.innerText.trim()));
const pm = d.getByText('Payment Method', { exact: true }).first(); await pm.click().catch((e) => { o.pmErr = String(e).slice(0, 200); }); await p.waitForTimeout(1500); o.pmOpts = await menuItems();
await p.screenshot({ path: 'p44-paywin.png' }); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape');
await u.s.go('/reports/ar-aging-summary'); await p.waitForTimeout(8000); await p.getByText(/Customer: All customers/).first().click({ timeout: 8000 }).catch((e) => { o.fErr = String(e).slice(0, 200); }); await p.waitForTimeout(2000);
o.filter = { menu: await menuItems(), inputs: await p.locator('.q-menu:visible input, .q-dialog:visible input').evaluateAll((es) => es.map((e) => ({ type: e.type, ph: e.placeholder }))) };
await p.screenshot({ path: 'p44-filter.png' }); fs.writeFileSync('p44.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); process.exit(0);
