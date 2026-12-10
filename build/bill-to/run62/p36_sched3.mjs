// p36_sched3.mjs — 10 Dec 2026, Bill To 296642 precondition: Settings > Maintenance > New schedule "ZZ BT Schedule" with one service "ZZ BT Service"
// (Calendar: every 1 month) → Save. Then asset BT-S3-21 Unit → Maintenance tab → "Enroll in Schedule" → pick it → record what the window asks. Pictures p36/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed03b.json')); const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p36', { recursive: true }); const o = {}; let k = 0;
const shot = async (t) => { k++; await p.screenshot({ path: `p36/${k}-${t}.png` }); }; const W = () => fs.writeFileSync('p36/out.json', JSON.stringify(o, null, 1));
const bodyT = async () => norm(await p.locator('body').innerText()).slice(0, 2500);
try {
await u.s.go('/administration/maintenance-schedules'); await p.waitForTimeout(5000); o.list = (await bodyT()).slice(-400);
if (!/ZZ BT Schedule/.test(o.list)) { await p.locator('button:visible').filter({ hasText: /New schedule/ }).first().click(); await p.waitForTimeout(4000);
  await p.locator('button:visible').filter({ hasText: /^\s*edit\s*$/ }).first().click(); await p.waitForTimeout(1200); const nm = p.locator('input:visible').first(); await nm.fill('ZZ BT Schedule'); await nm.press('Enter'); await p.waitForTimeout(1200); await shot('named');
  await p.locator('button:visible').filter({ hasText: /Add service/ }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
  await d.locator('[data-test-id=input_maintenance_service_name] input, input[aria-label="Service name"]').first().fill('ZZ BT Service');
  const iv = d.locator('[data-test-id=select_maintenance_interval_value_calendar]').first(); await iv.click(); await p.waitForTimeout(1200); o.intervalOpts = (await menuItems()).slice(0, 12); await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*(check\s*)?1\s*$/ }).first().click().catch(async () => { await iv.locator('input').fill('1'); await p.keyboard.press('Enter'); }); await p.waitForTimeout(1000); await shot('service');
  await d.locator('button').filter({ hasText: /^\s*Add service\s*$/ }).last().evaluate((b) => b.click()); await p.waitForTimeout(3000); o.afterAdd = { dialogs: await p.locator('.q-dialog:visible').count(), text: (await bodyT()).slice(-600) }; await shot('added'); W();
  await p.locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().evaluate((b) => b.click()); await p.waitForTimeout(4000); o.saved = { url: p.url(), toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm), text: (await bodyT()).slice(-500) }; await shot('saved'); W(); }
await u.s.go(`/customers/vehicle/${S['S3-21'].vehicle}/maintenance?companyId=${S['BT-S3-21 Branch'].id}`); await p.waitForTimeout(5000); o.asset = (await bodyT()).slice(-500);
const en = p.locator('button:visible').filter({ hasText: /Enroll in Schedule/ }).first(); if (await en.count()) { await en.click(); await p.waitForTimeout(3000); const d2 = p.locator('.q-dialog:visible').last(); o.enroll = { text: norm(await d2.innerText()).slice(0, 1500), inputs: await d2.locator('input').evaluateAll((es) => es.map((e) => ({ type: e.type, aria: e.getAttribute('aria-label'), val: e.value, test: e.closest('[data-test-id]')?.getAttribute('data-test-id') }))) }; await shot('enroll'); }
} catch (e) { o.ERR = String(e).slice(0, 400); await shot('error'); }
W(); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); await u.close?.(); process.exit(0);
