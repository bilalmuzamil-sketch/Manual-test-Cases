// p119_addline.mjs — 11 Dec 2026, Bill To 296631 after Dipesh set S12289-20317 to Complete (invoice + payment kept = old data): read the work order
// (status, Bill To, invoice), then look for the add-a-line action and what it offers. Read-only up to the confirmation; MODE=go presses it and reads the new work order.
import { ui } from './btui.mjs'; import { BT } from './lock5.mjs'; import fs from 'fs';
const o = JSON.parse(fs.readFileSync('seed42.json')); const u = await ui(); const { p, snap, norm } = u; u.test('296631-probe'); const r = {};
await u.openJob(`/workorders/${o.id}`); await p.waitForTimeout(5000);
r.head = norm(await p.locator('main').innerText()).slice(0, 500); r.bt = norm(await BT(p).innerText().catch(() => '')); r.url = p.url();
r.buttons = await p.locator('main button:visible').evaluateAll((bs) => bs.map((b) => b.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 40));
await p.screenshot({ path: 'ev/296631-probe-1.png' });
const add = p.locator('main button:visible').filter({ hasText: /New Line|Add Line|^\s*add\s*$/i }).first(); r.addCount = await add.count();
if (r.addCount) { await add.click(); await p.waitForTimeout(3500); r.after = await p.locator('.q-dialog:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').slice(0, 400))); r.urlAfter = p.url(); await p.screenshot({ path: 'ev/296631-probe-2.png' }); }
fs.writeFileSync('ev/296631-probe.json', JSON.stringify(r, null, 1)); console.log(JSON.stringify(r).slice(0, 2500)); process.exit(0);
