// Work order windows: "Create Work Order" (Work Orders page) and "New Work Order" (customer page); a complete work order's Finance tab. Nothing saved.
import { start } from './lib.mjs';
const OUT = 'c09'; const { page, dump, step, dlg, go, r } = await start(OUT, '/workorders');
const shut = async () => { for (let i = 0; i < 3 && await page.locator('.q-dialog:visible').count(); i++) { await dlg().locator('button').filter({ hasText: /^close$/ }).first().click().catch(() => page.keyboard.press('Escape')); await page.waitForTimeout(800);
  const c = page.locator('.q-dialog:visible button').filter({ hasText: /^Close$/ }); if (await c.count()) { await c.first().click(); await page.waitForTimeout(600); } } };
await step('create', async () => { await page.locator('button:visible').filter({ hasText: /^Create Work Order$/ }).first().click(); await page.waitForTimeout(1800); await dump('create-work-order');
  console.log('CWOLABELS', JSON.stringify(await dlg().locator('.q-field__label, button').allInnerTexts())); await shut(); });
await step('cust-new', async () => { await go('/customers'); await page.locator('main').getByText('Abbey Road Towing', { exact: true }).first().click(); await page.waitForTimeout(3000);
  await page.locator('main button:visible').filter({ hasText: /^New Work Order$/ }).first().click(); await page.waitForTimeout(1800); await dump('customer-new-work-order'); console.log('NWOLABELS', JSON.stringify(await dlg().locator('.q-field__label, button').allInnerTexts())); await shut(); });
await step('wo-finance', async () => { await go('/workorders?tab=work_orders'); const rows = page.locator('main tr'); const n = await rows.count(); let hit = -1;
  for (let i = 0; i < n; i++) { const t = await rows.nth(i).innerText(); if (/\bComplete\b/i.test(t)) { hit = i; console.log('WOROW', JSON.stringify(t.slice(0, 160))); break; } }
  if (hit < 0) { hit = 1; console.log('WOROW-first', JSON.stringify((await rows.nth(1).innerText()).slice(0, 160))); }
  await rows.nth(hit).locator('td').nth(1).click(); await page.waitForTimeout(3500); await dump('work-order', true); console.log('WOTABS', JSON.stringify(await page.locator('.q-tab').allInnerTexts()));
  await page.locator('.q-tab').filter({ hasText: /Finance/i }).first().click(); await page.waitForTimeout(2500); await dump('wo-finance', true); console.log('FINBTN', JSON.stringify(await page.locator('main button:visible').allInnerTexts()));
  console.log('FINLABELS', JSON.stringify(await page.locator('main .q-field__label').allInnerTexts())); });
await r.browser.close();
