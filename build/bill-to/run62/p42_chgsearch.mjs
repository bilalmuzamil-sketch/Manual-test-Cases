// p42_chgsearch.mjs — 10 Dec 2026, Bill To 296783/296784/296786: the Change Customer window's Customer search answers "No results" for "BT-S13-3 Branch Two".
// Records the search request(s) the window sends and their answers, and what a search for "BT-S13-3" offers. Cancels the window; nothing saved.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed13.json')); const u = await ui(); const { p, menuItems } = u; const o = { req: [] };
p.on('response', async (r) => { if (/customer|compan/i.test(r.url()) && r.request().method() === 'GET') o.req.push({ url: r.url().replace(/https:\/\/[^/]+/, '').slice(0, 200), st: r.status(), body: (await r.text().catch(() => '')).slice(0, 400) }); });
await u.openJob(`/workorders/${S['S13-3'].id}`); await p.waitForTimeout(2500);
await p.locator('text=BT-S13-3 Branch One').first().hover(); await p.locator('[data-test-id=customer_card_change_action]').first().click(); await p.waitForTimeout(2500);
const d = p.locator('.q-dialog:visible').last(); const cf = d.locator('label').filter({ hasText: /Customer/ }).first(); await cf.click(); await p.waitForTimeout(2500); o.open = (await menuItems()).slice(0, 8);
o.req = []; await cf.locator('input').pressSequentially('BT-S13-3', { delay: 60 }); await p.waitForTimeout(5000); o.s13 = (await menuItems()).slice(0, 10);
await cf.locator('input').fill(''); await cf.locator('input').pressSequentially('Branch Two', { delay: 60 }); await p.waitForTimeout(5000); o.two = (await menuItems()).slice(0, 10);
fs.writeFileSync('p42.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); process.exit(0);
