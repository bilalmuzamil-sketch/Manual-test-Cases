// p29_maint.mjs — 10 Dec 2026, Bill To 296642 route: Settings > Maintenance (schedules on qb1?), then asset BT-S3-21 Unit → Maintenance tab → "Enroll in
// Schedule": what the window asks. Read-only except opening windows (Escape, no Save). Pictures + out.json in p29/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p29', { recursive: true }); const o = {}; let k = 0;
const shot = async (t) => { k++; await p.screenshot({ path: `p29/${k}-${t}.png` }); }; const W = () => fs.writeFileSync('p29/out.json', JSON.stringify(o, null, 1));
await u.s.go('/administration/settings'); await p.waitForTimeout(3500); const ml = p.locator('a, .q-item').filter({ hasText: /^\s*Maintenance\s*$/ }).first(); await ml.click().catch(() => {}); await p.waitForTimeout(4000);
o.settings = { url: p.url(), text: norm(await p.locator('main').innerText()).slice(0, 1500) }; await shot('settings-maint'); W();
await u.s.go(`/customers/vehicle/${S['S3-21'].vehicle}/maintenance?companyId=${S['BT-S3-21 Branch'].id}`); await p.waitForTimeout(4000);
if (!/maintenance/.test(p.url())) { await p.locator('.q-tab, [role=tab]').filter({ hasText: /Maintenance/ }).first().click().catch(() => {}); await p.waitForTimeout(3000); }
o.asset = { url: p.url(), text: norm(await p.locator('main').innerText()).slice(0, 1200) }; await shot('asset-maint'); W();
const en = p.locator('main button').filter({ hasText: /Enroll in Schedule/ }).first(); if (await en.count()) { await en.click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
  o.enroll = { text: norm(await d.innerText().catch(() => '')).slice(0, 1500), labels: await d.locator('label').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())) }; await shot('enroll');
  const sel = d.locator('label').first(); await sel.click().catch(() => {}); await p.waitForTimeout(2000); o.enrollOptions = await menuItems(); await shot('enroll-options'); await p.keyboard.press('Escape'); await p.keyboard.press('Escape'); }
W(); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await u.close?.(); process.exit(0);
