import { test } from '../fixtures/test.js';
test('inv ah filter', async ({ page }) => {
  await page.goto('/accounting/sales/invoices', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);
  console.log('URL', page.url()); console.log('CHIPS', JSON.stringify(await page.locator('main button, main [role=button]').allInnerTexts()).slice(0, 800));
  const ls = await page.evaluate(() => Object.keys(localStorage).filter((k) => /filter|account|invoice|list/i.test(k)).map((k) => k + '=' + (localStorage.getItem(k) || '').slice(0, 200)));
  console.log('LS', JSON.stringify(ls).slice(0, 1500));
  const chip = page.locator('main button').filter({ hasText: /^\s*Customer/ }).first(); console.log('custchip', await chip.count(), await chip.innerText().catch(() => ''));
  if (await chip.count()) { await chip.click(); await page.waitForTimeout(2000); const c = page.locator('[data-test-id=filter_clear_selection_customer_id]'); console.log('clear', await c.count(), await c.isVisible().catch(() => false)); if (await c.count()) { await c.first().click(); await page.waitForTimeout(3000); } await page.keyboard.press('Escape'); await page.waitForTimeout(2000); }
  console.log('CHIPS2', JSON.stringify(await page.locator('main button').allInnerTexts()).slice(0, 600)); console.log('rows', await page.locator('main tbody tr').count(), 'URL', page.url());
  const f = page.locator('main input:visible').first(); console.log('firstinput', await f.getAttribute('placeholder'), await f.getAttribute('aria-label'));
  await f.fill('44138'); await page.waitForTimeout(5000); console.log('match', await page.locator('main tbody tr').filter({ hasText: '44138' }).count(), (await page.locator('main tbody tr').first().innerText().catch(() => '')).replace(/\s+/g, ' '));
  await page.screenshot({ path: '/tmp/claude-0/out/inv-ah.png' });
  await page.goto('/accounting/sales/invoices', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000); console.log('CHIPS3 after revisit', JSON.stringify(await page.locator('main button').allInnerTexts()).slice(0, 400));
});
