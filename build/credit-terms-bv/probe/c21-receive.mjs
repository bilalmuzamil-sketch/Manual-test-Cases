// Read only: Purchase Orders -> Receive window and New PO window, both closed without saving.
import { start } from './lib.mjs';
const OUT = 'c21'; const { page, dump, step, dlg, r } = await start(OUT, '/parts/orders');
const shut = async () => { for (let i = 0; i < 3 && await page.locator('.q-dialog:visible').count(); i++) { const c = dlg().getByRole('button', { name: /^Cancel$/ }); if (await c.count()) await c.first().click(); else await dlg().locator('button').filter({ hasText: /^close$/ }).first().click().catch(() => page.keyboard.press('Escape')); await page.waitForTimeout(800);
  const cl = page.locator('.q-dialog:visible button').filter({ hasText: /^Close$/ }); if (await cl.count()) { await cl.first().click(); await page.waitForTimeout(600); } } };
await step('receive', async () => { await page.getByText('Purchase Orders', { exact: true }).first().click(); await page.waitForTimeout(3000); const urls0 = page.url();
  await page.locator('main button:visible').filter({ hasText: /^Receive$/ }).first().click(); await page.waitForTimeout(2500); await dump('receive'); console.log('RCVURL', page.url(), 'DIALOGS', await page.locator('.q-dialog:visible').count());
  console.log('RCVLABELS', JSON.stringify(await page.locator('.q-dialog:visible .q-field__label, main .q-field__label').allInnerTexts()), JSON.stringify([...new Set(await page.locator('.q-dialog:visible button, main button:visible').allInnerTexts())]).slice(0, 600));
  await shut(); if (page.url() !== urls0) { await page.goBack(); await page.waitForTimeout(2000); } });
await step('newpo', async () => { await page.locator('main button:visible').filter({ hasText: /^New PO$/ }).first().click(); await page.waitForTimeout(2500); await dump('new-po', true); console.log('POURL', page.url());
  console.log('POLABELS', JSON.stringify(await page.locator('.q-dialog:visible .q-field__label, main .q-field__label').allInnerTexts()), JSON.stringify([...new Set(await page.locator('.q-dialog:visible button, main button:visible').allInnerTexts())]).slice(0, 400)); await shut(); });
await r.browser.close();
