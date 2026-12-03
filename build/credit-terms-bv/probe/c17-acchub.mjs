// Read only: switch the module to AccountingHub from the ShopHub menu; look at its menu, Bills and a new bill form (not saved); switch back to ShopHub.
import { start } from './lib.mjs';
const OUT = 'c17'; const { page, dump, step, r } = await start(OUT, '/workorders');
await step('switch', async () => { await page.getByText('ShopHub', { exact: true }).first().click(); await page.waitForTimeout(1000); await page.locator('.q-menu:visible').getByText('AccountingHub', { exact: true }).click(); await page.waitForTimeout(4000); await dump('accountinghub', true); });
await step('bills', async () => { const l = page.getByText('Bills', { exact: true }).first(); console.log('BILLS-LINK', await l.count()); await l.click(); await page.waitForTimeout(3000); await dump('bills', true); console.log('BILLBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts()));
  const n = page.locator('main button:visible, main a:visible').filter({ hasText: /New Bill|New bill/ }).first(); if (await n.count()) { await n.click(); await page.waitForTimeout(3000); await dump('bill-new', true); console.log('BILLFIELDS', JSON.stringify(await page.locator('main .q-field__label').allInnerTexts())); } });
await step('back', async () => { await page.goto(page.url().split('/').slice(0, 3).join('/') + '/workorders'); await page.waitForTimeout(3000); console.log('BACK', page.url()); const t = await page.locator('header, .q-header').first().innerText().catch(() => ''); console.log('HEADER', JSON.stringify(t.slice(0, 120))); });
await r.browser.close();
