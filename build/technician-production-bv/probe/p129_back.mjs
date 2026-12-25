// Put the profile's location back to South Dallas Service Center.
import { open, T } from './common.mjs'; const k = await open('p129', '/workorders'), { page, step, log, done } = k;
await step('back', async () => { await page.waitForTimeout(1500); log('NOW', T(await k.hdr.innerText()).slice(-60)); await k.profile(); await page.waitForTimeout(700); await page.locator('.q-menu:visible').getByText(/Test-SV-13755 L|South Dallas/).first().click(); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').filter({ hasText: 'South Dallas' }).last().click(); await page.waitForTimeout(5000); log('AFTER', T(await k.hdr.innerText()).slice(-60)); });
await done();
