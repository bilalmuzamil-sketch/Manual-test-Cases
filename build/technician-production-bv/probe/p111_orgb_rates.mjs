// Org B, look only: which labor rates does a new organization have, do any belong to no location, and how do they read on Settings > Labor Rates?
import { openB, A, T } from './orgb.mjs'; const k = await openB('rates'), { page, log, step, text, shot } = k;
const get = p => page.evaluate(async u => { const x = await fetch(u, { credentials: 'include', headers: { Accept: 'application/json' } }); return [x.status, await x.text()]; }, `https://${process.env.BR}api.qa.shopview.com/api/${p}`);
await step('api', async () => { const r = await get('labour-types'); log('RATES', String(r[0]), r[1].slice(0, 1500)); });
await step('screen', async () => { await page.locator('[data-test-id=profile_menu_button]').first().click(); await page.waitForTimeout(900); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(2500); await page.getByText('Labor Rates', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(3000); log('PAGE', (await text('.q-page-container')).slice(0, 600)); await shot('rates'); });
await k.done();
