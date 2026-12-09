// p12_fin.mjs — 9 Dec 2026: the Finance tab of a work order holding two deposits (S5-5) — where the deposits are listed and what each ⋮ / icon offers
// (read only: menus opened and closed with Escape). Output p12/out.json + pictures.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed05.json')); const u = await ui(); const p = u.p; const o = {}; fs.mkdirSync('p12', { recursive: true });
await u.openJob(`/workorders/${S['S5-5'].id}`); await p.waitForTimeout(2000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); await p.screenshot({ path: 'p12/1.png', fullPage: true });
o.body = (await u.body()).slice(0, 2500);
const ic = p.locator('main i, main button').filter({ hasText: /^(more_vert|undo|replay|cancel|delete|history)$/ }); o.n = await ic.count(); o.menus = [];
for (let i = 0; i < o.n; i++) { const el = ic.nth(i); const t = await el.innerText(); const ctx = u.norm(await el.locator('xpath=ancestor::*[self::tr or contains(@class,"row") or contains(@class,"q-item")][1]').innerText().catch(() => '')).slice(0, 160); if (t !== 'more_vert') { o.menus.push({ i, t, ctx }); continue; } await el.click().catch(() => {}); await p.waitForTimeout(1200); o.menus.push({ i, t, ctx, items: await u.menuItems() }); await p.keyboard.press('Escape'); await p.waitForTimeout(600); }
fs.writeFileSync('p12/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); await u.close(); process.exit(0);
