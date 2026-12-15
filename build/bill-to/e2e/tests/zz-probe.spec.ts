import { test } from '../fixtures/test.js';
test('probe change location', async ({ page }) => {
  await page.goto('/customers'); await page.waitForTimeout(4000);
  await page.locator('header').getByText(/Fort Worth Fleet Center/).first().click(); await page.waitForTimeout(1200);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Change Location/ }).first().click(); await page.waitForTimeout(2500);
  console.log('MENUS', JSON.stringify(await page.locator('.q-menu:visible').allInnerTexts()), page.url()); const d = page.locator('.q-dialog:visible').last(); console.log('DLG', (await d.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400));
  const o = page.locator('.q-menu:visible').last().locator('.q-item').filter({ hasText: /Fort Worth Fleet Center/ }).first(); console.log('OPT', await o.count()); if (await o.count()) { await o.click(); await page.waitForTimeout(5000); }
  console.log('LOC', await page.evaluate(() => (localStorage.getItem('location') || 'NONE').replace(/"token[^,]*/g, '').slice(0, 300)), JSON.stringify(await page.evaluate(() => Object.keys(localStorage))));
  console.log('LABELS', JSON.stringify((await d.locator('label, button').allInnerTexts()).map((t) => t.replace(/\s+/g, ' '))));
});
