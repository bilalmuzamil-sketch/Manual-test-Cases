// p30_sched.mjs — 10 Dec 2026, Bill To 296642: qb1 has no maintenance schedule ("No maintenance schedules yet. Create one in Settings > Maintenance").
// Open Settings > Maintenance (left menu under SERVICE), record its buttons, open the create form and record its fields/buttons. No Save. Output p30/.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p30', { recursive: true }); const o = {}; let k = 0; const shot = async (t) => { k++; await p.screenshot({ path: `p30/${k}-${t}.png` }); }; const W = () => fs.writeFileSync('p30/out.json', JSON.stringify(o, null, 1));
await u.s.go('/administration/maintenance-schedules'); await p.waitForTimeout(5000); await p.screenshot({ path: 'p30/0-landing.png' }); console.log('url', p.url());
o.page = { url: p.url(), text: norm(await p.locator('body').innerText()).slice(0, 1500), buttons: await p.locator('button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)) }; await shot('page'); W();
const nb = p.locator('button:visible').filter({ hasText: /New schedule/ }).first(); if (await nb.count()) { o.clicked = norm(await nb.innerText()); await nb.click(); await p.waitForTimeout(3500);
  o.form = { url: p.url(), text: norm(await p.locator('.q-dialog:visible, body').last().innerText()).slice(0, 3000), labels: await p.locator('.q-dialog:visible label, body label').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())), buttons: await p.locator('.q-dialog:visible button, button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)) }; await shot('form'); }
W(); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await u.close?.(); process.exit(0);
