// New Customer window: read every label, Ship To list, Add Address window; make "Test-SV-13430 Shop A" with one saved Ship To.
import { start, T, TAG } from './lib.mjs';
const { page, dump, step, go, dlg, pop, vals, fld, log, done } = await start('w01', '/customers'); const N = TAG + ' Shop A';
await step('open', async () => { log('cust page', (await dump('customers')).slice(0, 500)); await page.locator('button:visible').filter({ hasText: /new customer/i }).first().click(); await page.waitForTimeout(1800); log('NEW', await pop(2500)); log(await vals('.q-dialog')); await dump('new-customer'); });
await step('fill', async () => { const d = dlg(); await fld(d, /^Name/).locator('input').fill(N); await fld(d, /^Address 1/).locator('input').first().fill('100 Test Street'); await fld(d, /^City/).locator('input').first().fill('Kelowna');
  await page.keyboard.press('Escape').catch(() => {}); log('after fill', await pop(600)); });
await step('shipto', async () => { const f = fld(dlg(), /^Ship To/); await f.scrollIntoViewIfNeeded(); await f.click(); await page.waitForTimeout(1500); log('LIST', T((await page.locator('.q-menu:visible').allInnerTexts()).join(' || '))); await dump('shipto-list');
  await page.locator('.q-menu:visible').getByText('Add Address', { exact: true }).first().click(); await page.waitForTimeout(1500); log('ADD', T(await dlg().innerText())); log(await vals('.q-dialog')); log(await dlg().locator('button,[role=checkbox],[role=button]').evaluateAll(es => es.map(e => [(e.innerText || e.getAttribute('aria-label') || '').trim(), e.getAttribute('aria-checked'), e.disabled]))); await dump('add-address'); });
await done();
