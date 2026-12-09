// p06_probe.mjs — 9 Dec 2026: record the calls the app makes when the work order "Bill To" field is changed, and when a part sale is created and its Bill To changed.
import { ui } from './btui.mjs'; import fs from 'fs'; import { session } from './btapi.mjs';
const a = await session(); const sd = JSON.parse(fs.readFileSync('seed01.json', 'utf8')); const u = await ui(); const p = u.p; const reqs = [];
p.on('request', (r) => { if (r.method() !== 'GET' && /\/api\//.test(r.url())) reqs.push([r.method(), r.url().replace(/^https:\/\/[^/]+/, ''), (r.postData() || '').slice(0, 400)]); });
const W = sd['BT-S1-4 Branch'].wo; await u.openJob(`/workorders/${W.id}`);
const f = p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); await f.click(); await p.waitForTimeout(1500); await f.locator('input').fill('BT-S1-4 Payer Two'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S1-4 Payer Two' }).first().click(); await p.waitForTimeout(3000);
console.log('WO field now:', (await f.innerText()).replace(/\s+/g, ' '));
await f.click(); await p.waitForTimeout(1500); await f.locator('input').fill('BT-S1-4 Payer One'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-S1-4 Payer One' }).first().click(); await p.waitForTimeout(3000);
console.log(JSON.stringify(reqs.filter((r) => !/notification|tracking|log/i.test(r[1])).slice(0, 12), null, 0));
const ps = reqs.length; await u.custPage(sd['BT-S1-4 Branch'].id); await p.locator('text=Part Sales').first().click(); await p.waitForTimeout(2000); await p.getByRole('button', { name: /new part sale/i }).first().click(); await p.waitForTimeout(2000); await u.dlg().getByRole('button', { name: /^save$/i }).click(); await p.waitForTimeout(5000);
console.log('PS url', p.url()); console.log(JSON.stringify(reqs.slice(ps).filter((r) => !/notification|tracking/i.test(r[1])).slice(0, 8)));
await u.close(); process.exit(0);
