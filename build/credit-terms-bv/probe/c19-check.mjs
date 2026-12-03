// Read only: the Finance tab of the invoiced work order after closing the Reverse warning.
import { start, A } from './lib.mjs';
const OUT = 'c19'; const { page, r } = await start(OUT, '/workorders');
await page.goto(A + '/workorders/59c0c7d7-0780-4d92-88e4-e7e8552f2b2b/finance', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
const t = await page.locator('main').innerText(); console.log('FIN', JSON.stringify(t.slice(0, 600))); console.log('BTNS', JSON.stringify(await page.locator('main button:visible').allInnerTexts()));
await r.browser.close();
