// Internal work orders: where they are made. Reports > Internal Work Orders page, Settings > Internal Work Orders, and the Clock In window's internal activity. Looks only.
import { open, T } from './common.mjs'; const k = await open('p33', '/workorders'), { page, step, log, done } = k;
await step('settings', async () => { await k.settings('Internal Work Orders'); log('SETTINGS IWO', T(await page.locator('.q-page').first().innerText()).slice(0, 700)); await k.shot('set'); });
await step('clock', async () => { await k.hdr.locator('[data-test-id=clock_in_button]').click(); await page.waitForTimeout(2500); log('CLOCK', (await k.popt(900))); await k.shot('clock'); await page.keyboard.press('Escape'); });
await step('customers', async () => { await k.hdr.getByText('Customers', { exact: true }).first().click(); await page.waitForTimeout(4000); log('CUST', await k.btns('.q-page')); });
await done();
