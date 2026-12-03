// Move Customers from Net 7: Select None, tick one customer, Move To COD, click Move 1 Customer -> read the confirmation, Cancel it, Cancel the window. Nothing moved.
import { start } from './lib.mjs';
const OUT = 'c13'; const { page, dump, step, dlg, r } = await start(OUT, '/administration/credit-terms');
const row = name => page.locator('main tbody tr').filter({ has: page.locator('td').first().getByText(name, { exact: true }) }).first();
await step('menu-observed', async () => { await row('Net 7').locator('button').last().click(); await page.waitForTimeout(700); console.log('MENU Net 7', JSON.stringify(await page.locator('.q-menu:visible .q-item').allInnerTexts()));
  await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Move Customers' }).first().click(); await page.waitForTimeout(2000); });
await step('none', async () => { await dlg().getByRole('button', { name: 'Select None' }).click(); await page.waitForTimeout(600); console.log('AFTER-NONE', JSON.stringify(await dlg().locator('button').allInnerTexts()), JSON.stringify((await dlg().innerText()).match(/\d+ selected/)));
  await dlg().locator('.q-checkbox').nth(0).click(); await page.waitForTimeout(600); console.log('AFTER-TICK', JSON.stringify(await dlg().locator('button').allInnerTexts()));
  await dlg().locator('.q-checkbox').nth(1).click(); await page.waitForTimeout(600); console.log('AFTER-TICK2', JSON.stringify(await dlg().locator('button').allInnerTexts())); await dlg().locator('.q-checkbox').nth(1).click(); await page.waitForTimeout(400); });
await step('cod', async () => { await dlg().locator('.q-select').first().click(); await page.waitForTimeout(800); await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*(check)?\s*COD\s*$/ }).first().click(); await page.waitForTimeout(800);
  await dump('move-to-cod'); });
await step('confirm', async () => { await dlg().locator('button').filter({ hasText: /^Move 1 Customer$/ }).click(); await page.waitForTimeout(1500); await dump('zero-limit-confirm');
  console.log('CONFBTN', JSON.stringify(await page.locator('.q-dialog:visible').last().locator('button').allInnerTexts()));
  const b = await page.locator('.q-dialog:visible').last().locator('button').filter({ hasText: /Set Limits/i }).first(); console.log('CONF-TEXTTRANSFORM', await b.evaluate(e => getComputedStyle(e).textTransform + ' | ' + e.textContent.trim()));
  await page.locator('.q-dialog:visible').last().getByRole('button', { name: /^Cancel$/ }).click(); await page.waitForTimeout(800); console.log('DIALOGS-OPEN', await page.locator('.q-dialog:visible').count());
  await dlg().getByRole('button', { name: /^Cancel$/ }).click(); await page.waitForTimeout(800); console.log('DIALOGS-OPEN-END', await page.locator('.q-dialog:visible').count()); });
await step('check', async () => { await page.reload(); await page.waitForTimeout(3000); console.log('NET7-ROW', JSON.stringify(await row('Net 7').locator('td').allInnerTexts())); });
await r.browser.close();
