// Role editor Settings row (expanded), vendor page, Work Orders (New Work Order window), a work order's Finance tab, Part Sales, Reports menu. Nothing saved.
import { start } from './lib.mjs';
const OUT = 'c08'; const { page, dump, step, dlg, go, r } = await start(OUT, '/workorders');
await step('role-settings', async () => { const row = page.locator('main').getByText('Settings', { exact: true }).last(); await row.click(); await page.waitForTimeout(1500); await dump('role-settings-expanded', true);
  const pa = page.locator('main').getByText('Page Access'); console.log('PAGEACCESS', await pa.count()); });
await step('vendorpage', async () => { await go('/parts/vendors'); await page.waitForTimeout(1500); const cell = page.locator('main td').first(); console.log('VCELL', JSON.stringify(await cell.innerText().catch(() => 'none')));
  const name = (await page.locator('main tbody tr').nth(0).innerText().catch(() => '')).split('\t')[0]; console.log('VNAME', name); await page.locator('main').getByText(name.trim(), { exact: true }).first().click(); await page.waitForTimeout(3000); await dump('vendor-page', true);
  console.log('VTABS', JSON.stringify(await page.locator('main .q-tab').allInnerTexts())); console.log('VICONS', JSON.stringify(await page.locator('main i').allInnerTexts())); });
await step('wo', async () => { await go('/workorders'); await dump('work-orders', true); console.log('WOBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts()));
  await page.locator('button:visible').filter({ hasText: /New Work Order/i }).first().click(); await page.waitForTimeout(1500); await dump('new-work-order'); console.log('NWOLABELS', JSON.stringify(await dlg().locator('.q-field__label, button').allInnerTexts()));
  await page.keyboard.press('Escape'); await page.waitForTimeout(800); if (await page.locator('.q-dialog:visible').count()) { await dlg().locator('button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await page.waitForTimeout(800); const c = page.locator('.q-dialog:visible button').filter({ hasText: /^Close$/ }); if (await c.count()) await c.first().click(); } });
await step('wo-finance', async () => { await go('/workorders'); await page.locator('main tbody tr').filter({ hasText: /Complete/ }).first().click().catch(async () => { await page.locator('main tbody tr').first().click(); }); await page.waitForTimeout(3000); await dump('work-order', true);
  console.log('WOTABS', JSON.stringify(await page.locator('.q-tab').allInnerTexts())); await page.locator('.q-tab').filter({ hasText: /Finance/i }).first().click(); await page.waitForTimeout(2500); await dump('wo-finance', true);
  console.log('FINBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts())); });
await step('partsales', async () => { await go('/parts/part-sales'); await dump('part-sales', true); console.log('PSBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts())); });
await step('reports', async () => { await go('/reports'); await dump('reports', true); });
await r.browser.close();
