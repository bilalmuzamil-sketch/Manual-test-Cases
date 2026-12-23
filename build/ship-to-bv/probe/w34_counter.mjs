// Screens named once or twice: Schedule, Purchase Orders, Vendors editing, Locations editing (Remit To), IBS settings, Open API settings, Board View / Tech View, Roles. Read only.
import { start, T, TAG } from './lib.mjs';
const { page, dump, step, go, dlg, pop, vals, log, done } = await start('w34', '/customers');
const set = async n => { await page.locator('header, .q-header').getByText('AS', { exact: true }).last().click(); await page.waitForTimeout(800); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(2500); await page.getByText(n, { exact: true }).last().click(); await page.waitForTimeout(3000); };
await step('loc', async () => { await set('Locations'); await page.locator('tbody tr').filter({ hasText: 'South Dallas' }).first().locator('button, i').last().click(); await page.waitForTimeout(2500); log('LOCATION', page.url(), await pop(200), (await dump('location')).slice(540, 2000)); });
await step('ibs', async () => { await set('IBS'); log('IBS', page.url(), (await dump('ibs')).slice(540, 1500)); });
await step('api', async () => { await set('Open API'); log('OPEN API', page.url(), (await dump('openapi')).slice(540, 1500)); });
await step('views', async () => { await page.locator('header, .q-header').getByText('Work Orders', { exact: true }).first().click(); await page.waitForTimeout(3000); log(await page.locator('main button:visible, .q-page button:visible').evaluateAll(e => e.map(x => (x.innerText || '').trim().slice(0, 25) + '|' + (x.getAttribute('aria-label') || '')).slice(0, 14))); });
await done();
