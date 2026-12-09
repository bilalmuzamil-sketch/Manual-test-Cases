// p13_dep.mjs — 9 Dec 2026: where a deposit is reversed — "BT-S5-5 Payer" customer page, Deposits tab: rows, icons and their tooltips (read only).
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed05.json')); const u = await ui(); const p = u.p; const o = {}; fs.mkdirSync('p13', { recursive: true });
const pid = (await import('./btapi.mjs')); const a = await pid.session(); const r = await a.call('/api/customers?search=' + encodeURIComponent('BT-S5-5 Payer')); o.search = JSON.stringify(r.j).slice(0, 300);
const id = JSON.parse(fs.readFileSync('seed05.json'))['BT-S5-5 Payer'].id; await u.custPage(id); await p.waitForTimeout(2000);
o.tabs = await p.locator('.q-tab').allInnerTexts(); const dt = p.locator('.q-tab', { hasText: /Deposits/ }).first(); if (await dt.count()) { await dt.click(); await p.waitForTimeout(4000); }
o.url = p.url(); o.body = (await u.body()).slice(0, 1800); await p.screenshot({ path: 'p13/1.png' });
const ic = p.locator('main tbody tr i, main tbody tr button'); o.icons = [];
for (let i = 0; i < Math.min(await ic.count(), 12); i++) { const el = ic.nth(i); const t = await el.innerText().catch(() => ''); await el.hover().catch(() => {}); await p.waitForTimeout(1200); o.icons.push([t, (await p.locator('.q-tooltip:visible').allInnerTexts()).join('|')]); }
fs.writeFileSync('p13/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await u.close(); process.exit(0);
