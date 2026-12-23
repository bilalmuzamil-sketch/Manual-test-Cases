// New Work Order: does a customer without a contact appear? Search shorter words in the window; then the customer page's "New Work Order" button. Makes one work order for Shop A.
import { start, T, TAG } from './lib.mjs'; import fs from 'fs';
const { page, dump, step, go, dlg, pop, vals, fld, log, done, OUT } = await start('w08', '/workorders?tab=estimate');
const menu = async () => T((await page.locator('.q-menu:visible').allInnerTexts()).join(' | ')).slice(0, 400);
await step('search', async () => { await page.locator('main button:visible').filter({ hasText: /create work order/i }).first().click(); await page.waitForTimeout(1500); const f = fld(dlg(), /Customer/); await f.click();
  for (const q of ['Test-SV-13430 Shop A', 'Shop A', 'Test-SV', 'Test-SV-13430']) { await f.locator('input').fill(''); await page.keyboard.type(q, { delay: 40 }); await page.waitForTimeout(3500); log('Q', q, '=>', await menu()); } });
await step('from-customer', async () => { await go('/customers/7cadff4b-b3b5-4c5f-ba44-abe9b7d1cb20/work-orders', 2500); await page.locator('main button:visible').filter({ hasText: /new work order/i }).first().click(); await page.waitForTimeout(2500); log('CUST ROUTE', page.url(), await pop(700), await vals('.q-dialog')); await dump('cust-new-wo');
  if (await page.locator('.q-dialog:visible').count()) { await dlg().locator('button').filter({ hasText: /^save$/i }).last().click(); await page.waitForTimeout(5000); } log('WO', page.url(), await pop(500)); fs.writeFileSync(`${OUT}/wo.url`, page.url()); log((await dump('wo')).slice(150, 1700)); log(await vals('main')); });
await done();
