// p49_maintmenu.mjs — 10 Dec 2026, Bill To 296642: asset BT-S3-21 Unit is enrolled in "ZZ BT Schedule" (ZZ BT Service due Jan 9, 2027 — not due).
// List the service row's ⋮ menu and the schedule header's ⋯ menu (how to make it due / make a work order from it). Read-only; Escape. p49/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p49', { recursive: true }); const o = {};
await u.s.go(`/customers/vehicle/${S['S3-21'].vehicle}/maintenance?companyId=${S['BT-S3-21 Branch'].id}`); await p.waitForTimeout(6000);
const row = p.locator('main tr, main .q-item').filter({ hasText: 'ZZ BT Service' }).last(); await row.locator('i, button').filter({ hasText: /more_vert/ }).last().click().catch((e) => { o.e1 = String(e).slice(0, 100); }); await p.waitForTimeout(1500); o.rowMenu = await menuItems(); await p.screenshot({ path: 'p49/1-row-menu.png' }); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
await p.locator('main i, main button').filter({ hasText: /more_horiz/ }).last().click().catch((e) => { o.e2 = String(e).slice(0, 100); }); await p.waitForTimeout(1500); o.schedMenu = await menuItems(); await p.screenshot({ path: 'p49/2-sched-menu.png' }); await p.keyboard.press('Escape');
fs.writeFileSync('p49/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await u.close?.(); process.exit(0);
