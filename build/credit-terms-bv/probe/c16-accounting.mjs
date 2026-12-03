// Read only: ShopHub menu, Accounting > Purchases > Bills > new bill form (not saved). Also the Move Customers search box placeholder.
import { start, A } from './lib.mjs';
const OUT = 'c16'; const { page, dump, step, dlg, go, r } = await start(OUT, '/administration/credit-terms');
await step('search-ph', async () => { const row = page.locator('main tbody tr').filter({ hasText: 'Net 30' }).first(); await row.locator('button').last().click(); await page.waitForTimeout(700);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Move Customers' }).first().click(); await page.waitForTimeout(2000); console.log('PLACEHOLDER', JSON.stringify(await dlg().locator('input').evaluateAll(es => es.map(e => e.placeholder))));
  await dlg().getByRole('button', { name: /^Cancel$/ }).click(); await page.waitForTimeout(700); });
await step('hub', async () => { await page.getByText('ShopHub', { exact: true }).first().click(); await page.waitForTimeout(1000); console.log('HUBMENU', JSON.stringify(await page.locator('.q-menu:visible').allInnerTexts())); await page.keyboard.press('Escape'); });
await step('bills', async () => { await go('/accounting/purchases/bills'); await dump('bills', true); console.log('BILLBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts()));
  await go('/accounting/purchases/bills/new'); await page.waitForTimeout(2000); await dump('bill-new', true); console.log('BILLFIELDS', JSON.stringify(await page.locator('main .q-field__label').allInnerTexts())); });
await r.browser.close();
