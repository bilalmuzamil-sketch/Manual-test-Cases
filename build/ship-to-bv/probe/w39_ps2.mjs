// My part sale to invoiced: receive both parts, statuses, Create Invoice (payment by Cash), its ⋮ menu, Issue Credit; global search route to a work order and a part sale.
import { start, T, TAG } from './lib.mjs'; import fs from 'fs';
const { page, dump, step, go, dlg, pop, vals, log, done, api, OUT } = await start('w39', '/customers'); const u = fs.readFileSync(process.env.OUT + '/w19/ps.url', 'utf8').trim(), id = u.match(/part-sale\/([0-9a-f-]{36})/)[1], P = '/parts/part-sale/' + id;
await go(P + '/finance', 4500); log('STATE', (await dump('ps-fin2')).slice(150, 260));
await step('menu', async () => { log(await page.locator('button:visible').evaluateAll(e => e.map(x => (x.innerText || '').trim().slice(0, 25) + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.getAttribute('data-test-id') || '')).slice(4))); await page.locator('[data-test-id="button_part_sale_menu"]').first().click(); await page.waitForTimeout(700); log('INV MENU', await pop(200)); await dump('ps-inv-menu'); await page.locator('.q-menu:visible').getByText('Issue Credit', { exact: true }).click(); await page.waitForTimeout(1800); log('PS CREDIT', await pop(600)); await dump('ps-credit'); });
await done();
