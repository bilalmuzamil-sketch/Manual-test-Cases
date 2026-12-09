// Turn Internal Work Orders ON (Settings -> Work Orders), read its first-enable window, the Edit Customer "Internal customer" field, a work order line menu;
// then turn it back OFF and read back. Nothing else is saved.
import { start } from './lib.mjs';
const OUT = 'q18'; const { page, dump, step, go, r } = await start(OUT, '/administration/settings');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const pop = async () => T((await page.locator('.q-dialog:visible, .q-menu:visible').allInnerTexts()).join(' | ')).slice(0, 900);
const iwoToggle = () => page.locator('.q-toggle').nth(2);
const openWOSettings = async () => { await go('/administration/settings'); await page.waitForTimeout(2000); await page.locator('.q-tab').filter({ hasText: /^Work Orders$/ }).first().click({ force: true }); await page.waitForTimeout(2500); };
const state = async () => (await iwoToggle().getAttribute('aria-checked'));
await step('on', async () => { await openWOSettings(); const row = T(await iwoToggle().locator('xpath=ancestor::*[3]').innerText()); console.log('ROW', row.slice(0, 120), 'STATE', await state());
  if (!/Internal Work Orders/.test(row)) throw new Error('third toggle is not Internal Work Orders');
  await iwoToggle().click(); await page.waitForTimeout(2000); console.log('AFTER TOGGLE', await pop()); await dump('first-enable');
  const ok = page.locator('.q-dialog:visible button').filter({ hasText: /turn on|enable|continue|ok|confirm/i }); if (await ok.count()) { console.log('DLG BTNS', JSON.stringify(await page.locator('.q-dialog:visible button').allInnerTexts())); await ok.last().click(); await page.waitForTimeout(1500); }
  const sv = page.locator('button:visible').filter({ hasText: /^save settings$/i }); if (await sv.count()) { await sv.first().click(); await page.waitForTimeout(2500); console.log('SAVED', await pop()); }
  await openWOSettings(); console.log('STATE NOW', await state()); });
await step('editcust', async () => { await go('/customers/f51d990c-2cbf-41fe-bd97-317696504074/work-orders'); await page.waitForTimeout(2000); await page.locator('i:visible').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2500); const t = T((await page.locator('.q-dialog:visible').allInnerTexts()).join('|')); const i = t.indexOf('Internal'); console.log('EC INTERNAL', i >= 0 ? t.slice(i - 10, i + 300) : 'absent'); await dump('edit-customer-iwo-on'); await page.keyboard.press('Escape'); await page.waitForTimeout(800); });
await step('linemenu', async () => { await go('/workorders/071381d6-e63b-49a1-818e-3b9c3d2942aa/lines'); await page.waitForTimeout(2500); const b = page.locator('main button:visible').filter({ hasText: /^more_vert$/ }); console.log('MORE N', await b.count()); for (let i = 0; i < Math.min(await b.count(), 3); i++) { await b.nth(i).click({ force: true }); await page.waitForTimeout(900); console.log('MENU', i, JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T))); await page.keyboard.press('Escape'); await page.waitForTimeout(400); } await dump('wo-lines-iwo-on', true); });
await step('off', async () => { await openWOSettings(); if (await state() === 'true') { await iwoToggle().click(); await page.waitForTimeout(2000); console.log('OFF DLG', await pop()); const ok = page.locator('.q-dialog:visible button').filter({ hasText: /turn off|disable|continue|ok|confirm/i }); if (await ok.count()) await ok.last().click(); await page.waitForTimeout(1000); const sv = page.locator('button:visible').filter({ hasText: /^save settings$/i }); if (await sv.count()) { await sv.first().click(); await page.waitForTimeout(2500); } }
  await openWOSettings(); console.log('FINAL STATE', await state()); });
await r.browser.close();
