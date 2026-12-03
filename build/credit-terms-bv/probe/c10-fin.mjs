// A work order's Finance tab (read only).
import { start } from './lib.mjs';
const OUT = 'c10'; const { page, dump, step, go, r } = await start(OUT, '/workorders?tab=work_orders');
await step('fin', async () => { await page.locator('main').getByText('S36781-19484', { exact: true }).first().click(); await page.waitForTimeout(3500); await dump('work-order', true);
  console.log('WOTABS', JSON.stringify(await page.locator('.q-tab').allInnerTexts())); await page.locator('.q-tab').filter({ hasText: /Finance/i }).first().click(); await page.waitForTimeout(2500); await dump('wo-finance', true);
  console.log('FINBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts())); console.log('FINLABELS', JSON.stringify(await page.locator('main .q-field__label').allInnerTexts())); });
await r.browser.close();
