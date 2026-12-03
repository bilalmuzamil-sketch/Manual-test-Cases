// Restore: reactivate Net 20 (deactivated by mistake by probe c02 at about 14:2x UTC, 3 Dec 2026). Reads back both tabs.
import { start } from './lib.mjs';
const OUT = 'c03'; const { page, dump, step, r } = await start(OUT, '/administration/credit-terms');
await step('react', async () => { await page.locator('main .q-tab').filter({ hasText: 'Inactive' }).first().click(); await page.waitForTimeout(2000);
  const row = page.locator('main tbody tr').filter({ hasText: 'Net 20' }).first(); await row.locator('button').last().click(); await page.waitForTimeout(700);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: 'Reactivate' }).first().click(); await page.waitForTimeout(2500); await dump('after-reactivate', true);
  console.log('TABS', JSON.stringify(await page.locator('main .q-tab').allInnerTexts())); });
await step('active', async () => { await page.locator('main .q-tab').filter({ hasText: 'Active' }).first().click(); await page.waitForTimeout(2000);
  console.log('NET20', JSON.stringify(await page.locator('main tbody tr').filter({ hasText: 'Net 20' }).first().locator('td').allInnerTexts())); });
await r.browser.close();
