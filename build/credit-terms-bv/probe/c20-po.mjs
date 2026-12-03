// Read only: Purchase Orders page and its row buttons (where a delivery is received).
import { start } from './lib.mjs';
const OUT = 'c20'; const { page, dump, step, go, r } = await start(OUT, '/parts/orders');
await step('po', async () => { await page.getByText('Purchase Orders', { exact: true }).first().click(); await page.waitForTimeout(3000); await dump('purchase-orders', true);
  console.log('POURL', page.url()); console.log('POBTN', JSON.stringify([...new Set(await page.locator('main button:visible').allInnerTexts())])); console.log('POTABS', JSON.stringify(await page.locator('main .q-tab').allInnerTexts())); });
await r.browser.close();
