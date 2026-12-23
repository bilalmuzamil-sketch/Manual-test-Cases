// Reports: list, Sales Tax report, its columns, filters, export; IBS and accounting ones named by the tests.
import { start, T, TAG } from './lib.mjs';
const { page, dump, step, go, dlg, pop, vals, fld, log, done } = await start('w22', '/customers');
await step('list', async () => { await page.locator('header, .q-header').getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(3500); log('REPORTS', page.url(), (await dump('reports')).slice(100, 2200)); await page.getByText(/^Sales Tax/i).first().click(); await page.waitForTimeout(4500); log('SALES TAX', page.url(), (await dump('sales-tax')).slice(100, 1700)); log('HEADS', await page.locator('th').allInnerTexts()); log(await page.locator('button:visible').evaluateAll(es => es.map(e => [(e.innerText || '').trim().slice(0, 40), e.getAttribute('aria-label') || ''].join('/')))); });
await done();
