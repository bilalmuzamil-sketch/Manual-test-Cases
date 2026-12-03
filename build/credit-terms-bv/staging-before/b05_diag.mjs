// Read only: vendor invoice search for the CT-R121 bill, the PO's state, customer A's Contacts tab buttons.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'b05'; const K = await start(OUT); const { r, page, T, dump, step, go } = K; const REC = JSON.parse(fs.readFileSync('records.json'));
await step('vi', async () => { await go('/parts/deliveries?search=CT121'); await page.waitForTimeout(3000); console.log('VI', JSON.stringify((await page.locator('main tbody tr').allInnerTexts()).map(T).slice(0, 4))); });
await step('po', async () => { await go('/parts/orders?search=I2-1648'); await page.waitForTimeout(3000); console.log('PO', JSON.stringify((await page.locator('main tbody tr').allInnerTexts()).map(T).slice(0, 3))); });
await step('rcv', async () => { await page.goto('https://app.staging.shopview.com/order/dd05bdc9-ef30-4ee6-a5b7-674dc9ca8f41?receive=1'); await page.waitForTimeout(5000); console.log('RCV', JSON.stringify(T(await page.locator('body').innerText()).slice(0, 900))); await dump('receive-page', true);
  console.log('RCVLABELS', JSON.stringify(await page.locator('.q-field__label').allTextContents()), JSON.stringify([...new Set((await page.locator('button:visible').allInnerTexts()).map(T))])); });
await step('contacts', async () => { await page.goto(REC.customerA.url.replace('/work-orders', '/contacts')); await page.waitForTimeout(3500); console.log('CTAB BTNS', JSON.stringify([...new Set((await page.locator('main button:visible').allInnerTexts()).map(T))]));
  console.log('ADD', JSON.stringify(await page.locator('main').getByText(/Add Contact|New Contact/).evaluateAll(es => es.map(e => e.tagName + '|' + e.className.slice(0, 50) + '|' + (e.getBoundingClientRect().width > 0))))); await dump('contacts-tab', true); });
await r.browser?.close?.(); process.exit(0);
