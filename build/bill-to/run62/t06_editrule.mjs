// t06_editrule.mjs — 14 Dec 2026, S7-R3 tier test data: on tier "BT-S7-3 Tier ZZAUTOTEST" click the General Matrix row's edit_note button and read the window.
import { ui } from './btui.mjs';
const TIER = process.env.TIER || '5a31ce02-ae57-4504-9e55-d075162938a4';
const u = await ui(); const p = u.p; u.test('editrule');
await u.s.go('/administration/pricing/tiers/' + TIER); await p.waitForTimeout(5000);
const row = p.locator('tr').filter({ hasText: 'General Matrix' }).first();
await row.locator('button').filter({ hasText: 'edit_note' }).first().click(); await p.waitForTimeout(2500);
console.log('URL', p.url()); const menus = await p.locator('.q-menu:visible, .q-dialog:visible, aside:visible, .q-drawer:visible').allInnerTexts(); console.log('OVERLAYS', menus.join(' || ').slice(0, 2500)); const d = p.locator('.q-menu:visible, .q-dialog:visible').last(); if (!(await d.count())) { console.log('BODY', (await p.locator('main').first().innerText()).slice(0, 2500)); }
console.log('INPUTS', await d.locator('input').evaluateAll(es => es.map(e => (e.getAttribute('aria-label')||'') + '|' + e.type + '|' + e.value)));
console.log('RADIOS', await d.locator('[role=radio], .q-radio, .q-option-group .q-item, .q-btn').allInnerTexts());
await u.snap('dialog');
process.exit(0);
