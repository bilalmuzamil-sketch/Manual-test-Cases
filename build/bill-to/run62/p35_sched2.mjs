// p35_sched2.mjs — 10 Dec 2026, Bill To 296642: on Settings > Maintenance > New schedule, open "Add service" and record the window's fields, buttons and
// the options of each select. No Save. Pictures p35/.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p35', { recursive: true }); const o = {};
await u.s.go('/administration/maintenance-schedules/new'); await p.waitForTimeout(5000); await p.locator('button:visible').filter({ hasText: /Add service/ }).first().click(); await p.waitForTimeout(3000); await p.screenshot({ path: 'p35/1-add-service.png' });
const d = p.locator('.q-dialog:visible').last(); const scope = (await p.locator('.q-dialog:visible').count()) ? d : p.locator('body');
o.text = norm(await scope.innerText()).slice(0, 3000); o.labels = await scope.locator('label').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())); o.buttons = await scope.locator('button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
o.inputs = await scope.locator('input, textarea').evaluateAll((es) => es.map((e) => ({ type: e.type, aria: e.getAttribute('aria-label'), ph: e.placeholder, val: e.value, test: e.closest('[data-test-id]')?.getAttribute('data-test-id') })));
fs.writeFileSync('p35/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await u.close?.(); process.exit(0);
