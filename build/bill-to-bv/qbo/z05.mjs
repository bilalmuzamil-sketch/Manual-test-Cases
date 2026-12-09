// READ-ONLY: does the QuickBooks sandbox we hold also receive staging's invoices? Search numbers made on staging (S2-…) and on qb1 (S12289-…).
import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z05');
await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(9000); await page.getByRole('button',{name:'I Understand'}).click({timeout:2000}).catch(()=>{});
for (const q of ['S2-43181', 'S2-43583', 'S2-431', 'S12289-19850', 'S12289', 'INV-S2']) {
  await page.getByPlaceholder(/Navigate\. Find transactions/).click(); await page.keyboard.press('Control+A'); await page.keyboard.type(q); await page.waitForTimeout(6000);
  const t = (await page.locator('body').innerText()).replace(/\s+/g, ' '); const i = t.indexOf('Transactions'); console.log('Q', q, '=>', i >= 0 ? t.slice(i, i + 300) : 'no Transactions block'); await shot('search-' + q.replace(/[^\w-]/g, '')); await page.keyboard.press('Escape'); await page.waitForTimeout(1000); }
await browser.close();
